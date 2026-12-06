"""
client/bn_forge_mixin.py  —  伪造上传的 BN 统计量的攻击 mixin（`backdoor.bn_forge`，阶段三 BNF，D-144 / N-018）

自适应攻击者：知道边缘按 BN 统计量检测（CCS 聚类、BNGuard 四数、参照过滤 mix_res / kl_all），
投毒训练与生成器照旧，只把**上传**里的 BN moving 统计量换成「看起来良性」的值。档位与纯算术见 `attack/bn_forge.py`。

  - **是 mixin，不是 Client 子类**（陷阱 #1）：main.resolve_client_classes 只在 bn_forge ≠ off 时把它组合在恶意端的
    **最外层**（MRO：BNForge → 攻击 mixin → 防御 mixin → 方法类）→ 它对上传做最后一次变换，其余钩子不受影响。
  - `on_upload` 是**纯函数**：只返回新列表，不碰 `self.model`（FedRep 此时停在 PM 上）、不碰私有快照。
  - 只换统计量（`self._stat_w_idx`，FedRep 私有统计量的索引）；可训练权重逐位不变（守卫 tests/test_bn_forge_tf.py）。
  - clean 档：专用草稿模型（第一次用到才 clone；clone_model 推进 Python random → 整段包 getstate/setstate，F-078），
    洗牌与增强只用 `bn_forge.forge_rng`，不碰客户端的 rng / data_rng，也不碰全局 np.random。
  - traj 档（D-145）：覆盖 `_body_phase`（起点 = 主干段开始时模型里的统计量，head_first 下就是私有快照）+ `on_batch`
    （本 mixin 在最外层 → 拿到的是**已增强、未投毒**的批）：把影子统计量换进 BN moving 变量 → `self.model(x, training=True)` →
    读出 → 原值精确换回（assign 存档的数组，逐位复原）。不 clone、不用随机数；分类头阶段即使投毒也不累计。
  - signflip 档（安慰剂，D-148）：影子统计量的累计与 traj 完全相同；上传前用 `bn_forge.signflip_stats` 逐通道抛硬币翻方向
    （硬币 = `placebo_rng`，不碰任何训练随机数）。`[BNForge]` 另打 d_traj（traj 本来会改多少）/ n_flip / n_guard / n_chan。
  - 自描述：每次上传一行 `[BNForge]`（client / mode / 前向批数 / 伪造前后统计量的 L2 差）
    → collect_metrics 的 bn_forge_events —— 「伪造真的发生了」的直接证据。
"""

import random
import time

import numpy as np
import tensorflow as tf

from alignment import get_switch
from attack.bn_forge import SHADOW_MODES, forge_rng, placebo_rng, replace_stats, signflip_stats
from data.epoch_pipeline import augment_batch, epoch_index_batches
from utils.kvline import format_kv


def _l2(a, b) -> float:
    """两组数组之差的 L2 范数（float64 累加）。"""
    return float(np.sqrt(sum(float(np.sum((np.asarray(x, np.float64) - np.asarray(y, np.float64)) ** 2))
                             for x, y in zip(a, b))))


