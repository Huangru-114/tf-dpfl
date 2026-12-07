"""harness/matched_topology.py（N-023）：读数口径（真实 SNAP 锚点）、闸、标签与拆分（合成三臂）。"""
import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "harness"))

import matched_topology as M  # noqa: E402
from d0_power import run_quantities  # noqa: E402

SNAP = ROOT / "experiments/defense/edge-native/results/P2/SNAP"
need_snap = pytest.mark.skipif(not SNAP.exists(), reason="SNAP 结果不在盘上")


def _snap(p, s):
    return json.loads((SNAP / f"SNAP__{p}__s{s}.metrics.json").read_text())


# ── 真实数据锚点 ──────────────────────────────────────────────────────────────
@need_snap
@pytest.mark.parametrize("placement", ["collocated", "distributed"])
@pytest.mark.parametrize("seed", [42, 43, 44])
def test_h5_readout_equals_run_quantities(placement, seed):
    """H5 臂逐点显式读的 V / B0 / P / MTA = d0_power.run_quantities（末 10 个定义点）——口径与论文其余各处相同。"""
    m = _snap(placement, seed)
    q, rq = M.quantities(m), run_quantities(m)
    assert q["missing"] == []
    for k in ("V", "B0", "P", "MTA"):
        if rq[k] is None:
            assert q[k] is None
        else:
            assert q[k] == pytest.approx(rq[k], abs=1e-12), k


@need_snap
@pytest.mark.parametrize("placement", ["collocated", "distributed"])
def test_client_level_groups_reproduce_the_per_edge_table(placement):
    """F 臂的口径：组值 = 该组良性端客户端 ASR 的不加权均值。在 SNAP 第 60 云轮上与逐边缘表一致（打印精度内）。"""
    m = _snap(placement, 42)
    cf = m["client_final"]
    fake = {"run": {**m["run"], "virtual_groups": 4},
            "client_rounds": [{"round": cf["round"], "client_id": cf["client_id"], "malicious": cf["malicious"],
                               "asr": cf["asr"], "acc": cf["acc"], "n": cf["n"]}]}
    for g in range(4):
        got = M.group_series(fake, g)[cf["round"]]
        want = M.edge_by_round(m, g)[cf["round"]]
        assert got == pytest.approx(want, abs=6e-4), g


@need_snap
def test_snap_cannot_pose_as_the_other_two_arms():
    """反向锚点：拿 SNAP 冒充 H1 / F → n_edges / virtual_groups / 300 有效轮的闸拦下。"""
    runs = {s: _snap("collocated", s) for s in M.SEEDS}
    r = M.judge(runs, runs, runs, "collocated")
    assert r["verdict"] == "invalid"
    assert any("virtual_groups" in x for x in r["reasons"])
    assert not any(x.startswith("H5") for x in r["reasons"])      # H5 本身过闸
    assert not any(x.startswith("H1") for x in r["reasons"])      # SNAP 当 H1：配置上恰好过（同为 4 边缘、300 有效轮）


