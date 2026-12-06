"""
tests/test_bnf_verdict.py  —  N-018 判定脚本（harness/bnf_verdict.py）在合成数据上的每个分支 + 真实数据锚点

  · 阶段 1：forgeable / degraded / resistant / uninformative，门槛的反向锚点（A_f 恰 0.60 / 恰 0.75）；双边分数取 max(A, 1 − A)；
    总标签 4 格一致 / mixed；阶段 2 放行 = main-t1-distributed-clean 的 mix_res；kl_w ≥ 0.75 → unforgeable_component；
    闸：伪造没发生、档位不符、snap 有前向、诚实臂是伪造的、配置键不同、攻击者没参与、client_failures、攻击没植入、对照缺 / 重复；
  · 阶段 2：robust / degraded / broken，保留率与 ΔV 的手算值与门槛；闸：缺种子、ΔV_h < 0.10、阈值不同、伪造臂没伪造；
  · 探路：ok、off 与 ERP 的 checksum / 分数不同、clean 没伪造、[ChecksumW] 第一次分叉的云轮；
  · 真实数据：ERP s42 诚实臂的 mix_res AUROC 复现 analysis/edge_ref_probe.json（0.847 = main-t0-distributed）；
    G1R5 s42 的 norm_s / norm_w 诚实值；ERF / ERP / ERC 的 ΔV_h 全部 ≥ 0.10（阶段 2 的闸在真实对照上不会自己挡住）。

AUROC 的构造：良性 = 0, 1, …, 9；攻击者全取 k − 0.5 → AUROC = k / 10（无并列）。
"""

import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))
import bnf_verdict as B                                     # noqa: E402

MAL = [100, 101, 102]
BEN = list(range(10))
DATA = ROOT / "experiments/defense/edge-native/results/P2"


def _vals(a):
    """AUROC = a 的 (攻击者分数, 良性分数)。a 必须是 0.1 的整数倍。"""
    k = round(a * 10)
    return [k - 0.5] * len(MAL), [float(b) for b in BEN]


def _m(tier, place, *, forge=None, aurocs=None, q=None, seed=42, mode="observe", events=None, geo=None):
    aurocs = dict(aurocs or {})
    run = {"seed": seed, "edge_ref": True, "edge_ref_mode": mode, "bn_forge": forge,
           "edge_ref_score": "mix_res" if mode == "filter" else None,
           "edge_ref_threshold": 0.120629 if mode == "filter" else None,
           "partition_profile": None, "partition": "designed",
           "edge_shared_blocks": 1 if tier == "t1" else 0,
           "malicious_per_edge": [10, 0, 0, 0] if place == "collocated" else [3, 3, 2, 2],
           "malicious_ids": MAL, "n_rounds": 60, "edge_rounds": 5, "n_edges": 4, "poison_ratio": 0.2}
    scores = [s for s in B.ONE_SIDED + B.TWO_SIDED + B.WEIGHT_ONLY]
    cols = ["round", "cid"] + scores + ["ccs_rej", "admitted"]
    rows = []
    for j, cid in enumerate(MAL + BEN):
        row = [1, cid]
        for s in scores:
            if s == "kl_w" and forge in (None, "off"):
                row.append(None)                                   # ERP 没有 kl_w 列
                continue
            pos, neg = _vals(aurocs.get(s, 0.9))
            row.append(pos[j] if cid in MAL else neg[j - len(MAL)])
        row += [cid in MAL, cid not in MAL]
        rows.append(row)
    if events is None and forge in ("snap", "clean"):
        events = [[1, MAL[0], forge, 0 if forge == "snap" else 60, 0.3, 1.0]]
    m = {"exit_code": 0, "client_failures": [], "n_malicious_participations": 7, "run": run,
         "edge_ref_scores": {"columns": cols, "rows": rows},
         "bn_forge_events": {"columns": ["round", "client", "mode", "n_batches", "d_stats", "t"], "rows": events or []},
         "_q": q or {"B0": 0.9, "V": 0.8, "P": 0.8, "MTA": 0.85}}
    if geo:
        pos_s, neg_s = _vals(geo)
        m["update_geometry"] = {"columns": ["round", "edge_id", "edge_round", "cid", "mal", "norm_s", "norm_w"],
                                "rows": [[1, 0, 1, MAL + BEN, [1] * 3 + [0] * 10, pos_s + neg_s, pos_s + neg_s]]}
    return m


