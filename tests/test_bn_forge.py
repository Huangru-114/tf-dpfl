"""
BNF（伪造上传的 BN 统计量；D-144 / 预注册 N-018）的本地守卫 —— 不需要 TF。

  · attack/bn_forge.py 的纯算术：replace_stats（复制、形状检查、不改入参）、ema（手算值）、forge_rng（只依赖三元组）；
  · 配置校验 validate 与自描述 [设定16]；开关登记在 alignment.EXTRA_SWITCHES、缺省 off；
  · edge_ref_spec.kl_weights_only 的手算值（一层、两个通道的高斯 KL）；
  · collect_metrics 解析 [设定16] / [ChecksumW] / [BNForge] / kl_w，老日志给 None / []；
  · 登记表（N-018 终稿，D-146）：BNFP 与 ERP 同格只差 bn_forge + 记录开关 + 探路的轮数；
    BNFC（集中格）与 ERP / ERC main-t1-collocated 同种子只差 bn_forge + update_geometry；
    BNFCF（分散格）与 ERF main-t1-distributed 同种子只差同样两个键，且等集中格过闸（bnfc-col-ok）才放行 —— 2026-12-06 已过闸，但 BNFC 判 b_weakened 后用户叫停（bnfcf-design，D-147）。

TF 侧（伪造值 == 手算 EMA、可训练权重逐位不变、首次接收通道、围栏反向锚点）在 tests/test_bn_forge_tf.py。
"""

import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "fedavg"))
sys.path.insert(0, str(ROOT / "harness"))

from attack import bn_forge as BF                           # noqa: E402
from defense import edge_ref_spec as S                      # noqa: E402
import alignment                                            # noqa: E402
import collect_metrics as CM                                # noqa: E402


def _cfg(**over):
    cfg = {"seed": 42,
           "backdoor": {"enabled": True, "malicious_strategy": "badpfl", "bn_forge": "clean"},
           "training": {"drift_correction": "hier_fedrep", "fedrep_bn_stats": "private", "local_epochs": 5},
           "data": {"batch_pipeline": "per_epoch", "batch_size": 32}}
    for path, v in over.items():
        d = cfg
        ks = path.split(".")
        for k in ks[:-1]:
            d = d.setdefault(k, {})
        d[ks[-1]] = v
    return cfg


# ── 纯算术 ───────────────────────────────────────────────────────────────────
def test_replace_stats_copies_and_does_not_touch_its_inputs():
    up = [np.arange(3, dtype=np.float32), np.ones((2, 2), np.float32), np.zeros(3, np.float32)]
    new = [np.full(3, 7.0)]
    keep = [u.copy() for u in up]
    out = BF.replace_stats(up, [2], new)
    assert all(np.array_equal(a, b) for a, b in zip(up, keep))            # 入参不变
    assert np.array_equal(out[2], [7, 7, 7]) and out[2].dtype == np.float32
    assert np.array_equal(out[0], up[0]) and out[0] is not up[0]           # 其余位置是副本
    new[0][:] = 0
    assert np.array_equal(out[2], [7, 7, 7])                               # 不与伪造值共享内存


def test_replace_stats_rejects_shape_and_count_mismatch():
    up = [np.zeros(3), np.zeros(4)]
    with pytest.raises(ValueError):
        BF.replace_stats(up, [1], [np.zeros(3)])
    with pytest.raises(ValueError):
        BF.replace_stats(up, [0, 1], [np.zeros(3)])


def test_ema_matches_the_hand_computed_recursion():
    # m0 = 1；b = 3, 5；momentum 0.9：m1 = 0.9 + 0.3 = 1.2；m2 = 1.08 + 0.5 = 1.58
    assert np.allclose(BF.ema([1.0], [[3.0], [5.0]], 0.9), [1.58], atol=0, rtol=1e-15)
    assert np.array_equal(BF.ema([2.0, 4.0], [], 0.9), [2.0, 4.0])


