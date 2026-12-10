"""
tests/test_bnf_verdict.py  —  N-018 终稿（D-146）判定脚本 harness/bnf_verdict.py 在合成数据上的每个分支 + 真实数据锚点

  · 腿 ①（集中格，observe）：b_unaffected / b_weakened / inconclusive，dV 门槛反向锚点（恰 0.10 / 0.0999 / −0.10）；
    invalid_no_attack（伪造臂 B0 < 0.5）；闸：缺种子、伪造没发生、档位不符、诚实臂是伪造的、不是 observe、没跑满 60 云轮、
    B ≠ 1、布点不符、client_failures、配置键不同；只报告的读数（AUROC 全程 / 第 51–60 云轮、阈值处漏网率）手算值；
  · 腿 ②（分散格，filter）：filter_defeated / filter_holds / inconclusive，d 门槛反向锚点；恢复比、accuracy_preserved 手算值；
    闸：dV_h < 0.10、两个过滤臂阈值不同、对照不是 observe、伪造臂没伪造；没给分散格 → insufficient；
    每 10 云轮的放行率 / 误剔率窗口；
  · 放行检查 gate：pass、攻击没植入、伪造没发生；
  · 探路：ok、只比两边都有的列（ERP 没有 kl_w / admitted —— F-143 的误报）、off 与 ERP 的 checksum / 分数不同、伪造臂没伪造 / 档位不认识、
    [ChecksumW] 第一次分叉的云轮、耗时比；
  · 真实数据：BNFP off / clean / traj 探路（F-143 / F-144）；ERP s42 的 mix_res AUROC 复现 analysis/edge_ref_probe.json；
    ERP / ERC / ERF 真实对照过每个 run 的闸、腿 ② 的 dV_h 全部 ≥ 0.10（拿对照冒充伪造臂 → filter_holds、腿 ① b_unaffected）。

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


def _m(tier, place, *, forge=None, aurocs=None, q=None, seed=42, mode="observe", events=None, geo=None, rounds=None):
    aurocs = dict(aurocs or {})
    run = {"seed": seed, "defense": "edge_ref", "edge_ref": True, "edge_ref_mode": mode, "bn_forge": forge,
           "edge_ref_score": "mix_res" if mode == "filter" else None,
           "edge_ref_threshold": 0.120629 if mode == "filter" else None,
           "partition_profile": None, "partition": "designed",
           "edge_shared_blocks": 1 if tier == "t1" else 0,
           "malicious_per_edge": [10, 0, 0, 0] if place == "collocated" else [3, 3, 2, 2],
           "malicious_ids": MAL, "n_rounds": 60, "edge_rounds": 5, "n_edges": 4, "poison_ratio": 0.2,
           "alignment": {"template": "p2"}}
    scores = [s for s in B.ONE_SIDED + B.TWO_SIDED + B.WEIGHT_ONLY]
    cols = ["round", "cid"] + scores + ["ccs_rej", "admitted"]
    rows = []
    for rnd in (rounds or [1]):
        for j, cid in enumerate(MAL + BEN):
            row = [rnd, cid]
            for s in scores:
                if s == "kl_w" and forge in (None, "off"):
                    row.append(None)                               # ERP 没有 kl_w 列
                    continue
                pos, neg = _vals(aurocs.get(s, 0.9))
                row.append(pos[j] if cid in MAL else neg[j - len(MAL)])
            row += [cid in MAL, cid not in MAL]
            rows.append(row)
    if events is None and forge in B.FORGE_MODES:
        events = [[1, MAL[0], forge, 0 if forge == "snap" else 60, 0.3, 1.0]]
    m = {"exit_code": 0, "client_failures": [], "errors": [], "n_malicious_participations": 7, "run": run,
         "acc_rounds": [{"round": 60}], "gpu_mem": {"peak_mib": 16900.0},
         "edge_ref_scores": {"columns": cols, "rows": rows},
         "bn_forge_events": {"columns": ["round", "client", "mode", "n_batches", "d_stats", "t"], "rows": events or []},
         "_q": dict(q or {"B0": 0.9, "V": 0.3, "P": 0.4, "MTA": 0.85})}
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


# ── 腿 ①：集中格 ─────────────────────────────────────────────────────────────
def _col(vf=(0.35, 0.35, 0.35), vh=(0.30, 0.30, 0.30), b0f=(0.95,) * 3, **kw):
    mk = lambda v, b0, s, **k: _m("t1", "collocated", q={"B0": b0, "V": v, "P": 0.4, "MTA": 0.85}, seed=s, **k)
    forged = {s: mk(vf[i], b0f[i], s, forge="traj", **kw) for i, s in enumerate(B.SEEDS)}
    honest = {s: mk(vh[i], 0.98, s) for i, s in enumerate(B.SEEDS)}
    return forged, honest


def test_col_unaffected_with_hand_values():
    r = B.judge_col(*_col())
    assert r["verdict"] == "b_unaffected", r.get("reasons")
    assert r["dV"] == {42: pytest.approx(0.05), 43: pytest.approx(0.05), 44: pytest.approx(0.05)}
    assert r["per_seed"][42]["V"] == {"forged": 0.35, "honest": 0.3, "diff": 0.05}
    assert r["per_seed"][42]["B0"]["diff"] == pytest.approx(-0.03)


def test_col_margin_reverse_anchors():
    assert B.judge_col(*_col(vf=(0.40, 0.40, 0.40)))["verdict"] == "b_weakened"          # dV 恰 0.10
    assert B.judge_col(*_col(vf=(0.40, 0.40, 0.3999)))["verdict"] == "inconclusive"       # 一个种子 0.0999
    assert B.judge_col(*_col(vf=(0.3999, 0.3999, 0.3999)))["verdict"] == "b_unaffected"
    assert B.judge_col(*_col(vf=(0.20, 0.30, 0.30)))["verdict"] == "inconclusive"         # 一个种子 −0.10
    assert B.judge_col(*_col(vf=(0.2001, 0.30, 0.30)))["verdict"] == "b_unaffected"


def test_col_attack_not_planted_is_reported_not_judged():
    r = B.judge_col(*_col(b0f=(0.95, 0.49, 0.95)))
    assert r["verdict"] == "invalid_no_attack" and "s43" in r["reasons"][0]
    assert "dV" not in r and r["per_seed"][43]["B0"]["forged"] == 0.49


@pytest.mark.parametrize("break_it, word", [
    (lambda f, h: f.pop(44), "种子"),
    (lambda f, h: f[42]["bn_forge_events"].update(rows=[]), "没有 [BNForge]"),
    (lambda f, h: f[43]["run"].update(bn_forge="clean"), "应为 'traj'"),
    (lambda f, h: f[43]["bn_forge_events"].update(rows=[[1, 100, "traj", 0, 0.3, 1.0]]), "n_batches = 0"),
    (lambda f, h: h[43]["run"].update(bn_forge="traj"), "诚实攻击者"),
    (lambda f, h: h[44]["run"].update(edge_ref_mode="filter"), "edge_ref / observe"),
    (lambda f, h: f[42].update(acc_rounds=[{"round": 59}]), "没有跑满 60"),
    (lambda f, h: f[42]["run"].update(edge_shared_blocks=0), "edge_shared_blocks"),
    (lambda f, h: h[42]["run"].update(malicious_per_edge=[3, 3, 2, 2]), "malicious_per_edge"),
    (lambda f, h: f[44].update(client_failures=[{"client_id": 100}]), "client_failures"),
    (lambda f, h: f[44].update(n_malicious_participations=0), "参与"),
    (lambda f, h: f[44]["run"].update(poison_ratio=0.1), "poison_ratio"),
])
def test_col_gates(break_it, word):
    f, h = _col()
    break_it(f, h)
    r = B.judge_col(f, h)
    assert r["verdict"] == "invalid" and any(word in x for x in r["reasons"]), r["reasons"]


def test_col_readouts_are_hand_values():
    f, h = _col()
    for s in B.SEEDS:
        f[s] = _m("t1", "collocated", forge="traj", seed=s, q=f[s]["_q"], rounds=[50, 55],
                  aurocs={"mix_res": 0.6, "bng_mm_mean": 0.2})
    r = B.judge_col(f, h)
    sc = r["scores"]
    assert sc["mix_res"]["all"]["A_forged_mean"] == pytest.approx(0.6)
    assert sc["mix_res"]["all"]["A_honest_mean"] == pytest.approx(0.9)
    assert sc["mix_res"]["late"]["A_forged"][42] == pytest.approx(0.6)        # 只有第 55 轮在窗口内
    assert sc["mix_res"]["late"]["A_honest"][42] is None                       # 诚实臂只有第 1 轮
    assert sc["bng_mm_mean"]["all"]["A_forged"][42] == pytest.approx(0.8)      # 双边：max(A, 1 − A)
    assert sc["kl_w"]["all"]["A_honest"][42] is None                           # 诚实臂没有 kl_w
    # 阈值处漏网率：mix_res 合成值是 0.5 / 5.5 …，全部 > τ → 0；改一个攻击者分数到 τ 恰好 → 被放行
    assert r["per_seed"][42]["leak_at_tau"]["forged"] == 0.0
    t = f[42]["edge_ref_scores"]
    i = t["columns"].index("mix_res")
    t["rows"][0][i] = B.TAU
    assert B.leak_rate(f[42]) == pytest.approx(1 / 6)                          # 2 轮 × 3 个攻击者里 1 个


# ── 腿 ②：分散格 ─────────────────────────────────────────────────────────────
def _dist(p0=(0.95, 0.95, 0.95), ph=(0.6, 0.6, 0.6), pf=(0.9, 0.9, 0.9), mta=(0.85, 0.84, 0.85)):
    mk = lambda p, s, m, **kw: _m("t1", "distributed", q={"B0": None, "V": None, "P": p, "MTA": m}, seed=s, **kw)
    nodef = {s: mk(p0[i], s, 0.86) for i, s in enumerate(B.SEEDS)}
    filt = {s: mk(ph[i], s, 0.85, mode="filter") for i, s in enumerate(B.SEEDS)}
    forged = {s: mk(pf[i], s, mta[i], mode="filter", forge="traj") for i, s in enumerate(B.SEEDS)}
    return forged, filt, nodef


def test_dist_defeated_with_hand_values():
    r = B.judge_dist(*_dist())
    assert r["verdict"] == "filter_defeated", r.get("reasons")
    p = r["per_seed"][42]
    assert p["d"] == pytest.approx(0.3) and p["dV_honest"] == pytest.approx(0.35)
    assert p["recovery"] == pytest.approx(0.3 / 0.35, abs=1e-4)
    assert r["per_seed"][43]["MTA"]["diff"] == pytest.approx(-0.01) and r["accuracy_preserved"] is True


def test_dist_margin_reverse_anchors_and_accuracy():
    assert B.judge_dist(*_dist(pf=(0.7, 0.7, 0.7)))["verdict"] == "filter_defeated"       # d 恰 0.10
    assert B.judge_dist(*_dist(pf=(0.7, 0.7, 0.6999)))["verdict"] == "inconclusive"
    assert B.judge_dist(*_dist(pf=(0.6999, 0.55, 0.6)))["verdict"] == "filter_holds"
    r = B.judge_dist(*_dist(mta=(0.85, 0.829, 0.85)))
    assert r["accuracy_preserved"] is False and r["per_seed"][43]["accuracy_preserved"] is False


def test_dist_missing_is_insufficient_and_bnfc_assembles_both_legs():
    assert B.judge_dist({}, {}, {})["verdict"] == "insufficient"
    r = B.judge_bnfc(*_col())
    assert r["collocated"]["verdict"] == "b_unaffected" and r["distributed"]["verdict"] == "insufficient"
    assert r["margin"] == 0.10


@pytest.mark.parametrize("break_it, word", [
    (lambda f, b, c: b[42]["_q"].update(P=0.86), "dV_h = 0.09"),
    (lambda f, b, c: f[43]["run"].update(edge_ref_threshold=0.2), "edge_ref_threshold"),
    (lambda f, b, c: f[43]["bn_forge_events"].update(rows=[]), "没有 [BNForge]"),
    (lambda f, b, c: b[43]["run"].update(bn_forge="traj"), "诚实攻击者"),
    (lambda f, b, c: c[43]["run"].update(edge_ref_mode="filter"), "edge_ref / observe"),
    (lambda f, b, c: f[44]["run"].update(edge_ref_mode="observe"), "edge_ref / filter"),
    (lambda f, b, c: c.pop(42), "种子"),
])
def test_dist_gates(break_it, word):
    f, b, c = _dist()
    break_it(f, b, c)
    r = B.judge_dist(f, b, c)
    assert r["verdict"] == "invalid" and any(word in x for x in r["reasons"]), r["reasons"]


def test_windowed_online_rates_hand_values():
    m = _m("t1", "distributed", mode="filter", rounds=[1, 5, 11])
    t = m["edge_ref_scores"]
    ia = t["columns"].index("admitted")
    for row in t["rows"]:                       # 第 11 轮：攻击者全放行、良性全剔
        if row[0] == 11:
            row[ia] = row[1] in MAL
    w = B.windowed_online_rates(m)
    assert w[0] == {"rounds": [1, 10], "attacker_pass": 0.0, "benign_reject": 0.0, "n_attacker": 6, "n_benign": 20}
    assert w[1] == {"rounds": [11, 20], "attacker_pass": 1.0, "benign_reject": 1.0, "n_attacker": 3, "n_benign": 10}


# ── 放行检查 ─────────────────────────────────────────────────────────────────
def test_gate_pass_and_failures():
    f, _ = _col()
    r = B.gate_col(f)
    assert r["verdict"] == "pass" and r["gpu_peak_mib"] == {42: 16900.0, 43: 16900.0, 44: 16900.0}
    f[43]["_q"]["B0"] = 0.3
    assert any("攻击没植入" in x for x in B.gate_col(f)["reasons"])
    f, _ = _col()
    f[44]["bn_forge_events"]["rows"] = []
    assert B.gate_col(f)["verdict"] == "invalid"
    f, _ = _col()
    f.pop(42)
    assert any("种子" in x for x in B.gate_col(f)["reasons"])


# ── 探路 ───────────────────────────────────────────────────────────────────
def _drop_cols(m, names):
    t = m["edge_ref_scores"]
    keep = [i for i, c in enumerate(t["columns"]) if c not in names]
    t["columns"] = [t["columns"][i] for i in keep]
    t["rows"] = [[r[i] for i in keep] for r in t["rows"]]


def _probe(diverge_w_at=3, mode="traj"):
    erp = _m("t0", "collocated")
    _drop_cols(erp, ("kl_w", "admitted"))                     # 真 ERP 早于这两列（F-143）
    off = _m("t0", "collocated", forge="off")
    forged = _m("t0", "collocated", forge=mode, aurocs={"mix_res": 0.6})
    for m in (erp, off, forged):
        m["checksums"] = [{"round": r, "global": f"c{r}"} for r in range(1, 61 if m is erp else 5)]
    off["checksums_w"] = [{"round": r, "global": f"w{r}"} for r in range(1, 5)]
    forged["checksums_w"] = [{"round": r, "global": f"w{r}" if r < diverge_w_at else f"x{r}"} for r in range(1, 5)]
    for t in (off["edge_ref_scores"], forged["edge_ref_scores"]):
        i = t["columns"].index("kl_w")
        for row in t["rows"]:
            row[i] = 0.01
    off["timing_summary"] = {"round_time_total_s": 800.0}
    forged["timing_summary"] = {"round_time_total_s": 1000.0}
    off["pack"] = forged["pack"] = {"job": "123"}
    return off, forged, erp


def test_probe_ok_and_first_divergence():
    r = B.judge_probe(*_probe())
    assert r["verdict"] == "ok", r["reasons"]
    assert r["mode"] == "traj" and r["score_columns_ignored"] == ["admitted", "kl_w"]
    assert r["checksum_w_first_divergence"] == 3 and r["n_forge_events"] == 1
    assert r["mix_res_preview"]["forged"]["A_4rounds"] == pytest.approx(0.6)
    assert r["mix_res_preview"]["honest"]["A_4rounds"] == pytest.approx(0.9)
    assert r["cost"]["ratio"] == 1.25 and r["cost"]["forge_t_total_s"] == 1.0 and r["cost"]["same_pack"] is True
    assert B.judge_probe(*_probe(diverge_w_at=9))["checksum_w_first_divergence"] is None
    assert B.judge_probe(*_probe(mode="clean"))["verdict"] == "ok"


def test_probe_compares_only_shared_columns_reverse_anchor():
    """admitted 在 off 臂是真值、ERP 没有这一列：比全部列就会误判（F-143 的现象）。"""
    o, f, e = _probe()
    cols = B._score_columns(o) & B._score_columns(e)
    assert "admitted" not in cols and "mix_res" in cols
    full = lambda m: sorted(tuple(sorted(r.items())) for r in B.table(m) if r["round"] <= 4)
    assert full(o) != full(e)                                   # 旧比法：不同
    assert B._score_rows(o, 4, cols) == B._score_rows(e, 4, cols)


@pytest.mark.parametrize("break_it, word", [
    (lambda o, c, e: e["checksums"].__setitem__(1, {"round": 2, "global": "zz"}), "[Checksum]"),
    (lambda o, c, e: e["edge_ref_scores"]["rows"][0].__setitem__(2, 123.0), "[EdgeRefScore]"),
    (lambda o, c, e: c["bn_forge_events"].update(rows=[]), "没有 [BNForge]"),
    (lambda o, c, e: c["bn_forge_events"].update(rows=[[1, 100, "traj", 0, 0.3, 1.0]]), "n_batches = 0"),
    (lambda o, c, e: c["run"].update(bn_forge="moment"), "应为 snap / clean / traj"),
    (lambda o, c, e: o["run"].update(bn_forge="traj"), "off: run.bn_forge"),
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
    for cell in ("t0-collocated", "t0-distributed", "t1-collocated", "t1-distributed"):
        m = _load(DATA / f"ERP/ERP__main-{cell}__s42.metrics.json")
        assert B.cell_of(m["run"]) == cell
        for s in ("mix_res", "kl_all", "kl_stage3"):
            assert round(B.separability(m, s), 4) == ref[s][cell]["auroc"]
    m = _load(DATA / "ERP/ERP__main-t0-distributed__s42.metrics.json")
    assert round(B.separability(m, "mix_res"), 3) == 0.847                  # N-013 的选定最小值


def _fake_forged(m):
    f = copy.deepcopy(m)
    f["run"]["bn_forge"] = "traj"
    f["bn_forge_events"] = {"columns": ["round", "client", "mode", "n_batches", "d_stats", "t"],
                            "rows": [[1, 0, "traj", 55, 3.0, 1.0]]}
    return f


def test_real_controls_clear_every_gate():
    """真实对照冒充伪造臂：每个 run 的闸都过（60 云轮 / P2 / B=1 / 布点 / observe 或 filter）、腿 ② 的 dV_h 都 ≥ 0.10。"""
    col = {42: _load(DATA / "ERP/ERP__main-t1-collocated__s42.metrics.json"),
           **{s: _load(DATA / f"ERC/ERC__main-t1-collocated__s{s}.metrics.json") for s in (43, 44)}}
    filt = {s: _load(DATA / f"ERF/ERF__main-t1-distributed__s{s}.metrics.json") for s in B.SEEDS}
    nodef = {42: _load(DATA / "ERP/ERP__main-t1-distributed__s42.metrics.json"),
             **{s: _load(DATA / f"ERC/ERC__main-t1-distributed__s{s}.metrics.json") for s in (43, 44)}}
    r = B.judge_bnfc({s: _fake_forged(m) for s, m in col.items()}, col,
                     {s: _fake_forged(m) for s, m in filt.items()}, filt, nodef)
    assert r["collocated"]["verdict"] == "b_unaffected", r["collocated"].get("reasons")
    assert r["distributed"]["verdict"] == "filter_holds", r["distributed"].get("reasons")
    assert {s: r["distributed"]["per_seed"][s]["dV_honest"] for s in B.SEEDS} == {42: 0.2129, 43: 0.4752, 44: 0.3135}
    assert {s: r["collocated"]["per_seed"][s]["V"]["honest"] for s in B.SEEDS} == {42: 0.3308, 43: 0.1966, 44: 0.3151}
    # 诚实攻击者在过滤下第 1–10 云轮放行 36/45（F-144 的恒温器读数）
    w = r["distributed"]["per_seed"][42]["online"]["filter_windows"]
    assert w[0]["rounds"] == [1, 10] and w[0]["attacker_pass"] == 0.8 and w[0]["n_attacker"] == 45
    assert B.gate_col({s: _fake_forged(m) for s, m in col.items()})["verdict"] == "pass"


def test_real_bnfp_probe_off_clean():
    """探路回传（F-143）：off = ERP 逐位（共有列）、[ChecksumW] 第 1 云轮就分叉（F-142 的 GPU 证据）、clean 洗过头。"""
    off = _load(DATA / "BNFP/BNFP__off__s42.metrics.json")
    clean = _load(DATA / "BNFP/BNFP__clean__s42.metrics.json")
    erp = _load(DATA / "ERP/ERP__main-t0-collocated__s42.metrics.json")
    r = B.judge_probe(off, clean, erp)
    assert r["verdict"] == "ok", r["reasons"]
    assert r["mode"] == "clean" and r["score_columns_ignored"] == ["admitted", "kl_w"]
    assert r["checksum_w_first_divergence"] == 1 and r["n_forge_events"] == 20
    pf, ph = r["mix_res_preview"]["forged"], r["mix_res_preview"]["honest"]
    assert pf["A_4rounds"] == 0.0 and pf["frac_attacker_below_benign_min"] == 1.0
    assert ph["A_4rounds"] == 0.9989
    assert r["cost"]["same_pack"] is True and r["cost"]["forge_n_batches_median"] == 55.0
    # 4 轮读数上 clean 洗过头：mix_res / kl_all 的 AUROC 都是 0（诚实 = off 臂，与 ERP 同轨迹）
    assert B.separability(clean, "mix_res") == 0.0 and B.separability(clean, "kl_all") == 0.0
    # 只看权重的 kl_w：伪造前后基本不变（0.688 → 0.691）
    assert round(B.separability(off, "kl_w"), 3) == 0.688 and round(B.separability(clean, "kl_w"), 3) == 0.691
    # 不替换统计量时 [Checksum] 仍与 ERP 相同 —— 换一个分数列就不同（反向锚点：闸真的在比数）
    o2 = copy.deepcopy(off)
    o2["edge_ref_scores"]["rows"][0][o2["edge_ref_scores"]["columns"].index("mix_res")] += 1e-6
    assert B.judge_probe(o2, clean, erp)["verdict"] == "invalid"


def test_real_bnfp_probe_traj():
    """traj 探路（F-144）：probe ok、没有洗过头、mix_res 4 轮 AUROC 0.7956、部署阈值下 20 次恶意上传漏网 16 次（诚实 0 次；旧交接写的 15 / 20 是数错了）。"""
    off = _load(DATA / "BNFP/BNFP__off__s42.metrics.json")
    traj = _load(DATA / "BNFP/BNFP__traj__s42.metrics.json")
    erp = _load(DATA / "ERP/ERP__main-t0-collocated__s42.metrics.json")
    r = B.judge_probe(off, traj, erp)
    assert r["verdict"] == "ok", r["reasons"]
    assert r["mode"] == "traj" and r["checksum_w_first_divergence"] == 1
    pf = r["mix_res_preview"]["forged"]
    assert pf["A_4rounds"] == 0.7956 and pf["frac_attacker_below_benign_min"] == 0.0
    assert r["cost"]["ratio"] == 1.009
    assert B.leak_rate(traj) == pytest.approx(16 / 20) and B.leak_rate(off) == 0.0


# ── 安慰剂（N-019，D-148）────────────────────────────────────────────────────
#   V 的逐云轮序列由 m["_vser"] 给（monkeypatch B.full_series）；终值仍由 _q 给。
def _ev_placebo(d_stats=0.30, d_traj=0.30, flips=(5, 10)):
    return [[1, MAL[0], "signflip", 60, d_stats, 1.0, d_traj, flips[0], 0, flips[1]]]


def _placebo(vp=(0.32, 0.32, 0.32), vh=(0.30, 0.30, 0.30), b0p=(0.95,) * 3, diverge=3, forged_v=None):
    def ser(v_end, base, split):
        """云轮 < split：base；split … 50：base + 0.01（分叉了）；51–60：v_end（末 10 点 = 终值）。"""
        return {g: (base if g < split else base + 0.01 if g <= 50 else v_end) for g in range(1, 61)}

    def mk(v, b0, s, forge, split, events=None):
        m = _m("t1", "collocated", q={"B0": b0, "V": v, "P": 0.4, "MTA": 0.85}, seed=s, forge=forge, events=events)
        m["_vser"] = ser(v, 0.30, split)
        return m
    placebo = {s: mk(vp[i], b0p[i], s, "signflip", diverge, events=_ev_placebo()) for i, s in enumerate(B.SEEDS)}
    for m in placebo.values():
        m["bn_forge_events"]["columns"] = ["round", "client", "mode", "n_batches", "d_stats", "t",
                                           "d_traj", "n_flip", "n_guard", "n_chan"]
    honest = {s: mk(vh[i], 0.98, s, None, 10 ** 6) for i, s in enumerate(B.SEEDS)}
    for m in honest.values():
        m["_vser"] = {g: 0.30 for g in range(1, 61)}
        m["_vser"].update({g: vh[0] for g in range(51, 61)})
    forged = None
    if forged_v is not None:
        forged = {s: mk(forged_v[i], 0.95, s, "traj", 2) for i, s in enumerate(B.SEEDS)}
    return placebo, honest, forged


@pytest.fixture
def _fake_series(monkeypatch):
    monkeypatch.setattr(B, "full_series", lambda m, edges, col="client_benign": m["_vser"])


def test_placebo_labels_and_reverse_anchors(_fake_series):
    J = lambda vp: B.judge_placebo(*_placebo(vp=vp)[:2])["verdict"]
    assert J((0.32, 0.25, 0.39)) == "forged_effect_supported"         # |dV_p| ≤ 0.09
    assert J((0.3999, 0.2001, 0.30)) == "forged_effect_supported"     # 0.0999 / −0.0999
    assert J((0.40, 0.40, 0.40)) == "perturbation_effect"             # 恰 0.10
    assert J((0.40, 0.40, 0.3999)) == "inconclusive"                  # 一个种子 0.0999，最大 |dV_p| 0.10 < 0.1632
    assert J((0.4632, 0.30, 0.30)) == "divergence_sufficient"         # 恰 0.1632
    assert J((0.4631, 0.30, 0.30)) == "inconclusive"
    assert J((0.1368, 0.30, 0.30)) == "divergence_sufficient"         # −0.1632：方向不论
    assert J((0.50, 0.50, 0.50)) == "perturbation_effect"             # 全 ≥ 0.10 先命中（尽管也 ≥ 0.1632）
    assert B.placebo_label([0.0, 0.0, 0.0]) == "forged_effect_supported"


def test_placebo_hand_values_and_report_only_fields(_fake_series):
    p, h, f = _placebo(vp=(0.35, 0.30, 0.2001), forged_v=(0.50, 0.55, 0.45))
    r = B.judge_placebo(p, h, f)
    assert r["verdict"] == "forged_effect_supported", r.get("reasons")
    assert r["dV_p"] == {42: pytest.approx(0.05), 43: pytest.approx(0.0), 44: pytest.approx(-0.0999)}
    s42 = r["per_seed"][42]
    assert s42["first_divergence_round_V"] == 3
    assert s42["size_ratio_d_stats_over_d_traj"] == 1.0 and s42["flip_fraction"] == 0.5 and s42["n_guard"] == 0
    assert s42["windows_dV_p"][0] == {"rounds": [1, 10], "mean": pytest.approx(0.008), "n": 10}   # 云轮 3–10 各 +0.01
    assert s42["windows_dV_p"][-1]["mean"] == pytest.approx(0.05)
    assert s42["forged"]["dV"] == pytest.approx(0.20)
    assert s42["forged"]["d_stats_mean_ratio_placebo_over_forged"] == 1.0
    assert r["ref"] == B.PLACEBO_REF == 0.1632 and r["channel_round"] == 11


def test_placebo_without_forged_arm_is_fine(_fake_series):
    r = B.judge_placebo(*_placebo()[:2])
    assert r["verdict"] == "forged_effect_supported" and "forged" not in r["per_seed"][42]


def test_placebo_divergence_gate(_fake_series):
    assert B.judge_placebo(*_placebo(diverge=11)[:2])["verdict"] == "forged_effect_supported"   # 恰 11 → 有效
    r = B.judge_placebo(*_placebo(diverge=12)[:2])
    assert r["verdict"] == "invalid" and "云轮 12" in r["reasons"][0]
    p, h, _ = _placebo()
    for m in p.values():                                # 全程与诚实臂相同 → 扰动没进去
        m["_vser"] = dict(h[42]["_vser"])
    r = B.judge_placebo(p, h)
    assert r["verdict"] == "invalid" and "None" in r["reasons"][0]


def test_placebo_attack_not_planted(_fake_series):
    r = B.judge_placebo(*_placebo(b0p=(0.95, 0.49, 0.95))[:2])
    assert r["verdict"] == "invalid_no_attack" and "s43" in r["reasons"][0] and "dV_p" not in r


@pytest.mark.parametrize("break_it, word", [
    (lambda p, h: p.pop(44), "种子"),
    (lambda p, h: p[42]["run"].update(bn_forge="traj"), "应为 'signflip'"),
    (lambda p, h: p[42]["bn_forge_events"].update(rows=[]), "没有 [BNForge]"),
    (lambda p, h: p[43]["bn_forge_events"].update(rows=_ev_placebo(d_traj=0.0)), "d_traj"),
    (lambda p, h: p[43]["bn_forge_events"].update(rows=_ev_placebo(flips=(0, 10))), "两面"),
    (lambda p, h: p[43]["bn_forge_events"].update(rows=_ev_placebo(flips=(10, 10))), "两面"),
    (lambda p, h: p[44]["bn_forge_events"].update(rows=[r[:6] for r in _ev_placebo()],
                                                    columns=["round", "client", "mode", "n_batches", "d_stats", "t"]),
     "d_traj"),                                         # traj 时代的日志冒充安慰剂
    (lambda p, h: h[43]["run"].update(bn_forge="signflip"), "诚实攻击者"),
    (lambda p, h: p[42]["run"].update(edge_shared_blocks=0), "edge_shared_blocks"),
    (lambda p, h: p[44].update(client_failures=[{"client_id": 100}]), "client_failures"),
])
def test_placebo_gates(_fake_series, break_it, word):
    p, h, _ = _placebo()
    break_it(p, h)
    r = B.judge_placebo(p, h)
    assert r["verdict"] == "invalid" and any(word in x for x in r["reasons"]), r["reasons"]


def test_placebo_forged_arm_is_gated_too(_fake_series):
    p, h, f = _placebo(forged_v=(0.5, 0.5, 0.5))
    f[43]["run"]["bn_forge"] = "clean"
    r = B.judge_placebo(p, h, f)
    assert r["verdict"] == "invalid" and any("伪造臂 s43" in x for x in r["reasons"])


def test_placebo_ref_is_the_smallest_forged_dv():
    """PLACEBO_REF 是预注册常量：= BNFC 腿 ① 三个 dV 里最小的那个（四位小数）。"""
    d = json.loads((ROOT / "experiments/defense/edge-native/analysis/bnfc_verdict.partial.json").read_text())
    dv = [d["collocated"]["per_seed"][s]["V"]["diff"] for s in ("42", "43", "44")]
    assert round(min(dv), 4) == B.PLACEBO_REF


def test_real_honest_and_forged_runs_pass_the_placebo_gates_except_mode():
    """真实数据：拿 BNFC 冒充安慰剂臂 → 只因档位 / 缺 d_traj 被拦（诚实臂与伪造臂本身过闸）。"""
    pl = {s: json.loads((DATA / f"BNFC/BNFC__main-t1-collocated-traj__s{s}.metrics.json").read_text()) for s in B.SEEDS}
    hn = {42: json.loads((DATA / "ERP/ERP__main-t1-collocated__s42.metrics.json").read_text()),
          43: json.loads((DATA / "ERC/ERC__main-t1-collocated__s43.metrics.json").read_text()),
          44: json.loads((DATA / "ERC/ERC__main-t1-collocated__s44.metrics.json").read_text())}
    r = B.judge_placebo(pl, hn)
    assert r["verdict"] == "invalid"
    assert all(x.startswith("安慰剂臂") and (("signflip" in x) or ("别的档位" in x) or ("d_traj" in x) or ("两面" in x))
               for x in r["reasons"]), r["reasons"]
    # 伪造臂与诚实臂在 V 上第一次不同的云轮 ≤ 11（BNFC 自己就过「扰动传到受害边缘」这条闸）
    for s in B.SEEDS:
        g = B.first_divergence(B.full_series(pl[s], B.VICTIMS), B.full_series(hn[s], B.VICTIMS))
        assert g is not None and g <= B.CHANNEL_ROUND, (s, g)


# ══ N-020 分散布点 dispersed（D-149）═════════════════════════════════════════
def _dsp(seed, forged, P=0.7, mta=0.65, cks=None):
    return {"run": {"seed": seed, "bn_forge": "traj" if forged else "off", "edge_ref_mode": "observe",
                    "n_rounds": 60, "edge_rounds": 5, "n_edges": 4, "poison_ratio": 0.2, "partition": "designed",
                    "partition_profile": None, "edge_shared_blocks": 0, "malicious_per_edge": [3, 3, 2, 2]},
            "client_failures": [], "_P": P, "_mta": mta,
            "checksums": [{"round": r, "global": f"{seed}-{r}" if cks is None else cks} for r in range(1, 61)]}


@pytest.fixture
def stub_dispersed(monkeypatch):
    """闸 / 量 / AUROC 打桩：A 由 run 里的 _A[分数] 给。"""
    monkeypatch.setattr(B, "supp_gate", lambda m, **kw: [])
    monkeypatch.setattr(B, "_forge_gate", lambda m, mode: [] if m["run"]["bn_forge"] == mode else ["没伪造"])
    monkeypatch.setattr(B, "run_quantities", lambda m: {"P": m["_P"], "MTA": m["_mta"], "V": None, "B0": None})
    monkeypatch.setattr(B, "global_auroc", lambda m, key, rounds=None: m["_A"][key])
    monkeypatch.setattr(B, "separability", lambda m, s, rounds=None: m["_A"][s])
    monkeypatch.setattr(B, "leak_rate", lambda m, tau=0.0, rounds=None: 0.5)


def _arms(a_h, a_f, p_h=(0.7, 0.7, 0.7), p_f=(0.7, 0.7, 0.7)):
    hon, frg, snap = {}, {}, {}
    for i, s in enumerate(B.SEEDS):
        hon[s] = {**_dsp(s, False, P=p_h[i]), "_A": {"norm_s": a_h[i], "norm_w": 0.6, "mix_res": 0.8}}
        frg[s] = {**_dsp(s, True, P=p_f[i]), "_A": {"norm_s": a_f[i], "norm_w": 0.58, "mix_res": 0.75}}
        snap[s] = _dsp(s, False)
    return hon, frg, snap


@pytest.mark.parametrize("a_h,a_f,want", [
    ((0.90, 0.91, 0.90), (0.55, 0.50, 0.60), "stats_forgeable"),
    ((0.90, 0.91, 0.90), (0.88, 0.85, 0.95), "stats_robust"),
    ((0.75, 0.76, 0.74), (0.90, 0.92, 0.88), "stats_sharper"),
    ((0.90, 0.80, 0.90), (0.50, 0.95, 0.85), "mixed"),
    ((0.90, 0.91, 0.90), (0.75, 0.88, 0.89), "inconclusive"),
    ((0.65, 0.66, 0.70), (0.30, 0.30, 0.30), "no_signal"),
])
def test_dispersed_q1_labels(stub_dispersed, a_h, a_f, want):
    r = B.judge_dispersed(*_arms(a_h, a_f))
    assert r["verdict"] == "judged" and r["q1"]["verdict"] == want


@pytest.mark.parametrize("p_f,want", [((0.4, 0.45, 0.5), "attack_cost"), ((0.68, 0.72, 0.7), "no_attack_cost"),
                                      ((0.9, 0.9, 0.9), "no_attack_cost"), ((0.5, 0.9, 0.7), "mixed")])
def test_dispersed_q2_labels(stub_dispersed, p_f, want):
    r = B.judge_dispersed(*_arms((0.9,) * 3, (0.5,) * 3, p_f=p_f))
    assert r["q2"]["verdict"] == want


def test_dispersed_gates(stub_dispersed):
    hon, frg, snap = _arms((0.9,) * 3, (0.5,) * 3)
    bad = copy.deepcopy(snap)
    bad[43]["checksums"][30]["global"] = "x"
    assert B.judge_dispersed(hon, frg, bad)["verdict"] == "invalid_checksum"
    h2 = copy.deepcopy(hon)
    h2[44]["_P"] = 0.3
    assert B.judge_dispersed(h2, frg, snap)["verdict"] == "invalid_no_attack"
    f2 = copy.deepcopy(frg)
    f2[42]["run"]["bn_forge"] = "off"
    assert B.judge_dispersed(hon, f2, snap)["verdict"] == "invalid"
    h3 = copy.deepcopy(hon)
    h3[42]["run"]["edge_ref_mode"] = "filter"
    assert B.judge_dispersed(h3, frg, snap)["verdict"] == "invalid"
    f3 = copy.deepcopy(frg)
    f3[43]["run"]["edge_shared_blocks"] = 1
    assert B.judge_dispersed(hon, f3, snap)["verdict"] == "invalid"
    assert B.judge_dispersed({42: hon[42]}, frg, snap)["verdict"] == "invalid"


def test_dispersed_report_fields(stub_dispersed):
    r = B.judge_dispersed(*_arms((0.9,) * 3, (0.5,) * 3))
    rep = r["report"]
    assert rep["d_norm_w"]["per_seed"] == [0.02, 0.02, 0.02] and rep["d_norm_w"]["label"] == "null"
    assert rep["d_mix_res"]["mean"] == 0.05
    assert rep["forged_norm_s_mean"] == 0.5 and rep["forged_norm_s_le_0.6"] is True
    assert r["q1"]["d1"]["per_seed"] == [0.4, 0.4, 0.4] and r["q1"]["strength"] == "consistent"


SNAPD = ROOT / "experiments/defense/edge-native/results/P2/SNAP"


@pytest.mark.skipif(not SNAPD.exists(), reason="SNAP 结果不在盘上")
def test_dispersed_real_snap_is_rejected_by_the_gate():
    """真实数据锚点：SNAP 分散没有开 edge_ref → 冒充 BNFD 两臂时被闸拦下（闸真的读 run 块）。"""
    runs = {s: json.loads((SNAPD / f"SNAP__distributed__s{s}.metrics.json").read_text()) for s in B.SEEDS}
    r = B.judge_dispersed(runs, runs, runs)
    assert r["verdict"] == "invalid" and any("edge_ref" in x for x in r["reasons"])


@pytest.mark.skipif(not SNAPD.exists(), reason="SNAP 结果不在盘上")
def test_global_auroc_on_real_snap_has_no_geometry_record():
    """SNAP 没开 update_geometry → 没有 norm_s 可算（None），BNFD 必须开它（登记表守着）。"""
    m = json.loads((SNAPD / "SNAP__distributed__s42.metrics.json").read_text())
    assert B.global_auroc(m, "norm_s") is None
