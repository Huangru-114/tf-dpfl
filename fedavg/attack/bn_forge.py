"""
attack/bn_forge.py  —  伪造上传的 BN 统计量（阶段三 BNF，D-144 / N-018）的纯算术部分，**不 import TF**

问题：边缘侧按 BN 统计量检测投毒（CCS 聚类、BNGuard 四数、参照过滤 mix_res / kl_all、几何记录的 norm_s）
都假设客户端如实上报「训练时统计量算出来是多少」。攻击者能不能只改上传的统计量、就躲过这些检测？
论文 4.3.1（要求 D3）至今只有代码路径推断（F-085），没有数值证据。

开关 `backdoor.bn_forge`（alignment.EXTRA_SWITCHES，缺省 off = 逐字节不变）：
  off    不伪造；
  snap   上传私有快照（FedRep 分类头段末尾的统计量：只见过干净批次，但对应主干段**之前**的权重）。零计算；
  clean  用**最终上传的权重**、从私有快照起步，在自己的干净训练图上按训练时的批大小与同样的增强
         跑 `training.local_epochs` 个 epoch 的训练模式前向（只更新统计量、不求梯度）。
         = 「拿这份数据的良性端」在主干段里会累积出的统计量，但权重固定为终值 → 统计量与权重**完全自洽**；
         BNFP 探路实测（F-143）它「洗过头」：攻击者的一致性分数全部低于最小的良性端，单边过滤全漏、加一条下限就全抓；
  traj   模仿良性端统计量的来历：主干段**每一步**用当前权重对这一步的**干净**批（已增强、加触发器之前）做一次训练模式前向，
         只累计一份影子统计量（从私有快照起步，动量与真实训练相同）；上传这份影子。= 「同一条权重轨迹、每步喂干净批」的良性端
         上传的统计量（逐步相同），只差攻击者自己的权重轨迹。不 clone 模型、不用随机数（D-145）。
  signflip  **安慰剂**（BNFS / D-148 / N-019）：与 traj 同一份影子统计量，但每个通道抛一次硬币 ——
         正面 = 影子值（与 traj 相同），反面 = 反方向改同样大小：均值 2·真实 − 影子，方差按倍数翻 真实² / 影子（方差不能为负）。
         「真实」= 训练时累计出来、本来要上传的统计量。改动大小与 traj 相同、方向随机、平均等于不改
         → 量「同样大小的扰动经首次接收通道让训练走偏」有多大（确定性下同配置重跑逐位相同，A/A 量不出这个噪声）。
         硬币只用 `placebo_rng(seed, client_id, round_idx)`，每个通道都抽一次（与数值无关 → 抽数序列确定）。

只换 BN moving 统计量（`models.cnn.get_bn_stat_indices`），可训练权重逐位不变；投毒训练与生成器照旧。
主线（training.fedrep_bn_stats = private）下客户端收到新模型时换回私有副本、fresh-PM 用私有统计量（F-123），
但**第一次**收到模型时私有统计量取广播值 → 伪造值经边缘模型进后来者的私有统计量，Bad-PFL 的生成器 / ξ 在推理模式读它（F-142）。
关掉这条通道（所有客户端开跑前都先收到过初始模型）时开 / 关的 `[ChecksumW]` 逐轮相同（守卫 tests/test_bn_forge_tf.py）。

随机性：clean 的洗牌与增强只用 `forge_rng(seed, client_id, round_idx)`，不碰客户端的 rng / data_rng、
不碰全局 np.random；草稿模型第一次 clone 推进 Python random → 调用方包 random.getstate()/setstate()（F-078）。
"""

from __future__ import annotations

import numpy as np

MODES = ("off", "snap", "clean", "traj", "signflip")
SHADOW_MODES = ("traj", "signflip")    # 主干段每步累计影子统计量的两档
FORGE_RNG_TAG = 0xB4F                 # 与其他专用 RNG 键（0x533 / 0xED6E / 0x9057 …）不同
PLACEBO_RNG_TAG = 0x51F               # signflip 的硬币（D-148）；与 FORGE_RNG_TAG 不同 → 两档的随机数互不相干


def forge_rng(seed: int, client_id: int, round_idx: int) -> np.random.Generator:
    """clean 档专用的随机数流：只依赖 (seed, client_id, 云轮号)。"""
    return np.random.default_rng([int(seed), FORGE_RNG_TAG, int(client_id), int(round_idx)])


def placebo_rng(seed: int, client_id: int, round_idx: int) -> np.random.Generator:
    """signflip 档专用的硬币流：只依赖 (seed, client_id, 云轮号)。"""
    return np.random.default_rng([int(seed), PLACEBO_RNG_TAG, int(client_id), int(round_idx)])