# ── signflip（安慰剂，D-148）─────────────────────────────────────────────────
def _sf_inputs():
    h = [np.array([0.0, 1.0, -2.0, 0.5], np.float32), np.array([1.0, 2.0, 0.5, 4.0], np.float32)]
    t = [np.array([0.3, 0.7, -1.0, 0.5], np.float32), np.array([2.0, 1.0, 0.5, 8.0], np.float32)]
    return h, t, [False, True]


class _Coins:
    """rng 替身：random(n) 依次吐预设的值（< 0.5 = 反面）。"""
    def __init__(self, *vals):
        self.vals = [np.asarray(v, np.float64) for v in vals]

    def random(self, n):
        v = self.vals.pop(0)
        assert v.size == n
        return v


def test_signflip_hand_values():
    h, t, isv = _sf_inputs()
    coins = _Coins([0.9, 0.1, 0.1, 0.7], [0.2, 0.2, 0.6, 0.3])
    out, n_flip, n_guard, n_tot = BF.signflip_stats(h, t, isv, coins)
    # 均值：反面 = 2h − t；正面 = t
    np.testing.assert_array_equal(out[0], np.array([0.3, 2 * 1.0 - 0.7, 2 * -2.0 - -1.0, 0.5], np.float32))
    # 方差：反面 = h² / t
    np.testing.assert_array_equal(out[1], np.array([1.0 / 2.0, 4.0 / 1.0, 0.5, 16.0 / 8.0], np.float32))
    assert (n_flip, n_guard, n_tot) == (5, 0, 8)                  # 2 + 3 个反面
    assert all(o.dtype == np.float32 for o in out)


def test_signflip_all_heads_is_exactly_traj_and_inputs_are_untouched():
    h, t, isv = _sf_inputs()
    h0, t0 = [a.copy() for a in h], [a.copy() for a in t]
    out, n_flip, _, _ = BF.signflip_stats(h, t, isv, _Coins([0.9] * 4, [0.5] * 4))   # 0.5 不算反面
    assert n_flip == 0
    for o, a in zip(out, t):
        np.testing.assert_array_equal(o, a)                     # 逐位 = traj
        assert o is not a
    for a, b in zip(h + t, h0 + t0):
        np.testing.assert_array_equal(a, b)


def test_signflip_mean_change_has_the_same_size_as_traj():
    """均值通道：|改后 − 真实| = |影子 − 真实|（大小与 traj 相同，只翻方向）。"""
    rng = np.random.default_rng(0)
    h = [rng.normal(size=1000).astype(np.float32)]
    t = [(h[0] + rng.normal(scale=0.1, size=1000)).astype(np.float32)]
    out, n_flip, _, n_tot = BF.signflip_stats(h, t, [False], BF.placebo_rng(42, 7, 3))
    np.testing.assert_allclose(np.abs(out[0].astype(np.float64) - h[0]), np.abs(t[0].astype(np.float64) - h[0]),
                               rtol=0, atol=2e-7)
    assert 400 < n_flip < 600 and n_tot == 1000                 # 硬币是公平的（1000 次里约一半反面）


def test_signflip_variance_guard():
    h = [np.array([1.0, 0.0, 2.0], np.float32)]
    t = [np.array([0.0, 1.0, 1e-30], np.float32)]               # t = 0、h = 0、h²/t 溢出 float32 也照算（float64 有限）
    out, n_flip, n_guard, _ = BF.signflip_stats(h, t, [True], _Coins([0.1, 0.1, 0.1]))
    assert n_guard == 2 and n_flip == 1                         # 前两个不翻（取 t），第三个翻
    np.testing.assert_array_equal(out[0][:2], t[0][:2])
    assert out[0][2] == np.float32(4.0 / np.float64(np.float32(1e-30)))


