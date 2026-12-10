"""
tests/test_bn_forge_tf.py  —  BNF（D-144）：伪造上传的 BN 统计量的 TF 侧（真跑 client / edge / cloud）

  ① clean 档的语义可以逐批手算：第一层 BN 直接接在输入上时，伪造后的 moving_mean
     = bn_forge.ema(私有快照, 各批的通道均值, 0.9)，批次由 forge_rng 按 per_epoch 管线重放（local_epochs 个 epoch、同样的增强）；
  ② snap 档 = 私有快照逐位；两档的可训练权重与上传逐位相同；
  ③ on_upload 是纯函数：self.model、私有快照、客户端的 rng / data_rng、全局 np.random、Python random 都不变；
  ④ 伪造进入训练**只有一条通道**（统计量私有）：私有统计量「首次接收采用广播值」。每个客户端开跑前先收一次初始模型
     （关掉这条通道）→ 开 / 关 clean 的 [ChecksumW]、每个客户端的 fresh-PM、逐客户端评估都逐位相同，只有 [Checksum] 不同；
     生产路径不预先接收 → 首次被选中较晚的客户端私有统计量起点带着伪造值；Bad-PFL 在推理模式的 F 上训练生成器，
     所以这条通道会改变训练轨迹（F-142）—— 正式 run 与 ERP **不会**逐位相同；
  ⑤ 反向锚点：去掉 random 围栏 → 草稿模型第一次 clone 推进 Python random → legacy 管线的洗牌变 → [ChecksumW] 不同；
  ⑦ traj 档（D-145）：没有攻击 mixin 时，影子统计量与模型自己训练出来的统计量**同一回事** ——
     第一层 BN 的影子 moving_mean = ema(主干段起点, 每步干净批的通道均值, 0.9)，其余层与真实训练的统计量在浮点误差内相同；
     换回后模型逐位不变（开 / 关 traj 的主干段结束时全部权重逐位相同）；分类头阶段不累计；小 HFL 里 prereceive 下 [ChecksumW] 与 off 相同；
  ⑧ signflip（安慰剂，D-148）：主干段与 traj 逐位相同（同一份影子、同样的模型）；上传的每个统计量元素要么 = 影子值、
     要么 = 反方向（均值 2h − t、方差 h² / t），硬币 = placebo_rng(seed, client, 云轮)；可训练权重逐位不变、on_upload 是纯函数；
     [BNForge] 的 d_traj = ‖影子 − 真实‖、n_chan = 统计量元素总数；小 HFL 里 prereceive 下 [ChecksumW] 与 off 相同；
  ⑥ main.resolve_client_classes：off → 恶意端类与改动前同一个对象；clean → BNForge 在恶意端 MRO 的最外层，良性端没有它。
"""

import random
import re

import numpy as np
import pytest

tf = pytest.importorskip("tensorflow", reason="L1 需要 TF；本地无 TF 时在集群跑")

import test_eval_integration as TEI                          # noqa: E402
from test_eval_grid_tf import _prod_seeding                  # noqa: E402
from attack import bn_forge as BF                            # noqa: E402
from client.bn_forge_mixin import BNForgeMixin               # noqa: E402
from client.client_badpfl import BadPFLMixin                 # noqa: E402
from client.compose import compose_client_class              # noqa: E402
from client.hier_fedrep import HierFedRepClient              # noqa: E402
from data.epoch_pipeline import augment_batch, epoch_index_batches   # noqa: E402
from models.cnn import get_bn_stat_indices                   # noqa: E402
from utils.kvline import collect_kv                          # noqa: E402
from utils.pm import compose_pm                              # noqa: E402

IMG = 8


# ══════════════════════════════════════════════════════════════════════════
# ①–③ 单个客户端
# ══════════════════════════════════════════════════════════════════════════
def _bn_first_model():
    tf.keras.utils.set_random_seed(0)
    inp = tf.keras.Input((IMG, IMG, 3))
    x = tf.keras.layers.BatchNormalization(momentum=0.9, epsilon=1e-5)(inp)
    x = tf.keras.layers.Conv2D(4, 3, padding="same", use_bias=False)(x)
    x = tf.keras.layers.BatchNormalization(momentum=0.9, epsilon=1e-5)(x)
    x = tf.keras.layers.GlobalAveragePooling2D()(x)
    return tf.keras.Model(inp, tf.keras.layers.Dense(10, activation="softmax")(x))


