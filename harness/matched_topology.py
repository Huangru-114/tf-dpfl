#!/usr/bin/env python3
"""只改聚合拓扑的配对实验判定（FINDINGS N-023；DECISIONS D-153）。写于任何 MTF / MTH1 数据之前。

  python3 harness/matched_topology.py --placement collocated \\
      --h5 SNAP__collocated__s4*.metrics.json --h1 MTH1__collocated__s4*.metrics.json --f MTF__collocated__s4*.metrics.json

三臂（× 布点 × s42–44）：H5 = 4 边缘、R = 5（SNAP）；H1 = 4 边缘、R = 1（MTH1）；F = 1 边缘、virtual_groups = 4（MTF）。
闸（任一不过 → invalid）：exit 0、errors / client_failures 空、P2、跑满 300 有效轮；malicious_ids 与同种子 H5 相同；
  每个攻击者参与过的云轮（按有效轮 t 折成 H5 的云轮 ⌈t/5⌉）与 H5 相同；F 另要 run.virtual_groups = 4、
  run.data.index_sha 与同种子 H5 相同。（良性端的逐轮选人相同由代码守卫 tests/test_virtual_groups.py 保证；
  H5 的 metrics.json 只记了攻击者的参与轮。）
量（末 10 个全量评估点 = 有效轮 255, 260, …, 300，逐点显式读取；缺一个点 → invalid）：
  V = 原受害组（组 1–3）良性端 ASR，每组 = 该组良性端客户端 ASR 的不加权均值（= 逐边缘表的口径），再三组平均；
  B0 = 原组 0 良性端；P = 全体良性端（池化，rounds.local_benign_asr）；MTA = pm_acc。
  H5 / H1 从逐边缘表读（per_edge_rounds 的 client_benign）；F 从 client_rounds 按原组别（cid // 每组客户端数）算。
主问题（θ = 0.10，判定规则 v2，正号 = 分层更高）：集中 d_V = V(H5) − V(F)、d_B0；分散 d_P = P(H5) − P(F)。
  consistent_pos / mean_pos → hier_amplifies；consistent_neg / mean_neg → hier_contains；null → topology_neutral；其余原样。
拆分（同一规则）：聚合频率 = Q(H5) − Q(H1)；分组 / 两级平均 = Q(H1) − Q(F)。
只报告：MTA 差；T50（良性端 ASR 首次 ≥ 0.5 的有效轮）。
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from decay_verdict import edge_by_round                     # noqa: E402
from verdict_rule_v2 import NEGATIVE, POSITIVE, strength, summary   # noqa: E402

SEEDS = (42, 43, 44)
EFF_TOTAL = 300
H5_R = 5
LAST_EFF = tuple(range(255, 301, 5))
THETA = 0.10
GROUPS = 4
VICTIM_GROUPS = (1, 2, 3)
COL_MPE, DIST_MPE = [10, 0, 0, 0], [3, 3, 2, 2]


def _r(v, nd=4):
    return None if v is None else round(float(v), nd)


def _mean(xs):
    xs = list(xs)
    return None if not xs or any(x is None for x in xs) else math.fsum(xs) / len(xs)


def _R(m) -> int:
    return int((m.get("run") or {}).get("edge_rounds") or 1)


def _cloud(m, t: int):
    """有效轮 t 在这个 run 里是第几个云轮（t 必须落在云轮末）。"""
    R = _R(m)
    return t // R if t % R == 0 else None


# ── 读数 ────────────────────────────────────────────────────────────────────
def group_series_from_clients(m: dict, group: int) -> dict:
    """F 臂：{云轮: 原组 group 良性端客户端 ASR 的不加权均值}（client_rounds）。"""
    per = int(((m.get("run") or {}).get("data") or {}).get("clients_per_edge") or 25)
    out = {}
    for row in m.get("client_rounds") or []:
        vals = [a for cid, mal, a in zip(row["client_id"], row["malicious"], row["asr"])
                if int(cid) // per == group and not mal and a is not None]
        if vals:
            out[int(row["round"])] = math.fsum(vals) / len(vals)
    return out


def group_series(m: dict, group: int) -> dict:
    if (m.get("run") or {}).get("virtual_groups") not in (None, "none"):
        return group_series_from_clients(m, group)
    return edge_by_round(m, group)


def at_points(series: dict, m: dict) -> list:
    return [series.get(_cloud(m, t)) for t in LAST_EFF]


def quantities(m: dict) -> dict:
    """末 10 个全量评估点（有效轮 255–300）上的 V / B0 / P / MTA，及缺点清单。"""
    rounds = {int(r["round"]): r for r in m.get("rounds") or []}
    acc = {int(r["round"]): r for r in m.get("acc_rounds") or []}
    P = [(rounds.get(_cloud(m, t)) or {}).get("local_benign_asr") for t in LAST_EFF]
    MTA = [(acc.get(_cloud(m, t)) or {}).get("pm_acc") for t in LAST_EFF]
    g = {k: at_points(group_series(m, k), m) for k in range(GROUPS)}
    missing = [f"{name}@t{t}" for name, xs in (("P", P), ("MTA", MTA), *[(f"g{k}", g[k]) for k in range(GROUPS)])
               for t, x in zip(LAST_EFF, xs) if x is None]
    collocated = list((m.get("run") or {}).get("malicious_per_edge") or []) == COL_MPE
    vict = [_mean(g[k]) for k in VICTIM_GROUPS]
    return {"V": _mean(vict) if collocated else None, "B0": _mean(g[0]) if collocated else None,
            "P": _mean(P), "MTA": _mean(MTA), "missing": missing}


def t50(m: dict):
    """良性端 ASR（池化）首次 ≥ 0.5 的有效轮；从没到 → None。"""
    R = _R(m)
    for r in sorted(m.get("rounds") or [], key=lambda r: r["round"]):
        v = r.get("local_benign_asr")
        if v is not None and v >= 0.5:
            return int(r["round"]) * R
    return None


# ── 闸 ──────────────────────────────────────────────────────────────────────
def mal_cloud_rounds(m: dict) -> dict:
    """{攻击者: 参与过的 H5 云轮集合}（有效轮 t → ⌈t / 5⌉；本 run 的云轮 g 覆盖有效轮 (g−1)R+1 … gR）。"""
    R = _R(m)
    out = {}
    for cid, gs in (m.get("malicious_participation_by_client") or {}).items():
        s = set()
        for g in gs:
            for t in range((int(g) - 1) * R + 1, int(g) * R + 1):
                s.add(-(-t // H5_R))
        out[str(cid)] = s
    return out


def run_gate(m: dict, tag: str, ref: dict | None, *, mpe, flat: bool) -> list:
    run = m.get("run") or {}
    out = []
    if m.get("exit_code") != 0:
        out.append(f"exit_code = {m.get('exit_code')!r}")
    if m.get("errors"):
        out.append("errors 非空")
    if m.get("client_failures"):
        out.append("client_failures 非空")
    if (run.get("alignment") or {}).get("template") != "p2":
        out.append("不是 P2 模板")
    n, R = int(run.get("n_rounds") or 0), _R(m)
    last = max((int(r.get("round") or 0) for r in m.get("acc_rounds") or []), default=0)
    if n * R != EFF_TOTAL or last != n:
        out.append(f"没有跑满 {EFF_TOTAL} 有效轮（n_rounds={n}, R={R}, acc_rounds 最后 {last}）")
    if list(run.get("malicious_per_edge") or []) != list(mpe):
        out.append(f"malicious_per_edge = {run.get('malicious_per_edge')!r} ≠ {list(mpe)}")
    if flat:
        if run.get("virtual_groups") != GROUPS or run.get("n_edges") != 1:
            out.append(f"virtual_groups = {run.get('virtual_groups')!r} / n_edges = {run.get('n_edges')!r}（应为 4 / 1）")
    elif run.get("n_edges") != GROUPS:
        out.append(f"n_edges = {run.get('n_edges')!r} ≠ {GROUPS}")
    if ref is not None:
        rr = ref.get("run") or {}
        if sorted(run.get("malicious_ids") or []) != sorted(rr.get("malicious_ids") or []):
            out.append(f"malicious_ids {run.get('malicious_ids')} ≠ H5 {rr.get('malicious_ids')}")
        if (run.get("data") or {}).get("index_sha") != (rr.get("data") or {}).get("index_sha"):
            out.append("划分的 index_sha 与 H5 不同")
        if mal_cloud_rounds(m) != mal_cloud_rounds(ref):
            out.append("攻击者参与的有效轮（折成 H5 云轮）与 H5 不同")
    return [f"{tag}: {x}" for x in out]


# ── 判定 ───────────────────────────────────────────────────────────────────
def topo_label(v2: str) -> str:
    if v2 in POSITIVE:
        return "hier_amplifies"
    if v2 in NEGATIVE:
        return "hier_contains"
    if v2 == "null":
        return "topology_neutral"
    return v2


def compare(qa: dict, qb: dict, key: str) -> dict:
    d = [None if qa[s][key] is None or qb[s][key] is None else qa[s][key] - qb[s][key] for s in SEEDS]
    sm = summary(d, THETA)
    return {**sm, "v2": sm["label"], "label": topo_label(sm["label"]), "strength": strength(sm["label"])}


def judge(h5: dict, h1: dict, f: dict, placement: str) -> dict:
    mpe = COL_MPE if placement == "collocated" else DIST_MPE
    reasons = []
    for name, d in (("H5", h5), ("H1", h1), ("F", f)):
        if set(d) != set(SEEDS):
            reasons.append(f"{name} 的种子是 {sorted(d)}（应为 {list(SEEDS)}）")
    for s in SEEDS:
        ref = h5.get(s)
        if ref is not None:
            reasons += run_gate(ref, f"H5 s{s}", None, mpe=mpe, flat=False)
        if s in h1:
            reasons += run_gate(h1[s], f"H1 s{s}", ref, mpe=mpe, flat=False)
        if s in f:
            reasons += run_gate(f[s], f"F s{s}", ref, mpe=mpe, flat=True)
    if reasons:
        return {"verdict": "invalid", "reasons": reasons}
    q = {arm: {s: quantities(d[s]) for s in SEEDS} for arm, d in (("H5", h5), ("H1", h1), ("F", f))}
    miss = [f"{arm} s{s}: 缺 {', '.join(q[arm][s]['missing'][:6])}" for arm in q for s in SEEDS if q[arm][s]["missing"]]
    if miss:
        return {"verdict": "invalid", "reasons": miss}
    keys = ("V", "B0") if placement == "collocated" else ("P",)
    main = {k: compare(q["H5"], q["F"], k) for k in keys}
    split = {k: {"frequency": compare(q["H5"], q["H1"], k), "grouping": compare(q["H1"], q["F"], k)} for k in keys}
    head = main["V" if placement == "collocated" else "P"]
    return {"verdict": head["label"], "strength": head["strength"], "main": main, "decomposition": split,
            "report": {"d_MTA_H5_minus_F": compare(q["H5"], q["F"], "MTA"),
                       "d_P_H5_minus_F": compare(q["H5"], q["F"], "P"),
                       "T50": {arm: {s: t50(d[s]) for s in SEEDS}
                               for arm, d in (("H5", h5), ("H1", h1), ("F", f))},
                       "levels": {arm: {s: {k: _r(v) for k, v in q[arm][s].items() if k != "missing"}
                                        for s in SEEDS} for arm in q}},
            "reasons": []}


def _by_seed(paths) -> dict:
    out = {}
    for p in paths:
        m = json.loads(Path(p).read_text(encoding="utf-8"))
        out[int((m.get("run") or {}).get("seed"))] = m
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--placement", choices=("collocated", "distributed"), required=True)
    ap.add_argument("--h5", nargs="+", required=True)
    ap.add_argument("--h1", nargs="+", required=True)
    ap.add_argument("--f", nargs="+", required=True)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    res = judge(_by_seed(a.h5), _by_seed(a.h1), _by_seed(a.f), a.placement)
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(txt + "\n", encoding="utf-8")
    print(json.dumps({k: res.get(k) for k in ("verdict", "strength", "main", "reasons")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
