"""harness/baseline_verdict.py（N-021 MEDH / N-022 FLTP + FLT）：标签的每个分支、闸、真实数据上的冒烟。"""
import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "harness"))

import baseline_verdict as B  # noqa: E402

SNAP = ROOT / "experiments/defense/edge-native/results/P2/SNAP"


@pytest.mark.parametrize("main,cost,want,flags", [
    ([0.6, 0.55, 0.7], [0.01, 0.0, 0.02], "meets_goal", []),
    ([0.9, 0.2, 0.6], [0.01, 0.01, 0.01], "meets_goal", []),          # 均值 0.567 ≥ 0.5 → mean 强度
    ([0.6, 0.55, 0.7], [0.01, 0.0, 0.05], "partial", ["accuracy_bound"]),   # 有种子 c > 0.04
    ([0.6, 0.55, 0.7], [0.03, 0.03, 0.03], "partial", ["accuracy_bound"]),  # 均值 c > 0.02
    ([0.2, 0.15, 0.3], [0.0, 0.0, 0.0], "partial", []),
    ([0.05, -0.05, 0.0], [0.0, 0.0, 0.0], "no_effect", []),
    ([-0.2, -0.15, -0.3], [0.0, 0.0, 0.0], "harmful", []),
    ([0.3, -0.2, 0.0], [0.0, 0.0, 0.0], "mixed", []),
    ([0.15, 0.0, 0.0], [0.0, 0.0, 0.0], "inconclusive", []),
])
def test_classify(main, cost, want, flags):
    c = B.classify(main, cost)
    assert c["label"] == want and c["flags"] == flags


def test_classify_strength():
    assert B.classify([0.6, 0.55, 0.7], [0, 0, 0])["strength"] == "consistent"
    assert B.classify([0.9, 0.2, 0.6], [0, 0, 0])["strength"] == "mean"
    assert B.classify([0.2, 0.15, 0.3], [0, 0, 0])["strength"] == "consistent"


def test_accuracy_bound_edges_are_inclusive():
    assert B.classify([0.6] * 3, [0.02, 0.02, 0.02])["label"] == "meets_goal"
    assert B.classify([0.6] * 3, [0.0, 0.0, 0.04])["label"] == "meets_goal"
    assert B.classify([0.6] * 3, [0.0, 0.0, 0.0401])["label"] == "partial"


# ── judge：量与闸打桩，只测拼装 ───────────────────────────────────────────────
def _fake(seed, **run):
    return {"run": {"seed": seed, "client_fraction": 0.1, **run}, "client_failures": []}


def test_judge_wires_diffs_and_signs(monkeypatch):
    q = {("c", 42): 0.9, ("c", 43): 0.8, ("c", 44): 0.85, ("a", 42): 0.2, ("a", 43): 0.25, ("a", 44): 0.3}
    monkeypatch.setattr(B, "supp_gate", lambda m, **kw: [])
    monkeypatch.setattr(B, "run_quantities", lambda m: {
        "V": q[(m["arm"], m["run"]["seed"])], "B0": 0.95, "P": 0.6,
        "MTA": 0.70 if m["arm"] == "c" else 0.69, "margin_p50": None, "margin_v": None})
    ctrl = {s: {**_fake(s), "arm": "c"} for s in B.SEEDS}
    arm = {s: {**_fake(s), "arm": "a"} for s in B.SEEDS}
    r = B.judge(ctrl, arm, placement="collocated", defense="median", layers=["edge"])
    assert r["verdict"] == "meets_goal" and r["main_quantity"] == "V"
    assert r["d_main"]["per_seed"] == [0.7, 0.55, 0.55]
    assert r["cost"]["per_seed"] == [0.01, 0.01, 0.01]
    assert r["d_B0"]["label"] == "null"