def _client(mode, augment=True, epochs=2):
    cfg = TEI._cfg(True)
    cfg["data"].update({"img_size": IMG, "batch_size": 8, "augment": augment})
    cfg["training"]["local_epochs"] = epochs
    cfg["backdoor"]["bn_forge"] = mode
    cls = compose_client_class(HierFedRepClient, None, BNForgeMixin)
    r = np.random.default_rng(7)
    x = (r.normal(size=(30, IMG, IMG, 3)) * 2.0 + 1.5).astype(np.float32)
    y = (np.arange(30) % 10).astype(np.int64)
    m = _bn_first_model()
    c = cls(client_id=5, dataset=tf.data.Dataset.from_tensor_slices((x, y)).batch(8),
            model=m, config=cfg, n_samples=30)
    c.set_train_source(x, y, np.arange(30))
    # 私有快照（正常由 head 阶段写）：取一组可辨认的值
    c._stats = [np.full_like(m.get_weights()[i], 0.25 * (k + 1)) for k, i in enumerate(c._stat_w_idx)]
    return c, x


def _honest_upload(c):
    """「投毒训练后」的上传：统计量是一组明显不同的值，可训练权重随便挪一下。"""
    w = [np.array(a, copy=True) for a in c.model.get_weights()]
    for i in c._stat_w_idx:
        w[i] = w[i] + 3.0
    tv = [i for i in range(len(w)) if i not in set(c._stat_w_idx)]
    for i in tv:
        w[i] = w[i] + 0.01
    return w, tv


def _state(c):
    return ([np.array(a, copy=True) for a in c.model.get_weights()], [np.array(s, copy=True) for s in c._stats],
            c.rng.bit_generator.state, c.data_rng.bit_generator.state)