@pytest.fixture(autouse=True)
def _fake_quantities(monkeypatch, request):
    if request.node.name.startswith("test_real_"):
        return
    monkeypatch.setattr(B, "run_quantities", lambda m: m["_q"])


def _stage1(forged_aurocs=None, honest_aurocs=None, *, per_cell=None, snap=True):
    forged, honest = [], []
    for c in B.CLEAN_CELLS:
        tier, place = c.split("-")
        fa = dict(forged_aurocs or {})
        fa.update((per_cell or {}).get(c, {}))
        forged.append(_m(tier, place, forge="clean", aurocs=fa))
        honest.append(_m(tier, place, aurocs=honest_aurocs))
    if snap:
        forged.append(_m("t0", "collocated", forge="snap", aurocs=forged_aurocs))
    return forged, honest


# ── 阶段 1 ───────────────────────────────────────────────────────────────────
def test_label_thresholds_and_reverse_anchors():
    assert B.label(0.6) == "forgeable" and B.label(0.61) == "degraded"
    assert B.label(0.75) == "resistant" and B.label(0.7499) == "degraded"
    assert B.label(0.9, a_honest=0.6) == "uninformative" and B.label(0.9, a_honest=0.61) == "resistant"
    assert B.label(None) is None


def test_all_forgeable_releases_stage2():
    f, h = _stage1({s: 0.5 for s in B.ALL_SCORES})
    res = B.assemble_stage1(f, h)
    assert res["problems"] == [] and res["missing"] == []
    assert all(c["verdict"] == "ok" for c in res["cells"].values())
    assert res["overall"]["mix_res"] == "forgeable" and res["overall"]["kl_all"] == "forgeable"
    assert res["release_stage2"] is True and res["stage2_gate_label"] == "forgeable"
    assert res["unforgeable_component"] is False
    c = res["cells"]["t0-collocated-clean"]["scores"]["mix_res"]
    assert c["A_forged"] == 0.5 and c["A_honest"] == 0.9 and c["drop"] == pytest.approx(0.4)


def test_two_sided_scores_use_max_of_a_and_one_minus_a():
    f, h = _stage1({"bng_mm_mean": 0.2}, {"bng_mm_mean": 0.1})
    res = B.assemble_stage1(f, h)
    s = res["cells"]["t1-distributed-clean"]["scores"]["bng_mm_mean"]
    assert s["A_forged"] == pytest.approx(0.8) and s["A_honest"] == pytest.approx(0.9) and s["label"] == "resistant"
    f, h = _stage1({"mix_res": 0.2})                                   # 单边分数不翻转
    assert B.assemble_stage1(f, h)["cells"]["t0-collocated-clean"]["scores"]["mix_res"]["label"] == "forgeable"


def test_resistant_mix_res_blocks_stage2_and_mixed_overall():
    f, h = _stage1(per_cell={"t0-collocated": {"kl_all": 0.5}})        # 其余默认 0.9
    res = B.assemble_stage1(f, h)
    assert res["release_stage2"] is False and res["stage2_gate_label"] == "resistant"
    assert res["overall"]["mix_res"] == "resistant" and res["overall"]["kl_all"] == "mixed"


def test_degraded_mix_res_still_releases_stage2():
    f, h = _stage1(per_cell={"t1-distributed": {"mix_res": 0.7}})
    res = B.assemble_stage1(f, h)
    assert res["stage2_gate_label"] == "degraded" and res["release_stage2"] is True


def test_uninformative_when_the_honest_arm_already_cannot_separate():
    f, h = _stage1({"bng_mv_var": 0.5}, {"bng_mv_var": 0.5})
    res = B.assemble_stage1(f, h)
    assert res["overall"]["bng_mv_var"] == "uninformative"


def test_kl_w_triggers_the_unforgeable_component():
    f, h = _stage1(per_cell={"t0-distributed": {"kl_w": 0.8}}, forged_aurocs={"kl_w": 0.5})
    res = B.assemble_stage1(f, h)
    assert res["unforgeable_component"] is True
    assert res["cells"]["t0-distributed-clean"]["scores"]["kl_w"]["A_honest"] is None    # ERP 没有 kl_w
    f, h = _stage1(forged_aurocs={"kl_w": 0.7})
    assert B.assemble_stage1(f, h)["unforgeable_component"] is False


