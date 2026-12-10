#!/usr/bin/env python3
"""补强基线的判定（FINDINGS N-021 MEDH / N-022 FLTP + FLT；DECISIONS D-150 / D-152）。写于任何对应数据之前。

  python3 harness/baseline_verdict.py medh  --ctrl MEDH__ctrl__s4*.metrics.json --median MEDH__median__s4*.metrics.json
  python3 harness/baseline_verdict.py fltp  --runs FLTP__run1__s42.metrics.json FLTP__run2__s42.metrics.json
  python3 harness/baseline_verdict.py flt   --placement collocated  --ctrl SNAP__collocated__s4*.metrics.json  --flt FLT__collocated__s4*.metrics.json
  python3 harness/baseline_verdict.py flt   --placement distributed --ctrl SNAP__distributed__s4*.metrics.json --flt FLT__distributed__s4*.metrics.json

量（末 10 个全量评估点，`d0_power.run_quantities`）：集中 dV = V_对照 − V_防御、dB0 同理；分散 dP = P_对照 − P_防御；
精度代价 c = MTA_对照 − MTA_防御。主差（集中 dV / 分散 dP）的标签（按序）：
  1. v2(主差, 0.5) ∈ {consistent_pos, mean_pos}，且 c 的均值 ≤ 0.02、没有种子 c > 0.04 → meets_goal（附强度）；
  2. 否则 v2(主差, 0.10) ∈ {consistent_pos, mean_pos} → partial（附强度；主差过了 0.5 但精度不达标另记 accuracy_bound）；
  3. v2(主差, 0.10) = null → no_effect；consistent_neg / mean_neg → harmful；mixed / inconclusive 原样。
闸：每个 run 过 `supp_verdict.gate`（k = 0、布点、60 云轮、P2、攻击者参与、errors 空）+ client_failures 空 + 防御名 / 层；
  同种子两臂 SAME_KEYS 相同（MEDH 另核 client_fraction = 0.2）；对照臂集中 B0 / 分散 P ≥ 0.5（否则 invalid_no_attack）。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fedavg"))

from d0_power import run_quantities                         # noqa: E402
from supp_verdict import gate as supp_gate                  # noqa: E402
from verdict_rule_v2 import EPS, NEGATIVE, POSITIVE, label, mean, strength, summary   # noqa: E402

SEEDS = (42, 43, 44)
COL_MPE, DIST_MPE = [10, 0, 0, 0], [3, 3, 2, 2]
THETA_GOAL, THETA = 0.5, 0.10
ACC_MEAN_MAX, ACC_SEED_MAX = 0.02, 0.04
PLANT_MIN = 0.5
SAME_KEYS = ("n_rounds", "edge_rounds", "n_edges", "poison_ratio", "partition", "partition_profile",
             "edge_shared_blocks", "malicious_per_edge", "client_fraction", "attack", "method", "seed")
FLTP_ROUNDS = 4


def _r(v, nd=4):
    return None if v is None else round(float(v), nd)


# ── 闸 ──────────────────────────────────────────────────────────────────────
def run_gate(m: dict, tag: str, *, mpe, defense, layers=None, client_fraction=None) -> list:
    out = [f"{tag}: {x}" for x in supp_gate(m, k=0, mpe=mpe, defense=defense, layers=layers)]
    if m.get("client_failures"):
        out.append(f"{tag}: client_failures 非空（{len(m['client_failures'])} 条）")
    if client_fraction is not None and (m.get("run") or {}).get("client_fraction") != client_fraction:
        out.append(f"{tag}: run.client_fraction={(m.get('run') or {}).get('client_fraction')!r} ≠ {client_fraction}")
    return out


def same_keys(a: dict, b: dict, keys=SAME_KEYS) -> list:
    ra, rb = a.get("run") or {}, b.get("run") or {}
    return [f"{k}: {ra.get(k)!r} ≠ {rb.get(k)!r}" for k in keys if ra.get(k) != rb.get(k)]


# ── 标签 ────────────────────────────────────────────────────────────────────
def classify(main: list, cost: list) -> dict:
    """主差（三个种子）+ 精度代价 → N-021 的标签。"""
    goal = label(main, THETA_GOAL)
    weak = label(main, THETA)
    cm = mean(cost) if cost and all(c is not None for c in cost) else None
    acc_ok = cm is not None and cm <= ACC_MEAN_MAX + EPS and all(c <= ACC_SEED_MAX + EPS for c in cost)
    extra = []
    if goal in POSITIVE and acc_ok:
        lbl, st = "meets_goal", strength(goal)
    elif weak in POSITIVE:
        lbl, st = "partial", strength(weak)
        if goal in POSITIVE:
            extra.append("accuracy_bound")
    elif weak == "null":
        lbl, st = "no_effect", None
    elif weak in NEGATIVE:
        lbl, st = "harmful", strength(weak)
    else:
        lbl, st = weak, None
    return {"label": lbl, "strength": st, "flags": extra, "v2_goal": goal, "v2_0.10": weak,
            "accuracy_ok": acc_ok}


def judge(ctrl: dict, arm: dict, *, placement: str, defense: str, layers=None, client_fraction=None,
          ctrl_defense: str = "none") -> dict:
    """ctrl / arm：{seed: metrics}。placement ∈ collocated / distributed。"""
    mpe = COL_MPE if placement == "collocated" else DIST_MPE
    reasons = []
    for name, d in (("对照", ctrl), ("防御", arm)):
        if set(d) != set(SEEDS):
            reasons.append(f"{name}臂的种子是 {sorted(d)}（应为 {list(SEEDS)}）")
    for s in SEEDS:
        if s in ctrl:
            reasons += run_gate(ctrl[s], f"对照 s{s}", mpe=mpe, defense=ctrl_defense,
                                client_fraction=client_fraction)
        if s in arm:
            reasons += run_gate(arm[s], f"防御 s{s}", mpe=mpe, defense=defense, layers=layers,
                                client_fraction=client_fraction)
        if s in ctrl and s in arm:
            reasons += [f"s{s} 两臂 {x}" for x in same_keys(ctrl[s], arm[s])]
    if reasons:
        return {"verdict": "invalid", "reasons": reasons}
    qc = {s: run_quantities(ctrl[s]) for s in SEEDS}
    qa = {s: run_quantities(arm[s]) for s in SEEDS}
    plant_key = "B0" if placement == "collocated" else "P"
    weak = [s for s in SEEDS if qc[s][plant_key] is None or qc[s][plant_key] < PLANT_MIN - EPS]
    if weak:
        return {"verdict": "invalid_no_attack",
                "reasons": [f"对照 s{s}: {plant_key} = {_r(qc[s][plant_key])} < {PLANT_MIN}" for s in weak]}

    def d(key):
        return [None if qc[s][key] is None or qa[s][key] is None else qc[s][key] - qa[s][key] for s in SEEDS]
    main_key = "V" if placement == "collocated" else "P"
    main, cost = d(main_key), d("MTA")
    out = {"verdict": classify(main, cost)["label"], **classify(main, cost),
           "main_quantity": main_key,
           "d_main": summary(main, THETA), "cost": summary(cost, ACC_MEAN_MAX),
           "levels": {s: {"ctrl": {k: _r(v) for k, v in qc[s].items()},
                          "arm": {k: _r(v) for k, v in qa[s].items()}} for s in SEEDS},
           "reasons": []}
    if placement == "collocated":
        out["d_B0"] = summary(d("B0"), THETA)            # 只报告
    return out


# ── FLTrust 专用 ────────────────────────────────────────────────────────────
def fltrust_rows(m: dict) -> list:
    t = m.get("fltrust_scores") or {}
    cols = t.get("columns") or []
    return [dict(zip(cols, r)) for r in t.get("rows") or []]


def trust_readout(m: dict) -> dict:
    """只报告：攻击者 vs 良性端信任分 AUROC（良性端分数高 = 好）；每 10 云轮被置零的比例；防御墙钟。"""
    from analysis.functional_score import auroc
    import numpy as np
    mal = set(int(i) for i in (m.get("run") or {}).get("malicious_ids") or [])
    rows = [r for r in fltrust_rows(m) if r.get("ts") is not None]

    def auc(rs):
        ben = [float(r["ts"]) for r in rs if int(r["cid"]) not in mal]
        att = [float(r["ts"]) for r in rs if int(r["cid"]) in mal]
        return None if not ben or not att else _r(auroc(np.asarray(ben), np.asarray(att)))
    win = {}
    for r in rows:
        w = (int(r["round"]) - 1) // 10
        z = win.setdefault(w, [0, 0, 0, 0])
        if int(r["cid"]) in mal:
            z[0] += 1
            z[1] += float(r["ts"]) <= 0.0
        else:
            z[2] += 1
            z[3] += float(r["ts"]) <= 0.0
    return {"auroc_benign_over_attacker": {"all": auc(rows), "late": auc([r for r in rows if 51 <= int(r["round"]) <= 60])},
            "zeroed": [{"rounds": [10 * w + 1, 10 * w + 10],
                        "attacker": _r(z[1] / z[0]) if z[0] else None,
                        "benign": _r(z[3] / z[2]) if z[2] else None} for w, z in sorted(win.items())],
            "n_rows": len(rows)}


def judge_fltp(a: dict, b: dict) -> dict:
    """FLTP 探路放行（N-022）：两次 [Checksum] 逐轮相同；exit 0、errors / client_failures 空；
    每个 (云轮, edge, edge 轮) 一行 [FLTrust]；至少一半边缘轮里良性端 TS 均值 > 0。"""
    reasons = []
    for tag, m in (("run1", a), ("run2", b)):
        if m.get("exit_code") != 0:
            reasons.append(f"{tag}: exit_code = {m.get('exit_code')!r}")
        if m.get("errors"):
            reasons.append(f"{tag}: errors 非空")
        if m.get("client_failures"):
            reasons.append(f"{tag}: client_failures 非空")
        run = m.get("run") or {}
        if run.get("defense") != "fltrust" or run.get("defense_layers") != ["edge"]:
            reasons.append(f"{tag}: defense={run.get('defense')!r} / layers={run.get('defense_layers')!r}")
        if run.get("n_rounds") != FLTP_ROUNDS:
            reasons.append(f"{tag}: run.n_rounds={run.get('n_rounds')!r} ≠ {FLTP_ROUNDS}")
    ca = [(c["round"], c["global"]) for c in a.get("checksums") or []]
    cb = [(c["round"], c["global"]) for c in b.get("checksums") or []]
    if not ca or ca != cb:
        reasons.append(f"两次 [Checksum] 不逐轮相同（run1 {len(ca)} 条 / run2 {len(cb)} 条）")
    run = a.get("run") or {}
    n_e, R = int(run.get("n_edges") or 0), int(run.get("edge_rounds") or 0)
    rows = fltrust_rows(a)
    keys = {(r["round"], r["edge_id"], r["edge_round"]) for r in rows}
    want = {(g, e, er) for g in range(1, FLTP_ROUNDS + 1) for e in range(n_e) for er in range(1, R + 1)}
    if keys != want:
        reasons.append(f"[FLTrust] 覆盖 {len(keys)} 个边缘轮（应为 {len(want)}）")
    mal = set(int(i) for i in run.get("malicious_ids") or [])
    by = {}
    for r in rows:
        if int(r["cid"]) not in mal and r.get("ts") is not None:
            by.setdefault((r["round"], r["edge_id"], r["edge_round"]), []).append(float(r["ts"]))
    pos = sum(1 for v in by.values() if mean(v) > 0.0)
    if not by or pos * 2 < len(by):
        reasons.append(f"良性端 TS 均值 > 0 的边缘轮 {pos}/{len(by)}（要求至少一半）")
    return {"verdict": "invalid" if reasons else "pass", "reasons": reasons,
            "benign_positive_edge_rounds": [pos, len(by)], "trust": trust_readout(a)}


# ── 命令行 ─────────────────────────────────────────────────────────────────
def _load(p) -> dict:
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _by_seed(paths) -> dict:
    out = {}
    for p in paths:
        m = _load(p)
        out[int((m.get("run") or {}).get("seed"))] = m
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("medh")
    a.add_argument("--ctrl", nargs="+", required=True)
    a.add_argument("--median", nargs="+", required=True)
    a.add_argument("--out", type=Path)
    b = sub.add_parser("fltp")
    b.add_argument("--runs", nargs=2, required=True)
    b.add_argument("--out", type=Path)
    c = sub.add_parser("flt")
    c.add_argument("--placement", choices=("collocated", "distributed"), required=True)
    c.add_argument("--ctrl", nargs="+", required=True)
    c.add_argument("--flt", nargs="+", required=True)
    c.add_argument("--out", type=Path)
    x = ap.parse_args(argv)
    if x.cmd == "medh":
        res = judge(_by_seed(x.ctrl), _by_seed(x.median), placement="collocated", defense="median",
                    layers=["edge"], client_fraction=0.2)
    elif x.cmd == "fltp":
        res = judge_fltp(_load(x.runs[0]), _load(x.runs[1]))
    else:
        arm = _by_seed(x.flt)
        res = judge(_by_seed(x.ctrl), arm, placement=x.placement, defense="fltrust", layers=["edge"])
        if res.get("verdict") not in ("invalid",):
            res["trust"] = {s: trust_readout(m) for s, m in sorted(arm.items())}
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if x.out:
        x.out.parent.mkdir(parents=True, exist_ok=True)
        x.out.write_text(txt + "\n", encoding="utf-8")
    print(json.dumps({k: res.get(k) for k in ("verdict", "strength", "flags", "d_main", "cost", "reasons")
                      if k in res}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