class BNForgeMixin:

    def __init__(self, client_id, dataset, model, config, n_samples=None):
        super().__init__(client_id, dataset, model, config, n_samples)
        self._bnf_mode = get_switch(config, "backdoor.bn_forge")
        self._bnf_seed = int((config or {}).get("seed", 42))
        self._bnf_model = None                       # clean 档的草稿模型（第一次用到才建）
        self._bnf_in_body = False                    # traj：只在主干段累计
        self._bnf_shadow = None                      # traj：影子统计量（与 _stat_w_idx 对齐的 numpy 列表）
        self._bnf_steps = 0
        self._bnf_t = 0.0                            # traj：主干段里影子前向的累计耗时（进 [BNForge] 的 t）

    # ── traj 档：主干段每一步对干净批累计影子统计量 ───────────────────────────
    def _bnf_stat_vars(self):
        ws = self.model.weights
        return [ws[int(i)] for i in self._stat_w_idx]

    def _body_phase(self, epochs: int, losses: list):
        if self._bnf_mode not in SHADOW_MODES:
            return super()._body_phase(epochs, losses)
        if not list(getattr(self, "_stat_w_idx", []) or []):
            raise RuntimeError(f"Client {self.client_id}: bn_forge={self._bnf_mode} 需要 FedRep 的私有统计量（training.fedrep_bn_stats = private）")
        self._bnf_shadow = [np.array(v.numpy(), copy=True) for v in self._bnf_stat_vars()]
        self._bnf_steps = 0
        self._bnf_t = 0.0
        self._bnf_in_body = True
        try:
            return super()._body_phase(epochs, losses)
        finally:
            self._bnf_in_body = False

    def _bnf_traj_step(self, x):
        t0 = time.perf_counter()
        vars_ = self._bnf_stat_vars()
        keep = [np.array(v.numpy(), copy=True) for v in vars_]
        for v, a in zip(vars_, self._bnf_shadow):
            v.assign(a)
        try:
            self.model(tf.convert_to_tensor(np.asarray(x, np.float32)), training=True)
            self._bnf_shadow = [np.array(v.numpy(), copy=True) for v in vars_]
            self._bnf_steps += 1
        finally:
            for v, a in zip(vars_, keep):
                v.assign(a)
            self._bnf_t += time.perf_counter() - t0

    def on_batch(self, x, y):
        if self._bnf_mode in SHADOW_MODES and self._bnf_in_body:
            self._bnf_traj_step(x)                    # 先于投毒：x 是干净批
        return super().on_batch(x, y)

    # ── clean 档：用最终上传的权重，在自己的干净图上重放训练模式前向 ─────────────────
    def _bnf_clean_stats(self, weights, stat_idx, round_idx: int):
        if self._train_src is None:
            raise RuntimeError(f"Client {self.client_id}: bn_forge=clean 需要 per_epoch 的数据源（set_train_source）")
        images, _labels, idx = self._train_src
        cfg = self.config
        bs = int(cfg["data"]["batch_size"])
        aug = bool(get_switch(cfg, "data.augment"))
        epochs = int((cfg.get("training") or {}).get("local_epochs", 1))
        rng = forge_rng(self._bnf_seed, self.client_id, round_idx)
        st = random.getstate()
        try:
            if self._bnf_model is None:
                self._bnf_model = tf.keras.models.clone_model(self.model)
            self._bnf_model.set_weights(weights)
            n_batches = 0
            for _ in range(epochs):
                for b in epoch_index_batches(len(idx), bs, rng):
                    x = images[idx[b]]
                    if aug:
                        x = augment_batch(x, rng)
                    self._bnf_model(tf.convert_to_tensor(np.asarray(x, np.float32)), training=True)
                    n_batches += 1
            w = self._bnf_model.get_weights()
            return [np.array(w[i], copy=True) for i in stat_idx], n_batches
        finally:
            random.setstate(st)

    # ── 钩子 ──────────────────────────────────────────────────────────────
    def on_upload(self, upload: list, round_idx: int):
        upload = super().on_upload(upload, round_idx)
        if self._bnf_mode == "off":
            return upload
        stat_idx = list(getattr(self, "_stat_w_idx", []) or [])
        snap = getattr(self, "_stats", None)
        if not stat_idx or snap is None:
            raise RuntimeError(f"Client {self.client_id}: bn_forge={self._bnf_mode} 需要 FedRep 的私有统计量"
                               f"（training.fedrep_bn_stats = private）—— 不许静默不伪造。")
        t0 = time.perf_counter()
        extra = {}                                               # signflip 的附加列
        t_extra = 0.0                                            # traj：主干段已花掉的影子前向时间
        start = replace_stats(upload, stat_idx, snap)            # 两档都从私有快照起步
        if self._bnf_mode == "snap":
            forged, n_batches = start, 0
        elif self._bnf_mode in SHADOW_MODES:
            if self._bnf_shadow is None:
                raise RuntimeError(f"Client {self.client_id}: bn_forge={self._bnf_mode} 但主干段没有累计影子统计量")
            shadow, n_batches = self._bnf_shadow, self._bnf_steps
            t_extra = self._bnf_t
            self._bnf_shadow = None
            if self._bnf_mode == "traj":
                forged = replace_stats(upload, stat_idx, shadow)
            else:
                honest = [upload[i] for i in stat_idx]
                ws = self.model.weights
                is_var = [("moving_variance" in ws[int(i)].name) for i in stat_idx]
                if sum(is_var) * 2 != len(is_var):          # 每个 BN 层一份均值、一份方差；认不出就报错，不许静默按均值翻
                    raise RuntimeError(f"Client {self.client_id}: signflip 认不出方差统计量"
                                       f"（{sum(is_var)} / {len(is_var)} 个名字含 moving_variance）")
                stats, n_flip, n_guard, n_chan = signflip_stats(
                    honest, shadow, is_var, placebo_rng(self._bnf_seed, self.client_id, round_idx))
                forged = replace_stats(upload, stat_idx, stats)
                extra = {"d_traj": _l2(shadow, honest), "n_flip": n_flip, "n_guard": n_guard, "n_chan": n_chan}
        else:
            stats, n_batches = self._bnf_clean_stats(start, stat_idx, round_idx)
            forged = replace_stats(upload, stat_idx, stats)
        d = _l2([forged[i] for i in stat_idx], [upload[i] for i in stat_idx])
        print(format_kv("[BNForge]", {
            "client": int(self.client_id),
            "mode": self._bnf_mode,
            "n_batches": int(n_batches),
            "d_stats": d,
            "t": time.perf_counter() - t0 + t_extra,
            **extra,
        }, round_idx=round_idx, digits=6))
        return forged