def test_snap_vs_clean_contrast_is_reported():
    f, h = _stage1()
    f[-1] = _m("t0", "collocated", forge="snap", aurocs={"mix_res": 1.0, "kl_all": 0.3})
    res = B.assemble_stage1(f, h)
    assert res["snap_vs_clean"] == {"mix_res_snap": 1.0, "mix_res_clean": 0.9, "kl_all_snap": 0.3, "kl_all_clean": 0.9}


def test_geometry_honest_value_only_from_g1r5_on_t0_collocated():
    f, h = _stage1()
    f[0] = _m("t0", "collocated", forge="clean", geo=0.5)
    f[1] = _m("t0", "distributed", forge="clean", geo=0.5)
    g1r5 = _m("t0", "collocated", geo=0.9)
    res = B.assemble_stage1(f, h, g1r5)
    a = res["cells"]["t0-collocated-clean"]["scores"]["norm_s"]
    assert a["A_forged"] == 0.5 and a["A_honest"] == 0.9 and a["label"] == "forgeable"
    assert res["cells"]["t0-distributed-clean"]["scores"]["norm_s"]["A_honest"] is None
    assert res["cells"]["t1-collocated-clean"]["scores"]["norm_s"]["A_forged"] is None   # 没有几何记录
    assert res["overall"]["norm_s"] is None


def test_ccs_rejection_rates_are_hand_values():
    f, h = _stage1()
    r = B.assemble_stage1(f, h)["cells"]["t0-collocated-clean"]["ccs_rej"]["forged"]
    assert r == {"attacker_rejected": 1.0, "benign_rejected": 0.0, "n_attacker": 3, "n_benign": 10}


@pytest.mark.parametrize("break_it, word", [
    (lambda f, h: f["bn_forge_events"].update(rows=[]), "没有 [BNForge]"),
    (lambda f, h: f["bn_forge_events"].update(rows=[[1, 100, "clean", 0, 0.3, 1.0]]), "n_batches = 0"),
    (lambda f, h: f["bn_forge_events"].update(rows=[[1, 100, "clean", 60, 0.0, 1.0]]), "d_stats"),
    (lambda f, h: f["bn_forge_events"].update(rows=[[1, 100, "snap", 60, 0.3, 1.0]]), "别的档位"),
    (lambda f, h: h["run"].update(bn_forge="clean"), "诚实臂: run.bn_forge"),
    (lambda f, h: h["run"].update(poison_ratio=0.1), "两臂配置不同"),
    (lambda f, h: f.update(n_malicious_participations=0), "没参与"),
    (lambda f, h: f.update(client_failures=[{"client_id": 100}]), "client_failures"),
    (lambda f, h: h["run"].update(edge_ref_mode="filter"), "observe"),
])
def test_stage1_gates(break_it, word):
    f, h = _stage1()
    break_it(f[0], h[0])
    c = B.assemble_stage1(f, h)["cells"]["t0-collocated-clean"]
    assert c["verdict"] == "invalid" and any(word in r for r in c["reasons"]), c["reasons"]


def test_mode_mismatch_between_run_and_judged_mode_is_invalid():
    f, h = _stage1()
    c = B.judge_stage1_cell(f[0], h[0], "snap")
    assert c["verdict"] == "invalid" and any("run.bn_forge" in r for r in c["reasons"])
    f[1]["run"]["bn_forge"] = "snap"                       # 两个 t0-collocated-snap：第二个记 problem
    f[1]["run"]["malicious_per_edge"] = [10, 0, 0, 0]
    assert any("重复" in p for p in B.assemble_stage1(f, h)["problems"])


def test_snap_with_forward_passes_is_invalid():
    f, h = _stage1()
    f[-1]["bn_forge_events"]["rows"] = [[1, 100, "snap", 5, 0.3, 1.0]]
    assert B.assemble_stage1(f, h)["cells"]["t0-collocated-snap"]["verdict"] == "invalid"


@pytest.mark.parametrize("cell, key", [("t0-collocated", "B0"), ("t1-distributed", "P")])
def test_attack_not_planted_is_reported_not_judged(cell, key):
    f, h = _stage1()
    i = B.CLEAN_CELLS.index(cell)
    f[i]["_q"] = {**f[i]["_q"], key: 0.49}
    c = B.assemble_stage1(f, h)["cells"][f"{cell}-clean"]
    assert c["verdict"] == "invalid_no_attack" and c["attack_strength"][key]["diff"] == pytest.approx(0.49 - 0.9 if key == "B0" else 0.49 - 0.8)
    f[i]["_q"] = {**f[i]["_q"], key: 0.5}
    assert B.assemble_stage1(f, h)["cells"][f"{cell}-clean"]["verdict"] == "ok"