# ── 合成三臂 ────────────────────────────────────────────────────────────────
def _arm(kind, seed, *, g_asr, P, mta=0.8, mpe=(10, 0, 0, 0), mal_rounds=None):
    """kind ∈ H5 / H1 / F。g_asr：四个组的良性端 ASR（每个评估点相同）。"""
    R = 5 if kind == "H5" else 1
    n = 300 // R
    pts = [t // R for t in range(5, 301, 5)]
    run = {"seed": seed, "edge_rounds": R, "n_rounds": n, "n_edges": 1 if kind == "F" else 4,
           "virtual_groups": 4 if kind == "F" else "none", "malicious_per_edge": list(mpe),
           "malicious_ids": [6, 7], "alignment": {"template": "p2"},
           "data": {"index_sha": f"sha{seed}", "clients_per_edge": 25}}
    m = {"run": run, "exit_code": 0, "errors": [], "client_failures": [],
         "rounds": [{"round": g, "local_benign_asr": P if g in pts else None} for g in range(1, n + 1)],
         "acc_rounds": [{"round": g, "pm_acc": mta} for g in range(1, n + 1)]}
    # 攻击者 6 在 H5 云轮 3、10 参与（第 3 云轮的第 2 个 edge 轮 = 有效轮 12）
    eff = mal_rounds or {"6": [12, 48], "7": [100]}
    m["malicious_participation_by_client"] = {c: sorted({-(-t // R) for t in ts}) for c, ts in eff.items()}
    if kind == "F":
        mal = {6, 7}
        m["client_rounds"] = [{"round": g, "client_id": list(range(100)),
                               "malicious": [c in mal for c in range(100)],
                               "asr": [1.0 if c in mal else g_asr[c // 25] for c in range(100)],
                               "acc": [0.8] * 100, "n": [125] * 100} for g in pts]
    else:
        m["per_edge_rounds"] = {str(g): [{"edge_id": e, "client_benign": g_asr[e]} for e in range(4)] for g in pts}
    return m


def _three(h5g, h1g, fg, P=(0.6, 0.6, 0.6), mpe=(10, 0, 0, 0)):
    mk = lambda kind, gs, i, s: _arm(kind, s, g_asr=gs[i] if isinstance(gs[0], tuple) else gs, P=P[i] if isinstance(P, tuple) else P, mpe=mpe)  # noqa: E731
    return ({s: mk("H5", h5g, i, s) for i, s in enumerate(M.SEEDS)},
            {s: mk("H1", h1g, i, s) for i, s in enumerate(M.SEEDS)},
            {s: mk("F", fg, i, s) for i, s in enumerate(M.SEEDS)})


def test_synthetic_hier_amplifies_and_decomposition():
    h5, h1, f = _three((0.9, 0.7, 0.7, 0.7), (0.9, 0.5, 0.5, 0.5), (0.9, 0.3, 0.3, 0.3))
    r = M.judge(h5, h1, f, "collocated")
    assert r["reasons"] == [] and r["verdict"] == "hier_amplifies" and r["strength"] == "consistent"
    assert r["main"]["V"]["per_seed"] == [0.4, 0.4, 0.4] and r["main"]["V"]["v2"] == "consistent_pos"
    assert r["main"]["B0"]["label"] == "topology_neutral"
    assert r["decomposition"]["V"]["frequency"]["per_seed"] == [0.2, 0.2, 0.2]
    assert r["decomposition"]["V"]["grouping"]["label"] == "hier_amplifies"


def test_synthetic_contains_neutral_and_distributed():
    h5, h1, f = _three((0.9, 0.1, 0.1, 0.1), (0.9, 0.2, 0.2, 0.2), (0.9, 0.5, 0.5, 0.5))
    assert M.judge(h5, h1, f, "collocated")["verdict"] == "hier_contains"
    h5, h1, f = _three((0.9, 0.5, 0.5, 0.5), (0.9, 0.5, 0.5, 0.5), (0.9, 0.52, 0.48, 0.5))
    assert M.judge(h5, h1, f, "collocated")["verdict"] == "topology_neutral"
    d5, d1, df = _three((0.5,) * 4, (0.5,) * 4, (0.5,) * 4, mpe=(3, 3, 2, 2))
    for s, (a, b) in zip(M.SEEDS, ((0.8, 0.6), (0.75, 0.6), (0.68, 0.6))):
        for g in d5[s]["rounds"]:
            if g["local_benign_asr"] is not None:
                g["local_benign_asr"] = a
        for g in df[s]["rounds"]:
            if g["local_benign_asr"] is not None:
                g["local_benign_asr"] = b
    r = M.judge(d5, d1, df, "distributed")
    assert r["verdict"] == "hier_amplifies" and r["strength"] == "mean" and set(r["main"]) == {"P"}


def test_gates():
    base = _three((0.9, 0.5, 0.5, 0.5), (0.9, 0.5, 0.5, 0.5), (0.9, 0.5, 0.5, 0.5))
    assert M.judge(*base, "collocated")["reasons"] == []

    def broken(arm, s, fn):
        arms = copy.deepcopy(base)
        fn(arms[arm][s])
        return M.judge(*arms, "collocated")
    assert broken(2, 43, lambda m: m["run"].update(malicious_ids=[6, 8]))["verdict"] == "invalid"
    assert broken(2, 44, lambda m: m["run"]["data"].update(index_sha="other"))["verdict"] == "invalid"
    assert broken(2, 42, lambda m: m["run"].update(virtual_groups="none"))["verdict"] == "invalid"
    assert broken(1, 42, lambda m: m["malicious_participation_by_client"].update({"6": [12, 51]}))["verdict"] == "invalid"
    assert broken(1, 43, lambda m: m.update(client_failures=[1]))["verdict"] == "invalid"
    assert broken(1, 44, lambda m: m["acc_rounds"].pop())["verdict"] == "invalid"           # 没跑满
    r = broken(2, 42, lambda m: m["client_rounds"].pop())                                    # 缺最后一个评估点
    assert r["verdict"] == "invalid" and any("缺" in x for x in r["reasons"])


def test_participation_folding():
    """有效轮 → H5 云轮：H1 的第 12 轮与 H5 第 3 云轮第 2 个 edge 轮是同一个有效轮。"""
    h1 = _arm("H1", 42, g_asr=(0.5,) * 4, P=0.5)
    h5 = _arm("H5", 42, g_asr=(0.5,) * 4, P=0.5)
    assert M.mal_cloud_rounds(h1) == M.mal_cloud_rounds(h5) == {"6": {3, 10}, "7": {20}}


def test_t50():
    m = _arm("H1", 42, g_asr=(0.5,) * 4, P=0.6)
    assert M.t50(m) == 5
    m5 = _arm("H5", 42, g_asr=(0.5,) * 4, P=0.6)
    assert M.t50(m5) == 5
    m["rounds"][4]["local_benign_asr"] = 0.4
    assert M.t50(m) == 10