def test_signflip_rejects_mismatches():
    h, t, isv = _sf_inputs()
    with pytest.raises(ValueError):
        BF.signflip_stats(h, t[:1], isv, BF.placebo_rng(1, 2, 3))
    with pytest.raises(ValueError):
        BF.signflip_stats([h[0]], [t[1][:3]], [False], BF.placebo_rng(1, 2, 3))


def test_placebo_rng_is_its_own_stream():
    np.random.seed(0)
    a = BF.placebo_rng(42, 7, 3).random(5)
    np.random.seed(1)
    np.random.random(10)
    assert np.array_equal(a, BF.placebo_rng(42, 7, 3).random(5))
    assert not np.array_equal(a, BF.placebo_rng(42, 7, 4).random(5))
    assert not np.array_equal(a, BF.forge_rng(42, 7, 3).random(5))     # 与 clean 档的随机数不同
    assert BF.PLACEBO_RNG_TAG != BF.FORGE_RNG_TAG
    assert BF.SHADOW_MODES == ("traj", "signflip")


def test_forge_rng_depends_only_on_the_triplet_and_not_on_global_state():
    a = BF.forge_rng(42, 5, 3).random(4)
    np.random.seed(0)
    np.random.random(10)
    assert np.array_equal(a, BF.forge_rng(42, 5, 3).random(4))
    for other in ((43, 5, 3), (42, 6, 3), (42, 5, 4)):
        assert not np.array_equal(a, BF.forge_rng(*other).random(4))
    assert BF.FORGE_RNG_TAG not in (0x533, 0x9057, 0xF20E)


# ── 开关 / 校验 / 自描述 ─────────────────────────────────────────────────────
def test_switch_is_registered_off_by_default():
    sw = [s for s in alignment.EXTRA_SWITCHES if s.key == "backdoor.bn_forge"]
    assert len(sw) == 1
    assert alignment.get_switch({}, "backdoor.bn_forge") == "off"
    assert BF.MODES == ("off", "snap", "clean", "traj", "signflip")


def test_validate_accepts_the_bnf_configuration_and_off_is_always_fine():
    assert BF.validate(_cfg()) == []
    assert BF.validate(_cfg(**{"backdoor.bn_forge": "snap"})) == []
    assert BF.validate(_cfg(**{"backdoor.bn_forge": "traj"})) == []
    assert BF.validate(_cfg(**{"backdoor.bn_forge": "signflip"})) == []
    assert BF.validate({}) == []
    assert BF.validate(_cfg(**{"backdoor.bn_forge": "off", "training.drift_correction": "fedavg"})) == []


@pytest.mark.parametrize("over, word", [
    ({"backdoor.enabled": False}, "backdoor.enabled"),
    ({"backdoor.malicious_strategy": "vanilla"}, "Bad-PFL"),
    ({"training.drift_correction": "hier_fedper"}, "hier_fedrep"),
    ({"data.batch_pipeline": "legacy"}, "per_epoch"),
    ({"training.fedrep_bn_stats": "shared"}, "private"),
])
def test_validate_rejects_each_unsupported_combination(over, word):
    errs = BF.validate(_cfg(**over))
    assert len(errs) == 1 and word in errs[0]


def test_settings_row():
    assert BF.settings_row({}) == {"bn_forge": "off"}
    assert BF.settings_row(_cfg()) == {"bn_forge": "clean", "forge_epochs": 5}
    assert BF.settings_row(_cfg(**{"backdoor.bn_forge": "snap"})) == {"bn_forge": "snap", "forge_epochs": None}
    assert BF.settings_row(_cfg(**{"backdoor.bn_forge": "traj"})) == {"bn_forge": "traj", "forge_epochs": 5}
    assert BF.settings_row(_cfg(**{"backdoor.bn_forge": "signflip"})) == {"bn_forge": "signflip", "forge_epochs": 5}