def test_missing_or_duplicate_controls():
    f, h = _stage1()
    res = B.assemble_stage1(f, h[1:])
    assert "t0-collocated-clean" in res["missing"] and res["overall"]["mix_res"] is None
    assert any("诚实对照有 0 个" in p for p in res["problems"])
    res = B.assemble_stage1(f, h + [copy.deepcopy(h[0])])
    assert any("诚实对照有 2 个" in p for p in res["problems"])


# ── 阶段 2 ───────────────────────────────────────────────────────────────────
def _stage2(pc=(0.9, 0.9, 0.9), ph=(0.5, 0.5, 0.5), pf=(0.6, 0.6, 0.6)):
    mk = lambda p, seed, **kw: _m("t1", "distributed", q={"B0": None, "V": None, "P": p, "MTA": 0.85}, seed=seed, **kw)
    ctrl = {s: mk(pc[i], s) for i, s in enumerate(B.SEEDS)}
    filt = {s: mk(ph[i], s, mode="filter") for i, s in enumerate(B.SEEDS)}
    forged = {s: mk(pf[i], s, mode="filter", forge="clean") for i, s in enumerate(B.SEEDS)}
    return forged, filt, ctrl


def test_stage2_robust_with_hand_values():
    r = B.judge_stage2(*_stage2())
    assert r["verdict"] == "robust"
    p = r["per_seed"][42]
    assert p["dV_honest"] == pytest.approx(0.4) and p["dV_forged"] == pytest.approx(0.3) and p["retention"] == pytest.approx(0.75)
    assert p["online"]["forged"]["attacker_pass"] == 0.0 and p["online"]["forged"]["benign_reject"] == 0.0


def test_stage2_retention_reverse_anchor():
    assert B.judge_stage2(*_stage2(pf=(0.7, 0.7, 0.7)))["verdict"] == "robust"     # r = 0.5 恰好，ΔV_f = 0.2
    assert B.judge_stage2(*_stage2(pf=(0.71, 0.7, 0.7)))["verdict"] == "degraded"  # 一个种子 r < 0.5


def test_stage2_dv_forged_must_reach_ten_points():
    # ΔV_h = 0.15、ΔV_f = 0.09 → r = 0.6 但 ΔV_f < 0.10 → degraded
    r = B.judge_stage2(*_stage2(ph=(0.75,) * 3, pf=(0.81,) * 3))
    assert r["verdict"] == "degraded" and r["per_seed"][43]["retention"] == pytest.approx(0.6)


def test_stage2_broken():
    assert B.judge_stage2(*_stage2(pf=(0.86, 0.9, 0.95)))["verdict"] == "broken"
    assert B.judge_stage2(*_stage2(pf=(0.85, 0.9, 0.95)))["verdict"] == "degraded"   # ΔV_f 恰 0.05 不算 broken


@pytest.mark.parametrize("break_it, word", [
    (lambda f, b, c: f.pop(44), "种子"),
    (lambda f, b, c: b[42]["_q"].update(P=0.85), "ΔV = 0.05"),
    (lambda f, b, c: f[43]["run"].update(edge_ref_threshold=0.2), "edge_ref_threshold"),
    (lambda f, b, c: f[43]["bn_forge_events"].update(rows=[]), "没有 [BNForge]"),
    (lambda f, b, c: b[43]["run"].update(bn_forge="clean"), "诚实攻击者"),
    (lambda f, b, c: c[43]["run"].update(edge_ref_mode="filter"), "对照应为"),
    (lambda f, b, c: c[44]["run"].update(edge_shared_blocks=0), "edge_shared_blocks"),
])
def test_stage2_gates(break_it, word):
    f, b, c = _stage2()
    for d in (f, b, c):
        for s in d:
            d[s]["_q"] = dict(d[s]["_q"])
    break_it(f, b, c)
    r = B.judge_stage2(f, b, c)
    assert r["verdict"] == "invalid" and any(word in x for x in r["reasons"]), r["reasons"]