def signflip_stats(honest, shadow, is_var, rng: np.random.Generator):
    """安慰剂统计量（D-148）。逐数组、逐通道：硬币正面 → 影子值（逐位 = traj）；反面 → 均值 2h − t，方差 h² / t。

    honest / shadow：与统计量索引对齐的数组列表（h = 本来要上传的，t = traj 的影子值）；is_var：每个数组是不是 moving_variance。
    每个元素都抽一次硬币（`rng.random(size) < 0.5` = 反面），抽数序列与数值无关。
    方差的守卫：t ≤ 0、h ≤ 0 或结果非有限 → 不翻（取 t），计入 n_guard（实际不该出现，照实报告）。
    返回 (stats, n_flip, n_guard, n_total)；不改入参，输出 dtype 同 h。
    """
    if not (len(honest) == len(shadow) == len(is_var)):
        raise ValueError(f"signflip：真实 {len(honest)} / 影子 {len(shadow)} / 方差标记 {len(is_var)} 个数不同")
    out, n_flip, n_guard, n_total = [], 0, 0, 0
    for h, t, v in zip(honest, shadow, is_var):
        h = np.asarray(h)
        t = np.asarray(t)
        if h.shape != t.shape:
            raise ValueError(f"signflip：形状 {h.shape} ≠ {t.shape}")
        flip = rng.random(h.size).reshape(h.shape) < 0.5
        h64, t64 = h.astype(np.float64), t.astype(np.float64)
        if v:
            with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
                rev = h64 * h64 / t64
            bad = flip & ((t64 <= 0) | (h64 <= 0) | ~np.isfinite(rev))
            flip = flip & ~bad
            n_guard += int(bad.sum())
        else:
            rev = 2.0 * h64 - t64
        res = np.where(flip, rev.astype(h.dtype), t.astype(h.dtype))
        out.append(np.array(res, dtype=h.dtype, copy=True))
        n_flip += int(flip.sum())
        n_total += int(h.size)
    return out, n_flip, n_guard, n_total


def replace_stats(upload, stat_idx, stats) -> list:
    """上传列表的副本，把 stat_idx 处换成 stats（逐项复制）；其余位置是**原数组的副本**、数值不变。不改入参。"""
    stat_idx = [int(i) for i in stat_idx]
    if len(stat_idx) != len(stats):
        raise ValueError(f"bn_forge：统计量索引 {len(stat_idx)} 个，给的值 {len(stats)} 个")
    out = [np.array(w, copy=True) for w in upload]
    for i, s in zip(stat_idx, stats):
        s = np.asarray(s)
        if s.shape != out[i].shape:
            raise ValueError(f"bn_forge：索引 {i} 的形状 {out[i].shape} ≠ 伪造值 {s.shape}")
        out[i] = np.array(s, dtype=out[i].dtype, copy=True)
    return out


def ema(start, batch_values, momentum: float) -> np.ndarray:
    """Keras BatchNormalization 的 moving 更新：m ← m·momentum + b·(1 − momentum)，按顺序走完 batch_values。
    （测试用它算 clean 档的期望值：第一层 BN 直接接在输入上时，moving_mean 的期望可以逐批手算。）"""
    m = np.asarray(start, np.float64).copy()
    for b in batch_values:
        m = m * float(momentum) + np.asarray(b, np.float64) * (1.0 - float(momentum))
    return m


def settings_row(config: dict) -> dict:
    """[设定16] 的内容。off → {"bn_forge": "off"}（其余列不打，与 BNF 之前的 run 同一种 run）。"""
    from alignment import get_switch
    mode = get_switch(config, "backdoor.bn_forge")
    if mode == "off":
        return {"bn_forge": "off"}
    tr = config.get("training") or {}
    return {"bn_forge": mode,
            "forge_epochs": int(tr.get("local_epochs", 1)) if mode in ("clean",) + SHADOW_MODES else None}


def validate(config: dict) -> list:
    """不合法的组合 → 错误消息列表（config_validate 拼进 _fail）。off → []。"""
    from alignment import get_switch
    mode = get_switch(config, "backdoor.bn_forge")
    if mode == "off":
        return []
    errs = []
    bd = config.get("backdoor") or {}
    method = str((config.get("training") or {}).get("drift_correction", "")).lower()
    strategy = str(bd.get("malicious_strategy", "vanilla")).lower()
    if not bool(bd.get("enabled", False)):
        errs.append("backdoor.bn_forge 要求 backdoor.enabled = true（没有攻击者就没有人伪造）。")
    if strategy not in ("badpfl", "static"):
        errs.append(f"backdoor.bn_forge 只接了 Bad-PFL 与 static（mixin 组合），当前 {strategy!r}。")
    if method != "hier_fedrep":
        errs.append(f"backdoor.bn_forge 只对 hier_fedrep 实现（私有快照 / 统计量索引来自它），当前 {method!r}。")
    if get_switch(config, "data.batch_pipeline") != "per_epoch":
        errs.append("backdoor.bn_forge = snap / clean / traj / signflip 要求 data.batch_pipeline = per_epoch（clean 档按同一管线取干净批）。")
    if get_switch(config, "training.fedrep_bn_stats") != "private":
        # 两档都从私有快照起步；统计量共享时伪造值每轮直接进入受害者的模型，那是阶段 3（BNF-C，本轮不做）
        errs.append("backdoor.bn_forge 要求 training.fedrep_bn_stats = private（两档都从私有快照起步；"
                    "统计量共享下伪造值每轮直接进入受害者的模型，属于没做的阶段 3）。")
    return errs