# ── kl_w 手算值 ──────────────────────────────────────────────────────────────
def test_kl_weights_only_hand_value():
    # 一层两个通道；上传权重下逐样本矩 m1 = x、m2 = x²（逐样本方差 0）。
    #   上传：通道 0 样本 {0, 2} → μ = 1, σ² = 1；通道 1 样本 {1, 1} → μ = 1, σ² = 0
    #   下发：通道 0 样本 {1, 1} → μ = 1, σ² = 0；通道 1 样本 {1, 1} → μ = 1, σ² = 0
    x_up = np.array([[0.0, 1.0], [2.0, 1.0]])
    x_0 = np.ones((2, 2))
    eps = 1.0
    layers = [{"stage": "stem", "eps": eps}]
    got = S.kl_weights_only([(x_up, x_up ** 2)], [(x_0, x_0 ** 2)], layers)
    # 通道 0：KL(N(1, 2) ‖ N(1, 1)) = ½(ln(1/2) + 2 − 1)；通道 1：0
    want = 0.5 * (0.5 * (np.log(0.5) + 2.0 - 1.0) + 0.0)
    assert got == pytest.approx(want, rel=1e-12)
    assert S.kl_weights_only([(x_0, x_0 ** 2)], [(x_0, x_0 ** 2)], layers) == 0.0
    assert S.SCORE_FIELDS[-1] == "kl_w" and S.SCORE_FIELDS[-2] == "admitted"      # 只在末尾追加


# ── collect_metrics ──────────────────────────────────────────────────────────
LOG_NEW = "\n".join([
    "[设定16] bn_forge=clean | forge_epochs=5",
    "[Checksum] Round 1 | global=aaaa",
    "[ChecksumW] Round 1 | global=bbbb",
    "[BNForge] Round 1 | client=7 | mode=clean | n_batches=60 | d_stats=0.123456 | t=1.5",
    "[BNForge] Round 2 | client=8 | mode=clean | n_batches=60 | d_stats=0.2 | t=1.4",
    "[Checksum] Round 2 | global=cccc",
    "[ChecksumW] Round 2 | global=dddd",
])


def test_collect_parses_the_new_lines():
    m = CM.collect(LOG_NEW)
    assert m["run"]["bn_forge"] == "clean" and m["run"]["forge_epochs"] == 5
    assert m["checksums_w"] == [{"round": 1, "global": "bbbb"}, {"round": 2, "global": "dddd"}]
    assert [c["global"] for c in m["checksums"]] == ["aaaa", "cccc"]              # [ChecksumW] 不混进 [Checksum]
    ev = m["bn_forge_events"]
    assert ev["columns"] == ["round", "client", "mode", "n_batches", "d_stats", "t", "d_traj", "n_flip", "n_guard", "n_chan"]
    assert ev["rows"] == [[1, 7, "clean", 60, 0.123456, 1.5, None, None, None, None],
                          [2, 8, "clean", 60, 0.2, 1.4, None, None, None, None]]


def test_collect_parses_the_signflip_columns():
    m = CM.collect("[设定16] bn_forge=signflip | forge_epochs=5\n"
                   "[BNForge] Round 3 | client=7 | mode=signflip | n_batches=60 | d_stats=0.5 | t=1.5 | "
                   "d_traj=0.4 | n_flip=1200 | n_guard=0 | n_chan=2400\n")
    assert m["run"]["bn_forge"] == "signflip" and m["run"]["forge_epochs"] == 5
    assert m["bn_forge_events"]["rows"] == [[3, 7, "signflip", 60, 0.5, 1.5, 0.4, 1200, 0, 2400]]


def test_old_logs_parse_to_none_and_empty():
    m = CM.collect("[Checksum] Round 1 | global=aaaa\n")
    assert m["run"]["bn_forge"] is None and m["run"]["forge_epochs"] is None
    assert m["checksums_w"] == [] and m["bn_forge_events"]["rows"] == []
    assert "kl_w" in CM.EDGE_REF_SCORE_COLUMNS


def test_off_runs_print_only_the_mode():
    m = CM.collect("[设定16] bn_forge=off\n")
    assert m["run"]["bn_forge"] == "off" and m["run"]["forge_epochs"] is None