def test_clean_forge_equals_the_hand_computed_ema():
    c, x = _client("clean", augment=True, epochs=2)
    up, tv = _honest_upload(c)
    up_copy = [np.array(a, copy=True) for a in up]
    st_py, st_np = random.getstate(), np.random.get_state()
    before = _state(c)
    out = c.on_upload(up, round_idx=3)
    # 期望：第一层 BN 的 moving_mean
    rng = BF.forge_rng(42, 5, 3)
    means = []
    for _ in range(2):
        for b in epoch_index_batches(30, 8, rng):
            xb = augment_batch(x[np.arange(30)[b]], rng)
            means.append(np.asarray(xb, np.float64).mean(axis=(0, 1, 2)))
    assert len(means) == 2 * (30 // 8)                                    # drop_last：每 epoch 3 批
    i_mean = c._stat_w_idx[0]                                             # 第一层 BN 的 moving_mean
    want = BF.ema(c._stats[0], means, 0.9)
    np.testing.assert_allclose(out[i_mean], want, rtol=1e-5, atol=1e-6)
    assert not np.allclose(out[i_mean], up[i_mean])
    # ② 可训练权重与上传逐位相同
    for i in tv:
        assert np.array_equal(out[i], up[i])
    # ③ 纯函数：上传本身、模型、快照、客户端 RNG、全局 RNG 都不变
    after = _state(c)
    assert all(np.array_equal(a, b) for a, b in zip(before[0], after[0]))
    assert all(np.array_equal(a, b) for a, b in zip(before[1], after[1]))
    assert before[2:] == after[2:]
    assert random.getstate() == st_py
    assert all(np.array_equal(a, b) if isinstance(a, np.ndarray) else a == b
               for a, b in zip(np.random.get_state(), st_np))
    assert all(np.array_equal(a, b) for a, b in zip(up, up_copy))         # 入参没被改
    # 确定性：同一 (seed, client, 轮) 再算一次逐位相同；换轮就不同
    again = c.on_upload(_honest_upload(c)[0], round_idx=3)
    assert all(np.array_equal(again[i], out[i]) for i in c._stat_w_idx)
    other = c.on_upload(_honest_upload(c)[0], round_idx=4)
    assert not np.array_equal(other[i_mean], out[i_mean])


def test_snap_uploads_the_private_snapshot_bit_for_bit(capsys):
    c, _ = _client("snap")
    up, tv = _honest_upload(c)
    out = c.on_upload(up, round_idx=1)
    for k, i in enumerate(c._stat_w_idx):
        assert np.array_equal(out[i], c._stats[k])
    for i in tv:
        assert np.array_equal(out[i], up[i])
    ev = collect_kv(capsys.readouterr().out.splitlines(), "[BNForge]")
    assert len(ev) == 1 and ev[0]["mode"] == "snap" and ev[0]["n_batches"] == 0 and ev[0]["d_stats"] > 0


def test_missing_private_snapshot_is_an_error_not_a_silent_honest_upload():
    c, _ = _client("clean")
    c._stats = None
    with pytest.raises(RuntimeError, match="私有统计量"):
        c.on_upload(_honest_upload(c)[0], round_idx=1)


# ══════════════════════════════════════════════════════════════════════════
# ④–⑤ 真跑一个小 HFL
# ══════════════════════════════════════════════════════════════════════════
def _run(capsys, monkeypatch, mode, n_rounds=3, prereceive=True):
    """prereceive：开跑前让每个客户端先收一次初始模型（私有统计量从初值起步）→ 关掉「首次接收」这条通道。"""
    orig_cfg, orig_compose = TEI._cfg, TEI.compose_client_class

    def cfg_with_forge(aligned):
        c = orig_cfg(aligned)
        c["backdoor"]["bn_forge"] = mode
        return c

    def compose_with_forge(method, *mixins):
        return orig_compose(method, *mixins, BNForgeMixin if (mode != "off" and BadPFLMixin in mixins) else None)

    monkeypatch.setattr(TEI, "_cfg", cfg_with_forge)
    monkeypatch.setattr(TEI, "compose_client_class", compose_with_forge)
    random.seed(42)
    cfg, cloud, clients, edges = TEI._setup(True, federation={"n_rounds": n_rounds})
    _prod_seeding(monkeypatch)
    if prereceive:
        g = cloud.global_model.get_weights()
        for c in clients:
            c.set_weights(g, g)
    capsys.readouterr()
    cloud.run()
    monkeypatch.setattr(TEI, "_cfg", orig_cfg)
    monkeypatch.setattr(TEI, "compose_client_class", orig_compose)
    return capsys.readouterr().out, clients, edges


def _lines(out, tag):
    return [re.sub(r"\bt=[\d.]+", "t=?", ln.strip()) for ln in out.splitlines() if ln.strip().startswith(tag)]


def _fresh_pms(clients, edges):
    out = []
    for c in clients:
        idx, val = c.private_state()
        out.append(compose_pm(edges[c.assigned_edge].model.get_weights(), val, idx))
    return out


def test_forging_reaches_training_only_through_first_receipt(capsys, monkeypatch):
    """每个客户端开跑前都收过一次初始模型 → 伪造的统计量进不了任何人的私有统计量 →
    训练逐位相同（[ChecksumW]）、每个客户端的 fresh-PM 逐位相同（含统计量）、逐客户端评估逐字相同；
    只有含统计量的全局哈希不同（上传的统计量被平均进 edge / 全局模型，只进 GM / EM 评估）。"""
    off, c_off, e_off = _run(capsys, monkeypatch, "off")
    on, clients, e_on = _run(capsys, monkeypatch, "clean")
    assert any(isinstance(c, BNForgeMixin) for c in clients if c.is_malicious)
    assert not any(isinstance(c, BNForgeMixin) for c in clients if not c.is_malicious)
    ev = collect_kv(on.splitlines(), "[BNForge]")
    assert ev and all(e["mode"] == "clean" and e["n_batches"] > 0 and e["d_stats"] > 0 for e in ev)
    assert not collect_kv(off.splitlines(), "[BNForge]")
    assert _lines(off, "[ChecksumW]") and _lines(off, "[ChecksumW]") == _lines(on, "[ChecksumW]")
    for a, b in zip(_fresh_pms(c_off, e_off), _fresh_pms(clients, e_on)):
        assert all(np.array_equal(x, y) for x, y in zip(a, b))
    assert _lines(off, "[ClientEval]") and _lines(off, "[ClientEval]") == _lines(on, "[ClientEval]")
    assert _lines(off, "[Checksum]") != _lines(on, "[Checksum]")


def test_first_receipt_carries_forged_statistics_into_private_ones(capsys, monkeypatch):
    """生产路径（不预先接收）：私有统计量「首次接收采用广播值」（hier_fedrep.set_weights）→
    第一次被选中晚于某次伪造上传进 edge 模型的客户端，私有统计量的起点里带着伪造值（F-142）。"""
    off, c_off, e_off = _run(capsys, monkeypatch, "off", prereceive=False)
    on, clients, e_on = _run(capsys, monkeypatch, "clean", prereceive=False)
    stat = c_off[0]._stat_w_idx
    diff = [a.client_id for a, b in zip(c_off, clients)
            if a._stats is not None and any(not np.array_equal(x, y) for x, y in zip(a._stats, b._stats))]
    assert diff and set(diff) - {0, 3}                      # 良性端的私有统计量也被带偏了
    assert all(len(a._stats) == len(stat) for a in c_off if a._stats is not None)


def test_bad_pfl_generator_reads_the_private_statistics():
    """这条通道能改变训练的原因：Bad-PFL 在推理模式的 F 上训练生成器（PGD ξ 与生成器的梯度都穿过 F），
    推理模式的 BN 用 moving 统计量 = 攻击者的私有统计量。只换统计量 → 生成器的更新不同。"""
    cfg, cloud, clients, edges = TEI._setup(True)
    c = [k for k in clients if k.is_malicious][0]
    g = cloud.global_model.get_weights()
    c.set_weights(g, g)
    c._atk_ensure_generator()
    gen, opt = c._atk_generator, c._atk_gen_opt
    w0 = [np.array(a, copy=True) for a in gen.get_weights()]

    def train_with(shift):
        w = c.model.get_weights()
        for i in c._stat_w_idx:
            w[i] = np.asarray(g[i]) + shift
        c.model.set_weights(w)
        gen.set_weights(w0)
        st = [np.array(v.numpy(), copy=True) for v in opt.variables()]
        c.data_rng = np.random.default_rng([42, int(c.client_id), 1])
        c.rng = np.random.default_rng([42, int(c.client_id)])
        c._atk_train_generator()
        out = [np.array(a, copy=True) for a in gen.get_weights()]
        for v, a in zip(opt.variables(), st):
            v.assign(a)
        return out

    train_with(0.0)                          # 预热：Adam 的槽变量第一次 apply 才建，之后才能存 / 还原
    a = train_with(0.0)
    b = train_with(0.0)
    assert all(np.array_equal(x, y) for x, y in zip(a, b))              # 同样的统计量 → 逐位相同（对照）
    d = train_with(0.5)
    assert any(not np.array_equal(x, y) for x, y in zip(a, d))           # 只换统计量 → 生成器更新不同


def test_without_the_fence_forging_changes_training(capsys, monkeypatch):
    """反向锚点：去掉 random 复原 → 草稿模型第一次 clone 推进 Python random → legacy 管线的洗牌变。"""
    off, *_ = _run(capsys, monkeypatch, "off")
    monkeypatch.setattr(random, "setstate", lambda st: None)
    on, *_ = _run(capsys, monkeypatch, "clean")
    assert _lines(off, "[ChecksumW]") != _lines(on, "[ChecksumW]")


def test_checksum_w_excludes_exactly_the_bn_moving_statistics():
    from utils.checksum import weights_checksum, weights_checksum_excluding
    m = TEI._model()
    w = m.get_weights()
    idx = get_bn_stat_indices(m)
    assert idx and weights_checksum_excluding(w, idx) == weights_checksum([a for i, a in enumerate(w) if i not in idx])
    w2 = [np.array(a, copy=True) for a in w]
    w2[idx[0]] = w2[idx[0]] + 1.0
    assert weights_checksum_excluding(w2, idx) == weights_checksum_excluding(w, idx)
    assert weights_checksum(w2) != weights_checksum(w)


# ══════════════════════════════════════════════════════════════════════════
# ⑥ 生产路径的类解析
# ══════════════════════════════════════════════════════════════════════════
def test_resolve_client_classes_puts_forge_outermost_only_for_attackers():
    from main import resolve_client_classes
    cfg = TEI._cfg(True)
    b0, m0 = resolve_client_classes(cfg)
    cfg["backdoor"]["bn_forge"] = "off"
    b1, m1 = resolve_client_classes(cfg)
    assert (b0, m0) == (b1, m1) and not issubclass(m0, BNForgeMixin)
    cfg["backdoor"]["bn_forge"] = "clean"
    b2, m2 = resolve_client_classes(cfg)
    assert b2 is b0 and not issubclass(b2, BNForgeMixin)
    assert m2.__mro__[1] is BNForgeMixin and m2.__mro__[2] is BadPFLMixin


# ══════════════════════════════════════════════════════════════════════════
# ⑦ traj 档
# ══════════════════════════════════════════════════════════════════════════
def _body_run(mode):
    """一个客户端（没有攻击 mixin）只跑主干段；记录每一步喂进训练的批。"""
    c, _ = _client(mode, augment=True, epochs=2)
    seen = []
    step = c._train_backbone_step

    def spy(x, y):
        seen.append(np.asarray(x, np.float64).mean(axis=(0, 1, 2)))
        return step(x, y)

    c._train_backbone_step = spy
    start = [np.array(c.model.get_weights()[i], copy=True) for i in c._stat_w_idx]
    c._body_phase(2, [])
    return c, seen, start


def test_traj_shadow_is_the_clean_training_statistics(capsys):
    c, seen, start = _body_run("traj")
    off, seen_off, _ = _body_run("off")
    assert len(seen) == len(seen_off) == 2 * (30 // 8) and c._bnf_steps == len(seen)
    assert all(np.array_equal(a, b) for a, b in zip(seen, seen_off))          # 同样的批（traj 不耗随机数）
    # 换回之后模型逐位不变：开 / 关 traj 的主干段结束时全部权重逐位相同
    assert all(np.array_equal(a, b) for a, b in zip(c.model.get_weights(), off.model.get_weights()))
    # 第一层 BN：影子 moving_mean = 手算 EMA
    np.testing.assert_allclose(c._bnf_shadow[0], BF.ema(start[0], seen, 0.9), rtol=1e-5, atol=1e-6)
    # 没有投毒时影子 = 模型自己训练出来的统计量（每一层，浮点误差内）
    real = [c.model.get_weights()[i] for i in c._stat_w_idx]
    for a, b in zip(c._bnf_shadow, real):
        np.testing.assert_allclose(a, b, rtol=1e-4, atol=1e-5)
    assert not c._bnf_in_body
    shadow = [np.array(a, copy=True) for a in c._bnf_shadow]
    t_steps = c._bnf_t
    assert t_steps > 0
    up, tv = _honest_upload(c)                                                # 统计量明显不同的「投毒后」上传
    out = c.on_upload(up, round_idx=2)
    for k, i in enumerate(c._stat_w_idx):
        assert np.array_equal(out[i], shadow[k]) and not np.array_equal(out[i], up[i])
    for i in tv:
        assert np.array_equal(out[i], up[i])
    ev = collect_kv(capsys.readouterr().out.splitlines(), "[BNForge]")
    assert ev[-1]["mode"] == "traj" and ev[-1]["n_batches"] == len(seen)
    assert ev[-1]["t"] >= t_steps - 1e-6                                      # t 含主干段每步影子前向的累计耗时
    assert c._bnf_shadow is None                                              # 用过即清，不会被下一轮误用


def test_traj_does_not_accumulate_outside_the_body_phase():
    c, x = _client("traj")
    c.on_batch(x[:8], np.zeros(8, np.int64))                                  # 例如分类头阶段（poison_phases = both）
    assert c._bnf_shadow is None and c._bnf_steps == 0
    with pytest.raises(RuntimeError, match="影子统计量"):
        c.on_upload(_honest_upload(c)[0], round_idx=1)


def test_traj_reaches_training_only_through_first_receipt(capsys, monkeypatch):
    off, *_ = _run(capsys, monkeypatch, "off")
    on, clients, _ = _run(capsys, monkeypatch, "traj")
    ev = collect_kv(on.splitlines(), "[BNForge]")
    assert ev and all(e["mode"] == "traj" and e["n_batches"] > 0 and e["d_stats"] > 0 for e in ev)
    assert _lines(off, "[ChecksumW]") == _lines(on, "[ChecksumW]")
    assert _lines(off, "[ClientEval]") == _lines(on, "[ClientEval]")
    assert _lines(off, "[Checksum]") != _lines(on, "[Checksum]")


# ══════════════════════════════════════════════════════════════════════════
# ⑧ signflip（安慰剂）
# ══════════════════════════════════════════════════════════════════════════
def test_signflip_body_phase_is_bit_identical_to_traj():
    a, seen_a, _ = _body_run("traj")
    b, seen_b, _ = _body_run("signflip")
    assert all(np.array_equal(x, y) for x, y in zip(seen_a, seen_b))
    assert all(np.array_equal(x, y) for x, y in zip(a.model.get_weights(), b.model.get_weights()))
    assert all(np.array_equal(x, y) for x, y in zip(a._bnf_shadow, b._bnf_shadow))


def test_signflip_upload_is_traj_or_its_reflection(capsys):
    c, _seen, _ = _body_run("signflip")
    shadow = [np.array(a, copy=True) for a in c._bnf_shadow]
    up, tv = _honest_upload(c)
    before = _state(c)
    out = c.on_upload(up, round_idx=2)
    after = _state(c)
    # 纯函数：模型、私有快照、客户端随机数都不变
    assert all(np.array_equal(x, y) for x, y in zip(before[0], after[0]))
    assert all(np.array_equal(x, y) for x, y in zip(before[1], after[1]))
    assert before[2] == after[2] and before[3] == after[3]
    for i in tv:
        assert np.array_equal(out[i], up[i])                               # 可训练权重逐位不变
    names = [c.model.weights[int(i)].name for i in c._stat_w_idx]
    is_var = ["moving_variance" in n for n in names]
    assert sum(is_var) * 2 == len(is_var) and sum(is_var) > 0
    exp, n_flip, n_guard, n_chan = BF.signflip_stats([up[i] for i in c._stat_w_idx], shadow, is_var,
                                                     BF.placebo_rng(c._bnf_seed, c.client_id, 2))
    flips = 0
    for k, i in enumerate(c._stat_w_idx):
        assert np.array_equal(out[i], exp[k])
        h, t = up[i].astype(np.float64), shadow[k].astype(np.float64)
        rev = (h * h / t if is_var[k] else 2 * h - t).astype(np.float32)
        is_t, is_rev = out[i] == shadow[k], out[i] == rev
        assert np.all(is_t | is_rev)                                      # 每个元素非影子即反射
        flips += int(np.sum(is_rev & ~is_t))
    assert flips == n_flip and 0 < n_flip < n_chan and n_guard == 0
    ev = collect_kv(capsys.readouterr().out.splitlines(), "[BNForge]")[-1]
    assert ev["mode"] == "signflip" and ev["n_flip"] == n_flip and ev["n_chan"] == n_chan and ev["n_guard"] == 0
    d_traj = float(np.sqrt(sum(float(np.sum((shadow[k].astype(np.float64) - up[i].astype(np.float64)) ** 2))
                               for k, i in enumerate(c._stat_w_idx))))
    assert ev["d_traj"] == pytest.approx(d_traj, rel=1e-5) and ev["d_stats"] > 0
    assert c._bnf_shadow is None


def test_signflip_with_all_heads_uploads_exactly_what_traj_uploads(monkeypatch):
    a, _, _ = _body_run("traj")
    b, _, _ = _body_run("signflip")
    up, _tv = _honest_upload(a)

    class _Heads:
        def random(self, n):
            return np.ones(n)

    import client.bn_forge_mixin as M
    monkeypatch.setattr(M, "placebo_rng", lambda *k: _Heads())
    oa, ob = a.on_upload(up, round_idx=2), b.on_upload(up, round_idx=2)
    assert all(np.array_equal(x, y) for x, y in zip(oa, ob))


def test_signflip_reaches_training_only_through_first_receipt(capsys, monkeypatch):
    off, *_ = _run(capsys, monkeypatch, "off")
    on, _clients, _ = _run(capsys, monkeypatch, "signflip")
    ev = collect_kv(on.splitlines(), "[BNForge]")
    assert ev and all(e["mode"] == "signflip" and e["n_batches"] > 0 and e["d_traj"] > 0 for e in ev)
    assert _lines(off, "[ChecksumW]") == _lines(on, "[ChecksumW]")
    assert _lines(off, "[Checksum]") != _lines(on, "[Checksum]")