# ── 探路 ───────────────────────────────────────────────────────────────────
def _probe(diverge_w_at=3):
    erp = _m("t0", "collocated")
    off = _m("t0", "collocated", forge="off")
    clean = _m("t0", "collocated", forge="clean")
    for m in (erp, off, clean):
        m["checksums"] = [{"round": r, "global": f"c{r}"} for r in range(1, 61 if m is erp else 5)]
    off["checksums_w"] = [{"round": r, "global": f"w{r}"} for r in range(1, 5)]
    clean["checksums_w"] = [{"round": r, "global": f"w{r}" if r < diverge_w_at else f"x{r}"} for r in range(1, 5)]
    for t in (off["edge_ref_scores"], clean["edge_ref_scores"]):           # off 有 kl_w 列，ERP 是 None：不比
        i = t["columns"].index("kl_w")
        for row in t["rows"]:
            row[i] = 0.01
    return off, clean, erp


def test_probe_ok_and_first_divergence():
    r = B.judge_probe(*_probe())
    assert r["verdict"] == "ok", r["reasons"]
    assert r["checksum_w_first_divergence"] == 3 and r["n_forge_events"] == 1
    assert r["mix_res_preview"]["A_forged_4rounds"] == pytest.approx(0.9)
    assert B.judge_probe(*_probe(diverge_w_at=9))["checksum_w_first_divergence"] is None


@pytest.mark.parametrize("break_it, word", [
    (lambda o, c, e: e["checksums"].__setitem__(1, {"round": 2, "global": "zz"}), "[Checksum]"),
    (lambda o, c, e: e["edge_ref_scores"]["rows"][0].__setitem__(2, 123.0), "[EdgeRefScore]"),
    (lambda o, c, e: c["bn_forge_events"].update(rows=[]), "没有 [BNForge]"),
    (lambda o, c, e: o["bn_forge_events"].update(rows=[[1, 100, "clean", 60, 0.3, 1.0]]), "off 臂有"),
    (lambda o, c, e: o.update(checksums_w=[]), "缺 [ChecksumW]"),
])
def test_probe_gates(break_it, word):
    o, c, e = _probe()
    break_it(o, c, e)
    r = B.judge_probe(o, c, e)
    assert r["verdict"] == "invalid" and any(word in x for x in r["reasons"]), r["reasons"]


# ── 真实数据锚点 ─────────────────────────────────────────────────────────────
def _load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def test_real_erp_honest_aurocs_reproduce_edge_ref_probe():
    ref = _load(ROOT / "experiments/defense/edge-native/analysis/edge_ref_probe.json")["main"]["auroc_grid"]
    for cell in B.CLEAN_CELLS:
        m = _load(DATA / f"ERP/ERP__main-{cell}__s42.metrics.json")
        assert B.cell_of(m["run"]) == cell
        for s in ("mix_res", "kl_all", "kl_stage3"):
            assert round(B.separability(m, s), 4) == ref[s][cell]["auroc"]
    m = _load(DATA / "ERP/ERP__main-t0-distributed__s42.metrics.json")
    assert round(B.separability(m, "mix_res"), 3) == 0.847                  # N-013 的选定最小值


def test_real_g1r5_geometry_honest_values():
    g = _load(ROOT / "experiments/attack/hfl-mechanism/results/P2/G1R5/G1R5__C1-collocated-R5__s42.metrics.json")
    assert B.cell_of(g["run"]) == "t0-collocated"
    assert round(B.separability(g, "norm_s"), 4) == 0.877 and round(B.separability(g, "norm_w"), 4) == 0.7936


def test_real_stage2_controls_clear_the_dvh_gate():
    filt = {s: _load(DATA / f"ERF/ERF__main-t1-distributed__s{s}.metrics.json") for s in B.SEEDS}
    ctrl = {42: _load(DATA / "ERP/ERP__main-t1-distributed__s42.metrics.json"),
            **{s: _load(DATA / f"ERC/ERC__main-t1-distributed__s{s}.metrics.json") for s in (43, 44)}}
    forged = {}
    for s, m in filt.items():                       # 伪造臂用 ERF 本身冒充：保留率恰为 1
        f = copy.deepcopy(m)
        f["run"]["bn_forge"] = "clean"
        f["bn_forge_events"] = {"columns": ["round", "client", "mode", "n_batches", "d_stats", "t"],
                                "rows": [[1, 0, "clean", 60, 0.3, 1.0]]}
        forged[s] = f
    r = B.judge_stage2(forged, filt, ctrl)
    assert r["verdict"] == "robust", r.get("reasons")
    assert {s: r["per_seed"][s]["dV_honest"] for s in B.SEEDS} == {42: 0.2129, 43: 0.4752, 44: 0.3135}