# ── 登记表 ───────────────────────────────────────────────────────────────────
yaml = pytest.importorskip("yaml")
import registry as R                                       # noqa: E402

REG = ROOT / "experiments/defense/edge-native/registry.yaml"
META = {"meta.group", "meta.run_id"}


def _flat(d, p=""):
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            out.update(_flat(v, p + k + "."))
        else:
            out[p + k] = v
    return out


def _diff(a, b):
    fa, fb = _flat(a), _flat(b)
    return {k for k in set(fa) | set(fb) if fa.get(k, "<absent>") != fb.get(k, "<absent>")}


@pytest.fixture(scope="module")
def reg():
    return R.Registry(REG)


def test_bnf_run_ids(reg):
    ids = sorted(r["run_id"] for r in reg.runs() if r["group"].startswith("BNF"))
    assert ids == sorted(["BNFP__off__s42", "BNFP__clean__s42", "BNFP__traj__s42"]
                         + [f"BNFC__main-t1-collocated-traj__s{s}" for s in (42, 43, 44)]
                         + [f"BNFCF__main-t1-distributed-traj__s{s}" for s in (42, 43, 44)]
                         + [f"BNFS__main-t1-collocated-signflip__s{s}" for s in (42, 43, 44)]
                         + [f"BNFD__{f}__s{s}" for f in ("off", "traj") for s in (42, 43, 44)])   # N-020（D-149）
    assert not any(r["group"] in ("BNFO", "BNFF") for r in reg.runs())      # 旧方案作废（D-146）


def test_bnfp_differs_from_erp_only_in_length_recording_and_mode(reg):
    by = {r["run_id"]: r for r in reg.runs()}
    erp = reg.declared_config(by["ERP__main-t0-collocated__s42"])
    off = reg.declared_config(by["BNFP__off__s42"])
    clean = reg.declared_config(by["BNFP__clean__s42"])
    traj = reg.declared_config(by["BNFP__traj__s42"])
    base = {"federation.n_rounds", "evaluation.update_geometry", "backdoor.bn_forge"} | META
    assert _diff(off, erp) == _diff(clean, erp) == _diff(traj, erp) == base
    assert (off["backdoor"]["bn_forge"], clean["backdoor"]["bn_forge"], traj["backdoor"]["bn_forge"]) == ("off", "clean", "traj")
    assert off["federation"]["n_rounds"] == 4


def _control(by, group_by_seed, cell, seed):
    g = group_by_seed[seed]
    return by[f"{g}__{cell}__s{seed}"]


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_bnfc_differs_from_its_no_defense_control_only_in_mode_and_geometry(reg, seed):
    by = {r["run_id"]: r for r in reg.runs()}
    a = reg.declared_config(by[f"BNFC__main-t1-collocated-traj__s{seed}"])
    b = reg.declared_config(_control(by, {42: "ERP", 43: "ERC", 44: "ERC"}, "main-t1-collocated", seed))
    assert _diff(a, b) == {"backdoor.bn_forge", "evaluation.update_geometry"} | META
    assert a["backdoor"]["bn_forge"] == "traj" and a["evaluation"]["update_geometry"] is True
    assert a["defense"]["edge_ref"]["mode"] == "observe" and a["federation"]["n_rounds"] == 60


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_bnfs_differs_from_bnfc_only_in_mode(reg, seed):
    """安慰剂（D-148）与伪造臂只差档位；与诚实对照只差档位 + 只记录的几何。"""
    by = {r["run_id"]: r for r in reg.runs()}
    p = reg.declared_config(by[f"BNFS__main-t1-collocated-signflip__s{seed}"])
    f = reg.declared_config(by[f"BNFC__main-t1-collocated-traj__s{seed}"])
    h = reg.declared_config(_control(by, {42: "ERP", 43: "ERC", 44: "ERC"}, "main-t1-collocated", seed))
    assert _diff(p, f) == {"backdoor.bn_forge"} | META
    assert _diff(p, h) == {"backdoor.bn_forge", "evaluation.update_geometry"} | META
    assert p["backdoor"]["bn_forge"] == "signflip"