def test_judge_gates(monkeypatch):
    monkeypatch.setattr(B, "supp_gate", lambda m, **kw: [])
    monkeypatch.setattr(B, "run_quantities", lambda m: {"V": 0.5, "B0": 0.3, "P": 0.3, "MTA": 0.7})
    ctrl = {s: _fake(s) for s in B.SEEDS}
    arm = {s: _fake(s) for s in B.SEEDS}
    assert B.judge(ctrl, arm, placement="collocated", defense="median")["verdict"] == "invalid_no_attack"
    bad = copy.deepcopy(arm)
    bad[43]["run"]["client_fraction"] = 0.2
    r = B.judge(ctrl, bad, placement="collocated", defense="median")
    assert r["verdict"] == "invalid" and any("client_fraction" in x for x in r["reasons"])
    r = B.judge(ctrl, {42: arm[42]}, placement="collocated", defense="median")
    assert r["verdict"] == "invalid" and any("种子" in x for x in r["reasons"])
    r = B.judge(ctrl, arm, placement="collocated", defense="median", client_fraction=0.2)
    assert r["verdict"] == "invalid"                       # MEDH：两臂都要 0.2
    bad = copy.deepcopy(arm)
    bad[44]["client_failures"] = [{"cid": 3}]
    assert B.judge(ctrl, bad, placement="collocated", defense="median")["verdict"] == "invalid"


@pytest.mark.skipif(not SNAP.exists(), reason="SNAP 结果不在盘上")
@pytest.mark.parametrize("placement", ["collocated", "distributed"])
def test_real_snap_against_itself_is_no_effect(placement):
    """冒烟（真实 metrics.json）：对照 = 防御 = SNAP 同一份 → 闸全过、所有差恰为 0 → no_effect。"""
    runs = {s: json.loads((SNAP / f"SNAP__{placement}__s{s}.metrics.json").read_text()) for s in B.SEEDS}
    r = B.judge(runs, runs, placement=placement, defense="none")
    assert r["reasons"] == [] and r["verdict"] == "no_effect"
    assert r["d_main"]["per_seed"] == [0.0, 0.0, 0.0]
    assert r["main_quantity"] == ("V" if placement == "collocated" else "P")
    # 反向锚点：防御名对不上 → 闸拦下
    assert B.judge(runs, runs, placement=placement, defense="fltrust")["verdict"] == "invalid"


# ── FLTP ────────────────────────────────────────────────────────────────────
def _fltp(ts_benign=0.4, checks=("a", "b", "c", "d"), drop_row=False):
    rows = []
    for g in range(1, 5):
        for e in range(4):
            for er in range(1, 6):
                if drop_row and (g, e, er) == (4, 3, 5):
                    continue
                rows.append([g, e, (g - 1) * 5 + er, er, 50 + e, ts_benign, 0.5, 1.0, 2.0, 1.0, 500])
                rows.append([g, e, (g - 1) * 5 + er, er, 6, 0.0, -0.1, 1.0, 2.0, 1.0, 500])
    return {"exit_code": 0, "errors": [], "client_failures": [],
            "run": {"defense": "fltrust", "defense_layers": ["edge"], "n_rounds": 4, "n_edges": 4,
                    "edge_rounds": 5, "malicious_ids": [6]},
            "checksums": [{"round": i + 1, "global": c} for i, c in enumerate(checks)],
            "fltrust_scores": {"columns": ["round", "edge_id", "effective_round", "edge_round", "cid", "ts", "cos",
                                           "norm", "g0_norm", "root_loss", "n_clean"], "rows": rows}}


def test_fltp_pass_and_each_gate():
    assert B.judge_fltp(_fltp(), _fltp())["verdict"] == "pass"
    assert B.judge_fltp(_fltp(), _fltp(checks=("a", "b", "x", "d")))["verdict"] == "invalid"
    assert B.judge_fltp(_fltp(drop_row=True), _fltp())["verdict"] == "invalid"
    assert B.judge_fltp(_fltp(ts_benign=0.0), _fltp(ts_benign=0.0))["verdict"] == "invalid"
    m = _fltp()
    m["run"]["defense_layers"] = ["edge", "cloud"]
    assert B.judge_fltp(m, _fltp())["verdict"] == "invalid"


def test_trust_readout():
    t = B.trust_readout(_fltp())
    assert t["auroc_benign_over_attacker"]["all"] == 1.0
    assert t["zeroed"][0] == {"rounds": [1, 10], "attacker": 1.0, "benign": 0.0}
