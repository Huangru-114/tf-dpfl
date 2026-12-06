#!/usr/bin/env python3
"""
harness/bnf_verdict.py  —  BNF（伪造上传的 BN 统计量）的判定：FINDINGS N-018，DECISIONS D-144 / D-145

写于任何阶段 1 / 2 数据之前（探路 BNFP 的 off / clean 已回传，F-143 —— 由它新增了 traj 档与 overshoot 标签）；
N-018 经用户确认后才交 BNFO（`bnf-prereg` 放行标记）。三个子命令：

    # 探路（BNFP，4 云轮）：off 臂与 ERP 同种子逐位相同、伪造臂（任一档，档位从 run 块读）真的伪造了
    python3 harness/bnf_verdict.py probe --off BNFP__off__s42 --forged BNFP__traj__s42 \\
        --erp ERP__main-t0-collocated__s42 [--out analysis/bnf_probe.json]

    # 阶段 1（BNFO）：伪造之后各检测分数还分不分得开攻击者（observe，诚实对照 = ERP 同格 s42）
    python3 harness/bnf_verdict.py stage1 --forged <BNFO 的 6 个> --honest <ERP main 的 4 个> \\
        [--g1r5 G1R5__C1-collocated-R5__s42] --out analysis/bnf_stage1.json

    # 阶段 2（BNFF）：在唯一判 protects 的过滤格子上，伪造后防御还剩多少
    python3 harness/bnf_verdict.py stage2 --forged <BNFF 的 3 个> --filter <ERF main-t1-distributed 的 3 个> \\
        --control <ERP main-t1-distributed s42 + ERC main-t1-distributed s43 / s44> --out analysis/bnf_stage2.json

（参数都是 metrics.json 的路径；上面写的是 run_id。）

══ 伪造档位 ══
  snap  = 上传私有快照（分类头段末尾的值，对应主干段之前的权重）；
  clean = 用最终上传的权重、在自己的干净图上重放一遍训练模式前向 —— 探路实测「洗过头」（F-143）：
          统计量与权重完全自洽，一致性分数（mix_res / kl_*）反而比每个良性端都小，单边过滤被骗、加一条下限就全抓；
  traj  = 主干段每一步、投毒之前，用当前权重对这一步的干净批做一次训练模式前向，只累计统计量（D-145）——
          与「同一条权重轨迹、每步喂干净批」的良性端上传的统计量逐步相同，带着与良性端同样的「权重在变」的不自洽。
  **主判定用 traj**；clean / snap 只在 main-t0-collocated 上作对比。

══ 阶段 1 规则（N-018 §2）══
格子 = 主划分 × 三层个性化 {t0, t1} × 布点 {collocated, distributed} × traj（4 个主格子）
  + main-t0-collocated × {clean, snap}（2 个对比格子）；每个伪造格子配 ERP 同布点同 t 的 s42。
  分数（全部上传池化，身份取自 run.malicious_ids，分数本身不知道身份）：
    · 单边（越大越可疑 = 防御实际用的方向）：kl_all、kl_stem、kl_stage1–4、mix_res、mix_res_base、ccs_cos_med —— AUROC；
    · 双边（BNGuard 的 K-means 不分方向）：bng_mm_mean、bng_mm_var、bng_mv_mean、bng_mv_var —— 先折成 max(A, 1 − A)；
    · 只看权重：kl_w（单边；ERP 没有这一列 → 只报伪造臂）；
    · 几何记录（update_geometry，单边）：norm_s、norm_w（诚实值只有 main-t0-collocated 有：G1R5 s42 同配置）；
    · ccs_rej（缓存池多数原则的剔除）：报攻击者被剔率 / 良性被剔率，不算 AUROC。
  每个 (分数, 格子)：A_f = 伪造臂的 AUROC（双边分数已折叠），D = max(A_f, 1 − A_f)（换个方向用这个分数能分多开）；
    按顺序：诚实臂本来就分不开（A_h ≤ 0.60）→ uninformative（没有信号可伪造；ERP s42 主划分四格上 BNGuard 四数 0.51–0.62，多数落在这里）；
    A_f ≥ 0.75 → resistant（沿用 N-013 的可行性线）；
    A_f ≤ 0.25 → overshoot（洗过头：部署中的单边过滤被骗，但攻击者整体落在另一端，加一条下限就能抓）；
    D ≤ 0.60 → forgeable（两个方向都骗过）；其余 degraded。
    （双边分数折叠后 A_f ≥ 0.5，overshoot 不会出现，规则与折叠前的三分法相同。
     A_h 取不到 —— kl_w、以及 G1R5 之外的 norm_s / norm_w —— 时只按 A_f 判。）
  每个分数的总标签（只看 4 个 traj 格子）：4 格同一标签 → 该标签；其余 mixed。
  **阶段 2 的放行**：mix_res 在 main-t1-distributed-traj 上 ∈ {forgeable, degraded, overshoot}
    （阶段 2 测的是部署中的单边过滤：overshoot 对它就是「骗过了」）。
  **追加实验的触发**：任一 traj 格子 kl_w 的 A_f ≥ 0.75 → unforgeable_component = true（权重本身就分得开，值得做矩匹配那一档）。
  另报（描述性，不进标签）：诚实臂的 A_h 与 A_h − A_f；main-t0-collocated 上 snap / clean / traj 的 mix_res、kl_all 对比；
    攻击强度（B0 / V / P / MTA，末 10 点）伪造臂 − 诚实臂 = 「伪造让攻击付出的代价」（单种子、轨迹不同，只作量级参考）。
  闸（任一不满足 → 该格 invalid）：两个 run 有效（exit 0、client_failures 空）；run.edge_ref 为真、edge_ref_mode = observe；
    伪造臂 run.bn_forge = 该档、bn_forge_events 非空且全是该档、d_stats 全 > 0（clean / traj 的 n_batches 全 > 0，snap 的全 = 0）；
    诚实臂 run.bn_forge ∈ {None, "off"}；两臂 SAME_KEYS 相同；攻击者至少上传过一次；
    攻击植入了：集中布点 B0 ≥ 0.5、分散布点 P ≥ 0.5（伪造臂；不满足 → invalid_no_attack —— 伪造本身让攻击失效，照实写）。

══ 阶段 2 规则（N-018 §3 = PLAN.md D6 的保留率）══
每个种子 s ∈ {42, 43, 44}：P = 良性端攻击成功率（末 10 点，`d0_power.run_quantities`）；
  ΔV_h = P(对照) − P(过滤，诚实攻击者)，ΔV_f = P(对照) − P(过滤，伪造攻击者)，保留率 r = ΔV_f / ΔV_h。
  robust：三个种子都 r ≥ 0.5 且 ΔV_f ≥ 0.10；broken：三个种子都 ΔV_f < 0.05（**之后不许调参救**）；其余 degraded。
  另报：攻击者漏网率 / 良性误剔率（admitted 列）诚实 vs 伪造；MTA 三臂。
  闸：三臂每个 run 有效、攻击者参与过；过滤两臂 edge_ref_mode = filter 且 score / threshold 相同；伪造臂 bn_forge = traj 且有 [BNForge]；
    诚实两臂 bn_forge ∈ {None, off}；三臂 SAME_KEYS 相同；种子集合 = {42, 43, 44}；每个种子 ΔV_h ≥ 0.10（否则保留率没有意义 → invalid）。

══ 探路规则 ══
  ok 当且仅当：两个 run 有效；off 臂第 1–4 云轮的 [Checksum] 与 ERP 同种子逐轮相同，
  且 [EdgeRefScore] 第 1–4 云轮在**两边都有的列**上逐行相同（ERP 早于 kl_w / admitted 两列，F-143）；
  伪造臂 bn_forge_events 非空、全是 run.bn_forge 那一档、d_stats 全 > 0、n_batches 合档（同阶段 1 的闸）；off 臂没有 [BNForge]。
  另报：off vs 伪造的 [ChecksumW] 第一次不同的云轮（None = 4 轮内都相同）；伪造臂攻击者 mix_res 的中位数 vs 良性的 10% / 90% 分位点
  与 4 轮 AUROC；云轮墙钟合计（timing_summary.round_time_total_s）伪造 / off 之比 与 [BNForge] 的 t 合计
  （⚠ 两臂不在同一个包里时，墙钟比混进了「一卡几跑」的差别，只作量级参考）。

纯标准库 + numpy（+ fedavg/analysis/functional_score），不 import TF。
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fedavg"))
from analysis.functional_score import auroc                # noqa: E402
from d0_power import run_quantities                         # noqa: E402
from edge_ref_filter_verdict import online_rates            # noqa: E402
from edge_ref_probe import split_scores, table              # noqa: E402
from g1_scores import collect_updates                       # noqa: E402
from pilot_a4 import invalid_reasons                        # noqa: E402

FORGEABLE_MAX, RESISTANT_MIN, PLANT_MIN = 0.60, 0.75, 0.5
OVERSHOOT_MAX = 0.25
R_MIN, DV_ROBUST, DV_BROKEN, DVH_MIN = 0.5, 0.10, 0.05, 0.10
EPS = 1e-9
SEEDS = (42, 43, 44)
ONE_SIDED = ("kl_all", "kl_stem", "kl_stage1", "kl_stage2", "kl_stage3", "kl_stage4",
             "mix_res", "mix_res_base", "ccs_cos_med")
TWO_SIDED = ("bng_mm_mean", "bng_mm_var", "bng_mv_mean", "bng_mv_var")
WEIGHT_ONLY = ("kl_w",)
GEOMETRY = ("norm_s", "norm_w")
ALL_SCORES = ONE_SIDED + TWO_SIDED + WEIGHT_ONLY + GEOMETRY
SAME_KEYS = ("n_rounds", "edge_rounds", "n_edges", "poison_ratio", "partition", "partition_profile",
             "edge_shared_blocks", "malicious_per_edge")
MAIN_MODE = "traj"
MAIN_CELLS = ("t0-collocated", "t0-distributed", "t1-collocated", "t1-distributed")
CONTRAST_CELL, CONTRAST_MODES = "t0-collocated", ("snap", "clean", "traj")
STAGE2_CELL = "t1-distributed"
STAGE2_RELEASE = ("forgeable", "degraded", "overshoot")
FORGE_MODES = ("snap", "clean", "traj")


def _r(v, nd=4):
    return None if v is None else round(float(v), nd)


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return math.fsum(xs) / len(xs) if xs else None


def cell_of(run: dict) -> str:
    tier = "t1" if int(run.get("edge_shared_blocks") or 0) > 0 else "t0"
    mpe = [x for x in (run.get("malicious_per_edge") or []) if x]
    return f"{tier}-{'collocated' if len(mpe) == 1 else 'distributed'}"


def _honest_mode(run: dict) -> bool:
    return run.get("bn_forge") in (None, "off")


# ── 分数 ────────────────────────────────────────────────────────────────────
def score_arrays(m: dict, s: str):
    """(攻击者分数, 良性分数)。几何分数取 update_geometry，其余取 edge_ref_scores。None 丢掉。"""
    if s in GEOMETRY:
        ups = collect_updates(m)
        pos = [u[s] for u in ups if u["mal"] and u.get(s) is not None]
        neg = [u[s] for u in ups if not u["mal"] and u.get(s) is not None]
        return pos, neg
    return split_scores(m, s)


def separability(m: dict, s: str):
    """单边 AUROC；双边分数取 max(A, 1 − A)。任一侧为空 → None。"""
    pos, neg = score_arrays(m, s)
    if not pos or not neg:
        return None
    a = float(auroc(np.asarray(pos, float), np.asarray(neg, float)))
    return max(a, 1.0 - a) if s in TWO_SIDED else a


def label(a, a_honest=None) -> str | None:
    """a = 伪造臂 AUROC（双边分数已折叠）。顺序：uninformative → resistant → overshoot → forgeable → degraded。
    诚实臂本来就分不开（A_h ≤ 0.60）→ uninformative：没有信号可伪造，不算「伪造成功」。"""
    if a is None:
        return None
    if a_honest is not None and a_honest <= FORGEABLE_MAX + EPS:
        return "uninformative"
    if a >= RESISTANT_MIN - EPS:
        return "resistant"
    if a <= OVERSHOOT_MAX + EPS:
        return "overshoot"
    if max(a, 1.0 - a) <= FORGEABLE_MAX + EPS:
        return "forgeable"
    return "degraded"


def ccs_rates(m: dict) -> dict:
    mal = set(int(i) for i in (m.get("run") or {}).get("malicious_ids") or [])
    rows = [r for r in table(m) if r.get("ccs_rej") is not None]
    a = [r["ccs_rej"] for r in rows if int(r["cid"]) in mal]
    b = [r["ccs_rej"] for r in rows if int(r["cid"]) not in mal]
    return {"attacker_rejected": _r(_mean(a)), "benign_rejected": _r(_mean(b)), "n_attacker": len(a), "n_benign": len(b)}


def forge_events(m: dict) -> list:
    t = m.get("bn_forge_events") or {}
    cols = t.get("columns") or []
    return [dict(zip(cols, r)) for r in t.get("rows") or []]


# ── 闸 ──────────────────────────────────────────────────────────────────────
def _forge_gate(m: dict, mode: str) -> list:
    run = m.get("run") or {}
    out = []
    if run.get("bn_forge") != mode:
        out.append(f"run.bn_forge = {run.get('bn_forge')!r}（应为 {mode!r}）")
    ev = forge_events(m)
    if not ev:
        out.append("没有 [BNForge] 行（伪造没发生）")
    else:
        if any(e.get("mode") != mode for e in ev):
            out.append("[BNForge] 里有别的档位")
        if any(not (e.get("d_stats") or 0) > 0 for e in ev):
            out.append("[BNForge] 有 d_stats ≤ 0 的行（统计量没被换）")
        if mode in ("clean", "traj") and any(not (e.get("n_batches") or 0) > 0 for e in ev):
            out.append(f"{mode} 档有 n_batches = 0 的行")
        if mode == "snap" and any((e.get("n_batches") or 0) != 0 for e in ev):
            out.append("snap 档有 n_batches ≠ 0 的行")
    return out


def _same_keys(a: dict, b: dict, keys=SAME_KEYS) -> list:
    ra, rb = a.get("run") or {}, b.get("run") or {}
    return [f"{k}: {ra.get(k)!r} ≠ {rb.get(k)!r}" for k in keys if ra.get(k) != rb.get(k)]


def _stage1_gate(forged: dict, honest: dict, mode: str) -> tuple[list, bool]:
    reasons = [f"伪造臂: {x}" for x in invalid_reasons(forged)] + [f"诚实臂: {x}" for x in invalid_reasons(honest)]
    for tag, m in (("伪造臂", forged), ("诚实臂", honest)):
        run = m.get("run") or {}
        if not run.get("edge_ref") or run.get("edge_ref_mode") != "observe":
            reasons.append(f"{tag}: 不是 edge_ref observe（edge_ref={run.get('edge_ref')!r}, mode={run.get('edge_ref_mode')!r}）")
        if not (m.get("n_malicious_participations") or 0) > 0:
            reasons.append(f"{tag}: 攻击者一次也没参与")
    reasons += [f"伪造臂: {x}" for x in _forge_gate(forged, mode)]
    if not _honest_mode(honest.get("run") or {}):
        reasons.append(f"诚实臂: run.bn_forge = {(honest.get('run') or {}).get('bn_forge')!r}")
    reasons += [f"两臂配置不同 {x}" for x in _same_keys(forged, honest)]
    q = run_quantities(forged)
    place = cell_of(forged.get("run") or {}).split("-")[1]
    implant = q["B0"] if place == "collocated" else q["P"]
    no_attack = implant is None or implant < PLANT_MIN
    return reasons, no_attack


# ── 阶段 1 ─────────────────────────────────────────────────────────────────
def judge_stage1_cell(forged: dict, honest: dict, mode: str, g1r5: dict | None = None) -> dict:
    cell = cell_of(forged.get("run") or {})
    out = {"cell": cell, "mode": mode}
    reasons, no_attack = _stage1_gate(forged, honest, mode)
    if reasons:
        return {**out, "verdict": "invalid", "reasons": reasons}
    qf, qh = run_quantities(forged), run_quantities(honest)
    strength = {k: {"forged": _r(qf[k]), "honest": _r(qh[k]),
                    "diff": _r(None if qf[k] is None or qh[k] is None else qf[k] - qh[k])}
                for k in ("B0", "V", "P", "MTA")}
    if no_attack:
        return {**out, "verdict": "invalid_no_attack", "attack_strength": strength,
                "reasons": [f"伪造臂的攻击没植入（{'B0' if cell.endswith('collocated') else 'P'} < {PLANT_MIN}）"]}
    scores = {}
    for s in ALL_SCORES:
        af = separability(forged, s)
        if s in GEOMETRY:
            ah = separability(g1r5, s) if (g1r5 is not None and cell == "t0-collocated") else None
        elif s in WEIGHT_ONLY:
            ah = separability(honest, s)            # ERP 没有 kl_w → None
        else:
            ah = separability(honest, s)
        scores[s] = {"A_forged": _r(af), "D_forged": _r(None if af is None else max(af, 1.0 - af)),
                     "A_honest": _r(ah), "drop": _r(None if af is None or ah is None else ah - af),
                     "label": label(af, ah)}
    return {**out, "verdict": "ok", "scores": scores,
            "ccs_rej": {"forged": ccs_rates(forged), "honest": ccs_rates(honest)},
            "attack_strength": strength}


def assemble_stage1(forged_runs: list, honest_runs: list, g1r5: dict | None = None) -> dict:
    honest = {}
    for m in honest_runs:
        r = m.get("run") or {}
        honest.setdefault((r.get("partition_profile"), cell_of(r)), []).append(m)
    cells, problems = {}, []
    for m in forged_runs:
        run = m.get("run") or {}
        mode = run.get("bn_forge")
        c = cell_of(run)
        key = f"{c}-{mode}"
        h = honest.get((run.get("partition_profile"), c)) or []
        if len(h) != 1:
            problems.append(f"{key}: 诚实对照有 {len(h)} 个（应恰好 1 个）")
            continue
        if key in cells:
            problems.append(f"{key}: 伪造臂重复")
            continue
        cells[key] = judge_stage1_cell(m, h[0], mode, g1r5)
    main = [f"{c}-{MAIN_MODE}" for c in MAIN_CELLS]
    missing = [k for k in main if k not in cells]
    ok_main = [k for k in main if cells.get(k, {}).get("verdict") == "ok"]
    overall = {}
    for s in ALL_SCORES:
        labs = [cells[k]["scores"][s]["label"] for k in ok_main]
        if missing or len(labs) != len(MAIN_CELLS) or any(x is None for x in labs):
            overall[s] = None
        elif len(set(labs)) == 1:
            overall[s] = labs[0]
        else:
            overall[s] = "mixed"
    gate_cell = cells.get(f"{STAGE2_CELL}-{MAIN_MODE}") or {}
    gate_label = (gate_cell.get("scores") or {}).get("mix_res", {}).get("label") if gate_cell.get("verdict") == "ok" else None
    kl_w = [cells[k]["scores"]["kl_w"]["A_forged"] for k in ok_main]
    kl_w = [a for a in kl_w if a is not None]
    contrast = {}
    for mode in CONTRAST_MODES:
        c = cells.get(f"{CONTRAST_CELL}-{mode}") or {}
        if c.get("verdict") == "ok":
            contrast[mode] = {k: {"A_forged": c["scores"][k]["A_forged"], "label": c["scores"][k]["label"]}
                              for k in ("mix_res", "kl_all", "kl_w", "norm_s")}
    return {"rule": "N-018 §2", "main_mode": MAIN_MODE, "cells": cells, "problems": problems, "missing": missing,
            "overall": overall,
            "release_stage2": gate_label in STAGE2_RELEASE,
            "stage2_gate_label": gate_label,
            "unforgeable_component": (any(a >= RESISTANT_MIN - EPS for a in kl_w) if kl_w else None),
            "mode_contrast": contrast or None}


# ── 阶段 2 ─────────────────────────────────────────────────────────────────
def _stage2_run_gate(m: dict, tag: str, *, filt: bool, forged: bool) -> list:
    run = m.get("run") or {}
    out = [f"{tag}: {x}" for x in invalid_reasons(m)]
    if not (m.get("n_malicious_participations") or 0) > 0:
        out.append(f"{tag}: 攻击者一次也没参与")
    mode = run.get("edge_ref_mode")
    if filt and mode != "filter":
        out.append(f"{tag}: edge_ref_mode = {mode!r}（应为 filter）")
    if not filt and mode not in (None, "observe"):
        out.append(f"{tag}: edge_ref_mode = {mode!r}（对照应为不设防或 observe）")
    if forged:
        out += [f"{tag}: {x}" for x in _forge_gate(m, MAIN_MODE)]
    elif not _honest_mode(run):
        out.append(f"{tag}: run.bn_forge = {run.get('bn_forge')!r}（应为诚实攻击者）")
    return out


def judge_stage2(forged: dict, filt: dict, ctrl: dict) -> dict:
    """三个 {seed: metrics}。"""
    reasons = []
    for name, d in (("伪造臂", forged), ("过滤臂", filt), ("对照", ctrl)):
        if set(d) != set(SEEDS):
            reasons.append(f"{name} 的种子是 {sorted(d)}（应为 {list(SEEDS)}）")
    if reasons:
        return {"verdict": "invalid", "reasons": reasons}
    per = {}
    for s in SEEDS:
        reasons += _stage2_run_gate(forged[s], f"伪造臂 s{s}", filt=True, forged=True)
        reasons += _stage2_run_gate(filt[s], f"过滤臂 s{s}", filt=True, forged=False)
        reasons += _stage2_run_gate(ctrl[s], f"对照 s{s}", filt=False, forged=False)
        for a, b, tag in ((forged[s], filt[s], "伪造臂 vs 过滤臂"), (forged[s], ctrl[s], "伪造臂 vs 对照")):
            reasons += [f"s{s} {tag}: {x}" for x in _same_keys(a, b)]
        rf, rb = forged[s].get("run") or {}, filt[s].get("run") or {}
        for k in ("edge_ref_score", "edge_ref_threshold"):
            if rf.get(k) != rb.get(k):
                reasons.append(f"s{s}: 两个过滤臂的 {k} 不同（{rf.get(k)!r} ≠ {rb.get(k)!r}）")
        pc, ph, pf = (run_quantities(m)["P"] for m in (ctrl[s], filt[s], forged[s]))
        dvh = None if pc is None or ph is None else pc - ph
        dvf = None if pc is None or pf is None else pc - pf
        per[s] = {"P_control": _r(pc), "P_filter": _r(ph), "P_forged": _r(pf),
                  "dV_honest": _r(dvh), "dV_forged": _r(dvf),
                  "retention": _r(None if dvh is None or dvf is None or abs(dvh) < EPS else dvf / dvh),
                  "MTA": {k: _r(run_quantities(m)["MTA"]) for k, m in
                          (("control", ctrl[s]), ("filter", filt[s]), ("forged", forged[s]))},
                  "online": {"filter": online_rates(filt[s]), "forged": online_rates(forged[s])}}
        if dvh is None or dvh < DVH_MIN - EPS:
            reasons.append(f"s{s}: 诚实攻击者下过滤的 ΔV = {_r(dvh)} < {DVH_MIN}（保留率没有意义）")
    if reasons:
        return {"verdict": "invalid", "reasons": reasons, "per_seed": per}
    dvf = [per[s]["dV_forged"] for s in SEEDS]
    ret = [per[s]["retention"] for s in SEEDS]
    if all(r is not None and r >= R_MIN - EPS for r in ret) and all(d >= DV_ROBUST - EPS for d in dvf):
        v = "robust"
    elif all(d < DV_BROKEN - EPS for d in dvf):
        v = "broken"
    else:
        v = "degraded"
    return {"rule": "N-018 §3", "verdict": v, "per_seed": per,
            "mean": {"dV_honest": _r(_mean([per[s]["dV_honest"] for s in SEEDS])),
                     "dV_forged": _r(_mean(dvf)), "retention": _r(_mean(ret))}}


# ── 探路 ───────────────────────────────────────────────────────────────────
def _checksums(m: dict, key: str, upto: int) -> dict:
    return {c["round"]: c["global"] for c in (m.get(key) or []) if c["round"] <= upto}


def _score_rows(m: dict, upto: int, cols) -> list:
    return sorted(tuple(sorted((k, r.get(k)) for k in cols))
                  for r in table(m) if r.get("round") is not None and r["round"] <= upto)


def _score_columns(m: dict) -> set:
    return set((m.get("edge_ref_scores") or {}).get("columns") or [])


def _sum(xs):
    xs = [float(x) for x in xs if x is not None]
    return math.fsum(xs) if xs else None


def _mix_res_preview(m: dict) -> dict | None:
    pos, neg = split_scores(m, "mix_res")
    if not pos or not neg:
        return None
    return {"attacker_median": _r(float(np.median(pos))), "attacker_min": _r(min(pos)), "attacker_max": _r(max(pos)),
            "benign_q10": _r(float(np.quantile(neg, 0.10))), "benign_q90": _r(float(np.quantile(neg, 0.90))),
            "benign_min": _r(min(neg)),
            "frac_attacker_below_benign_min": _r(sum(1 for x in pos if x < min(neg)) / len(pos)),
            "A_4rounds": _r(float(auroc(np.asarray(pos, float), np.asarray(neg, float))))}


def judge_probe(off: dict, forged: dict, erp: dict, upto: int = 4) -> dict:
    mode = (forged.get("run") or {}).get("bn_forge")
    reasons = [f"off: {x}" for x in invalid_reasons(off)] + [f"forged: {x}" for x in invalid_reasons(forged)]
    if mode not in FORGE_MODES:
        reasons.append(f"forged: run.bn_forge = {mode!r}（应为 {' / '.join(FORGE_MODES)} 之一）")
    if not _honest_mode(off.get("run") or {}):
        reasons.append(f"off: run.bn_forge = {(off.get('run') or {}).get('bn_forge')!r}")
    ck_off, ck_erp = _checksums(off, "checksums", upto), _checksums(erp, "checksums", upto)
    if len(ck_off) != upto or ck_off != ck_erp:
        reasons.append(f"off 与 ERP 的 [Checksum] 第 1–{upto} 云轮不同（或不全）")
    cols = _score_columns(off) & _score_columns(erp)
    ignored = sorted((_score_columns(off) | _score_columns(erp)) - cols)
    rows_off = _score_rows(off, upto, cols)
    if not cols or not rows_off or rows_off != _score_rows(erp, upto, cols):
        reasons.append(f"off 与 ERP 的 [EdgeRefScore] 第 1–{upto} 云轮在共有列上不同（只一边有的列：{ignored}）")
    if forge_events(off):
        reasons.append("off 臂有 [BNForge] 行")
    if mode in FORGE_MODES:
        reasons += [f"forged: {x}" for x in _forge_gate(forged, mode)]
    w_off, w_f = _checksums(off, "checksums_w", upto), _checksums(forged, "checksums_w", upto)
    first = next((r for r in sorted(w_off) if w_off.get(r) != w_f.get(r)), None)
    if len(w_off) != upto:
        reasons.append("off 臂缺 [ChecksumW]")
    t_off = (off.get("timing_summary") or {}).get("round_time_total_s")
    t_f = (forged.get("timing_summary") or {}).get("round_time_total_s")
    ev = forge_events(forged)
    return {"verdict": "invalid" if reasons else "ok", "reasons": reasons, "mode": mode,
            "score_columns_compared": len(cols), "score_columns_ignored": ignored,
            "checksum_w_first_divergence": first,
            "mix_res_preview": {"honest": _mix_res_preview(off), "forged": _mix_res_preview(forged)},
            "n_forge_events": len(ev),
            "cost": {"round_time_total_s": {"off": t_off, "forged": t_f},
                     "ratio": _r(None if not t_off or t_f is None else t_f / t_off, 3),
                     "forge_t_total_s": _r(_sum(e.get("t") for e in ev), 2),
                     "forge_n_batches_median": (None if not ev else float(np.median([e.get("n_batches") or 0 for e in ev]))),
                     "same_pack": ((off.get("pack") or {}).get("job") is not None
                                   and (off.get("pack") or {}).get("job") == (forged.get("pack") or {}).get("job"))}}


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
    p = sub.add_parser("probe")
    p.add_argument("--off", required=True)
    p.add_argument("--forged", required=True)
    p.add_argument("--erp", required=True)
    p.add_argument("--out", type=Path)
    s1 = sub.add_parser("stage1")
    s1.add_argument("--forged", nargs="+", required=True)
    s1.add_argument("--honest", nargs="+", required=True)
    s1.add_argument("--g1r5")
    s1.add_argument("--out", type=Path)
    s2 = sub.add_parser("stage2")
    s2.add_argument("--forged", nargs="+", required=True)
    s2.add_argument("--filter", nargs="+", required=True)
    s2.add_argument("--control", nargs="+", required=True)
    s2.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    if a.cmd == "probe":
        res = judge_probe(_load(a.off), _load(a.forged), _load(a.erp))
    elif a.cmd == "stage1":
        res = assemble_stage1([_load(x) for x in a.forged], [_load(x) for x in a.honest],
                              _load(a.g1r5) if a.g1r5 else None)
    else:
        res = judge_stage2(_by_seed(a.forged), _by_seed(a.filter), _by_seed(a.control))
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(txt + "\n", encoding="utf-8")
    brief = {k: res.get(k) for k in ("verdict", "overall", "release_stage2", "stage2_gate_label",
                                     "unforgeable_component", "mode_contrast", "mean", "mode",
                                     "checksum_w_first_divergence", "mix_res_preview", "cost", "reasons", "problems")
             if k in res}
    print(json.dumps(brief, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