def test_bnfs_is_released_and_materialized(reg):
    assert set(reg.unmet_requires("BNFS")) <= {"audit"}
    assert {"bnfs-prereg", "bnfs-code"} <= set(reg.groups["BNFS"]["requires"])
    idx = (ROOT / "experiments/defense/edge-native/configs/INDEX.tsv").read_text()
    for s in (42, 43, 44):
        assert f"BNFS__main-t1-collocated-signflip__s{s}" in idx


@pytest.mark.parametrize("seed", [42, 43, 44])
def test_bnfcf_differs_from_erf_only_in_mode_and_geometry(reg, seed):
    by = {r["run_id"]: r for r in reg.runs()}
    a = reg.declared_config(by[f"BNFCF__main-t1-distributed-traj__s{seed}"])
    b = reg.declared_config(by[f"ERF__main-t1-distributed__s{seed}"])
    assert _diff(a, b) == {"backdoor.bn_forge", "evaluation.update_geometry"} | META
    assert a["defense"]["edge_ref"] == {"mode": "filter", "score": "mix_res", "threshold": 0.120629}


def test_bnf_configs_pass_validation(reg):
    from config_validate import validate_config
    for r in reg.runs():
        if r["group"].startswith("BNF"):
            validate_config(reg.declared_config(r))


def test_bnfcf_is_gated_on_the_collocated_cell(reg):
    assert set(reg.unmet_requires("BNFP")) <= {"audit"}
    assert set(reg.unmet_requires("BNFC")) <= {"audit"}                     # N-018 终稿已确认（bnf-prereg）
    assert "bnfc-col-ok" in reg.groups["BNFCF"]["requires"]                # 闸写在登记表里，不是口头约定


def test_bnfc_col_ok_is_backed_by_a_passing_gate(reg):
    """bnfc-col-ok 进 available（2026-12-06）的依据：BNFC 三个种子回传、gate 判 pass。
    回传文件被换掉或闸改了口径而 token 还在 → 这里红。"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("bnf_verdict", ROOT / "harness/bnf_verdict.py")
    B = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(B)
    import json
    d = ROOT / "experiments/defense/edge-native/results/P2/BNFC"
    files = {s: d / f"BNFC__main-t1-collocated-traj__s{s}.metrics.json" for s in (42, 43, 44)}
    assert "bnfc-col-ok" in reg.available
    assert all(f.exists() for f in files.values())
    g = B.gate_col({s: json.loads(f.read_text()) for s, f in files.items()})
    assert g["verdict"] == "pass", g["reasons"]
    assert "bnfc-col-ok" not in reg.unmet_requires("BNFCF")


def test_bnfcf_is_on_hold_after_the_unexpected_collocated_result(reg):
    """D-147：BNFC 判 b_weakened（F-145）后用户叫停分散格 —— bnfcf-design 不在 available 里，
    INDEX 里就没有 BNFCF，submit.sh 不带 RUN_GROUPS 也交不出去。设计定下来、改完 N-018 才放。"""
    assert "bnfcf-design" in reg.groups["BNFCF"]["requires"]
    assert "bnfcf-design" in reg.unmet_requires("BNFCF")


def test_only_the_collocated_cell_is_materialized():
    idx = (ROOT / "experiments/defense/edge-native/configs/INDEX.tsv").read_text()
    cfg = ROOT / "experiments/defense/edge-native/configs"
    for s in (42, 43, 44):
        assert f"BNFC__main-t1-collocated-traj__s{s}" in idx
        assert f"BNFCF__main-t1-distributed-traj__s{s}" not in idx
        assert not (cfg / f"BNFCF__main-t1-distributed-traj__s{s}.yaml").exists()
