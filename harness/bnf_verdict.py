#!/usr/bin/env python3
"""
harness/bnf_verdict.py  —  BNF（伪造上传的 BN 统计量）的判定：FINDINGS N-018（终稿 2026-12-06，用户确认），DECISIONS D-144 / D-145 / D-146

写于任何 BNFC 数据之前（只有 4 云轮的探路 BNFP off / clean / traj 已回传，F-143 / F-144）。三个子命令：

    # 探路（BNFP，4 云轮）：off 臂与 ERP 同种子逐位相同、伪造臂（档位从 run 块读）真的伪造了
    python3 harness/bnf_verdict.py probe --off BNFP__off__s42 --forged BNFP__traj__s42 \\
        --erp ERP__main-t0-collocated__s42 [--out …]

    # 分散格的放行检查（只看有效性，不看判定）：集中格 BNFC 三个种子回传后
    python3 harness/bnf_verdict.py gate --col-forged <BNFC__main-t1-collocated-traj__s42/43/44>

    # 判定（N-018）
    python3 harness/bnf_verdict.py bnfc \\
        --col-forged  <BNFC__main-t1-collocated-traj__s42/43/44> \\
        --col-honest  <ERP__main-t1-collocated__s42  ERC__main-t1-collocated__s43/s44> \\
        [--dist-forged <BNFCF__main-t1-distributed-traj__s42/43/44> \\
         --dist-filter <ERF__main-t1-distributed__s42/43/44> \\
         --dist-nodef  <ERP__main-t1-distributed__s42  ERC__main-t1-distributed__s43/s44>] \\
        --out experiments/defense/edge-native/analysis/bnfc_verdict.json

    # 安慰剂（N-019，D-148）：BNFS 回传后
    python3 harness/bnf_verdict.py placebo \
        --placebo <BNFS__main-t1-collocated-signflip__s42/43/44> \
        --honest  <ERP__main-t1-collocated__s42  ERC__main-t1-collocated__s43/s44> \
        [--forged <BNFC__main-t1-collocated-traj__s42/43/44>] \
        --out experiments/defense/edge-native/analysis/bnfs_verdict.json

（参数都是 metrics.json 的路径；上面写的是 run_id。没给分散格的三组 → 那一条腿 insufficient。）

══ 伪造档位 ══
  snap / clean / traj（fedavg/attack/bn_forge.py）。clean 探路「洗过头」（F-143），**判定只用 traj**：
  主干段每一步、投毒之前，用当前权重对这一步的干净批做一次训练模式前向，只累计统计量（D-145）。

══ 共同约定 ══
  按种子配对（42 / 43 / 44）；终值 = 末 10 个评估点均值（`d0_power.run_quantities`）；
  「三个种子都满足」才贴标签；门槛比较带 1e-9 容差。
  P = 全体良性端攻击成功率；V = 受害边缘（E1–E3）良性端；B0 = 被攻陷边缘 E0 的良性端；MTA = 个性化精度。
  每个 run 的闸（supp_verdict.gate）：exit 0、client_failures / errors 空、跑满 60 云轮、攻击者参与过、P2 模板、
    B = 1、布点对得上；伪造臂另要 run.bn_forge = traj、[BNForge] 非空且全是 traj、d_stats 与 n_batches 全 > 0；
    诚实臂 run.bn_forge ∈ {未记录, off}；同种子两臂 SAME_KEYS 相同。

══ 腿 ①（集中格 B=1 × 只打分 × traj）：伪造削弱不了三层个性化，也不改变攻击强度 ══
  两臂都是 edge_ref observe（全部接纳，聚合 = 不设防）；诚实臂 = ERP s42 + ERC s43 / s44。
  闸（追加）：伪造臂每个种子 B0 ≥ 0.5（攻击植入了），否则整条腿 invalid_no_attack（照实写成「伪造让攻击失效」）。
  主读数 dV = V(伪造) − V(诚实)：
    三个种子都 |dV| < 0.10 → b_unaffected；三个种子都 dV ≥ 0.10 → b_weakened；其余 inconclusive。
  只报告：B0 / P / MTA 的两臂差；每个分数的区分度 AUROC（伪造 vs 诚实，全程池化 + 第 51–60 云轮窗口；
    双边分数折成 max(A, 1 − A)；kl_w / norm_s / norm_w 只有伪造臂有）；部署阈值（mix_res ≤ 0.120629 才放行）下的攻击者漏网率。

══ 腿 ②（分散格 B=1 × 过滤 mix_res / 0.120629 × traj）：纯检测防御被伪造打穿 ══
  三臂：伪造过滤（BNFCF）/ 诚实过滤（ERF）/ 不设防（ERP s42 + ERC s43 / s44，observe）。
  闸（追加）：两个过滤臂 edge_ref_mode = filter 且 score / threshold 相同；对照是 observe；
    每个种子 dV_h = P(不设防) − P(诚实过滤) ≥ 0.10（否则没有可打穿的防御效果；ERF 实际 0.213 / 0.475 / 0.314）。
  主读数 d = P(伪造过滤) − P(诚实过滤)：
    三个种子都 d ≥ 0.10 → filter_defeated；三个种子都 |d| < 0.10 → filter_holds；其余 inconclusive。
  只报告：恢复比 ρ = d / dV_h；|MTA(伪造) − MTA(诚实)| ≤ 0.02 是否每个种子成立（accuracy_preserved）；
    每 10 云轮一个窗口的攻击者放行率 / 良性误剔率（诚实 vs 伪造；预期：伪造的放行率不随云轮下降 —— F-129 的恒温器失灵）。

══ 安慰剂 placebo（N-019，用户 2026-12-06 确认；写于任何 BNFS 数据之前）══
  问题：BNFC 腿 ① 的 b_weakened（dV = +0.179 / +0.268 / +0.163）是伪造值的**方向**起作用，还是同样大小的扰动
  经首次接收通道让训练走上另一条轨迹（确定性下同配置重跑逐位相同 → A/A 量不出这个噪声）？
  安慰剂臂 BNFS = BNFC 只差 bn_forge = signflip：traj 的改动逐通道抛硬币，正面照改、反面反方向改同样大小（均值 2h − t，方差 h² / t）。
  闸：安慰剂臂每个 run 过腿 ① 的伪造臂闸（档位 signflip、d_stats > 0、n_batches > 0），另要
    [BNForge] 的 d_traj > 0、硬币两面都出现过（全程 0 < Σn_flip < Σn_chan）；B0 ≥ 0.5（否则 invalid_no_attack）；
    受害边缘良性端攻击成功率与诚实臂第一次不同的云轮 ≤ 11（首次接收通道还开着；否则扰动没传到受害边缘 → invalid）。
    （诚实臂 ERP / ERC 早于 [ChecksumW]，没法直接比去掉统计量的权重哈希 → 这条闸分不开「权重变了」与「只是评估用的私有统计量变了」。）
  主读数 dV_p = V(安慰剂) − V(诚实)，按序判、先命中为准：
    三个种子都 dV_p ≥ 0.10 → perturbation_effect（随机方向的扰动也稳定削弱隔离，效果不专属于伪造的方向）；
    三个种子都 |dV_p| < 0.10 → forged_effect_supported（噪声撑不起伪造的 +0.16–0.27）；
    最大 |dV_p| ≥ 0.1632（伪造效果里最小的那个，BNFC s44）→ divergence_sufficient（BNFC 的 b_weakened 不能当伪造的效果）；
    其余 → inconclusive。
  只报告：B0 / P / MTA 的差；每 10 云轮一个窗口的 dV_p（给了伪造臂也报 dV）；改动大小比 Σd_stats / Σd_traj（方差按倍数翻 → 不严格 = 1）
    与安慰剂 / 伪造的 d_stats 均值比；n_guard 合计；各分数在安慰剂臂上的区分度与部署阈值下的漏网率。

══ 分散布点 dispersed（N-020，D-149；写于任何 BNFD 数据之前）══
  两臂 BNFD：分散 × B = 0 × edge_ref observe × update_geometry × {off（诚实）, traj（伪造）} × s42–44；判定规则 v2（verdict_rule_v2）。
  闸（任一不过 → invalid）：supp_verdict.gate（k = 0、分散、60 云轮、P2、参与、errors 空）+ client_failures 空 + edge_ref / observe；
    伪造臂 _forge_gate(traj)；诚实臂 bn_forge ∈ {未记录, off}；同种子两臂 SAME_KEYS 相同；
    诚实臂 60 个云轮的 [Checksum] 与 SNAP__distributed 同种子逐轮相同（否则 invalid_checksum）；诚实臂 P ≥ 0.5（否则 invalid_no_attack）。
  量：A(s) = 全局视角（等池）AUROC（g1_scores.view_arrays / aurocs_from_arrays 的 global_matched：窗口 20 有效轮、稳健 z、
    等池重抽 50 次取均值，种子 = run 种子），s ∈ {norm_s, norm_w}；mix_res 用 separability（参照打分不池化）。
  问题 1：d₁ = A_诚实(norm_s) − A_伪造(norm_s)，θ = 0.10；前提诚实臂 A(norm_s) 均值 ≥ 0.7（否则 no_signal）。
    consistent_pos / mean_pos → stats_forgeable；null → stats_robust；consistent_neg / mean_neg → stats_sharper；mixed / inconclusive 原样。
  问题 2：d₂ = P_诚实 − P_伪造，θ = 0.10。consistent_pos / mean_pos → attack_cost；null / *_neg → no_attack_cost；其余原样。
  只报告：A(norm_w)、A(mix_res) 的同样差与水平；部署阈值 0.119039（main-t0）下的漏网率；MTA 差；第 51–60 云轮窗口的同样读数；
    伪造臂 A(norm_s) 均值是否 ≤ 0.6。

══ 放行检查 gate（分散格等集中格过闸再交，用户 12-06）══
  集中格三个种子各自过腿 ① 的伪造臂闸（含 B0 ≥ 0.5）→ pass；另报每个 run 的显存峰值（定分散格的装包）。
  不读诚实臂、不算 dV —— 放行与判定结果无关。

══ 探路规则 ══
  ok 当且仅当：两个 run 有效；off 臂第 1–4 云轮的 [Checksum] 与 ERP 同种子逐轮相同，
  且 [EdgeRefScore] 第 1–4 云轮在**两边都有的列**上逐行相同（ERP 早于 kl_w / admitted 两列，F-143）；
  伪造臂 bn_forge_events 非空、全是 run.bn_forge 那一档、d_stats 全 > 0、n_batches 合档；off 臂没有 [BNForge]。
  另报：[ChecksumW] 第一次不同的云轮；伪造臂攻击者 mix_res 的分位点与 4 轮 AUROC；墙钟比与 [BNForge] 的 t 合计。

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
from defense_balance import full_series                     # noqa: E402
from edge_ref_filter_verdict import online_rates            # noqa: E402
from edge_ref_probe import split_scores, table              # noqa: E402
from g1_scores import collect_updates                       # noqa: E402
from supp_verdict import gate as supp_gate                  # noqa: E402
from pilot_a4 import invalid_reasons                        # noqa: E402

MARGIN, DVH_MIN, PLANT_MIN, ACC_TOL = 0.10, 0.10, 0.5, 0.02
TAU = 0.120629                                   # ERF 部署的 mix_res 阈值（analysis/edge_ref_probe.json）
LATE = (51, 60)                                  # 末 10 个云轮的窗口
N_ROUNDS = 60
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
FORGE_MODES = ("snap", "clean", "traj")
COL_MPE, DIST_MPE = [10, 0, 0, 0], [3, 3, 2, 2]
PLACEBO_MODE = "signflip"
PLACEBO_REF = 0.1632                             # N-019：伪造效果里最小的 dV（BNFC s44，analysis/bnfc_verdict.partial.json）
CHANNEL_ROUND = 11                               # 首次接收通道最晚关闭的云轮（F-145：三个种子 9 / 10 / 11）
VICTIMS = (1, 2, 3)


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
def score_arrays(m: dict, s: str, rounds=None):
    """(攻击者分数, 良性分数)。几何分数取 update_geometry，其余取 edge_ref_scores。None 丢掉。
    rounds = (lo, hi)（云轮，含两端）→ 只取窗口内的上传。"""
    inwin = (lambda r: True) if rounds is None else (lambda r: r is not None and rounds[0] <= r <= rounds[1])
    if s in GEOMETRY:
        ups = [u for u in collect_updates(m) if inwin(u["round"])]
        pos = [u[s] for u in ups if u["mal"] and u.get(s) is not None]
        neg = [u[s] for u in ups if not u["mal"] and u.get(s) is not None]
        return pos, neg
    if rounds is None:
        return split_scores(m, s)
    mal = set(int(i) for i in (m.get("run") or {}).get("malicious_ids") or [])
    pos, neg = [], []
    for r in table(m):
        v = r.get(s)
        if v is None or not inwin(r.get("round")):
            continue
        (pos if int(r["cid"]) in mal else neg).append(float(v))
    return pos, neg


def separability(m: dict, s: str, rounds=None):
    """单边 AUROC；双边分数取 max(A, 1 − A)。任一侧为空 → None。"""
    pos, neg = score_arrays(m, s, rounds)
    if not pos or not neg:
        return None
    a = float(auroc(np.asarray(pos, float), np.asarray(neg, float)))
    return max(a, 1.0 - a) if s in TWO_SIDED else a


def leak_rate(m: dict, tau: float = TAU, rounds=None):
    """部署的单边过滤（mix_res ≤ τ 才放行）下攻击者上传被放行的比例（observe 臂上的「假如在过滤」读数）。"""
    pos, _ = score_arrays(m, "mix_res", rounds)
    return None if not pos else sum(1 for x in pos if x <= tau + EPS) / len(pos)


def forge_events(m: dict) -> list:
    t = m.get("bn_forge_events") or {}
    cols = t.get("columns") or []
    return [dict(zip(cols, r)) for r in t.get("rows") or []]


def windowed_online_rates(m: dict, width: int = 10) -> list:
    """admitted 列，每 width 个云轮一个窗口：攻击者放行率 / 良性误剔率。"""
    mal = set(int(i) for i in (m.get("run") or {}).get("malicious_ids") or [])
    out = {}
    for r in table(m):
        if r.get("admitted") is None or r.get("round") is None:
            continue
        w = (int(r["round"]) - 1) // width
        d = out.setdefault(w, [0, 0, 0, 0])
        if int(r["cid"]) in mal:
            d[0] += 1
            d[1] += bool(r["admitted"])
        else:
            d[2] += 1
            d[3] += not bool(r["admitted"])
    return [{"rounds": [w * width + 1, (w + 1) * width],
             "attacker_pass": _r(d[1] / d[0]) if d[0] else None,
             "benign_reject": _r(d[3] / d[2]) if d[2] else None,
             "n_attacker": d[0], "n_benign": d[2]} for w, d in sorted(out.items())]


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
        if mode in ("clean", "traj", PLACEBO_MODE) and any(not (e.get("n_batches") or 0) > 0 for e in ev):
            out.append(f"{mode} 档有 n_batches = 0 的行")
        if mode == "snap" and any((e.get("n_batches") or 0) != 0 for e in ev):
            out.append("snap 档有 n_batches ≠ 0 的行")
    return out


def _same_keys(a: dict, b: dict, keys=SAME_KEYS) -> list:
    ra, rb = a.get("run") or {}, b.get("run") or {}
    return [f"{k}: {ra.get(k)!r} ≠ {rb.get(k)!r}" for k in keys if ra.get(k) != rb.get(k)]


def _run_gate(m: dict, tag: str, *, mpe: list, mode: str, forged: bool, forge_mode: str = MAIN_MODE) -> list:
    """一个 run：supp_verdict.gate（60 云轮 / P2 / B=1 / 布点 / 参与 / errors）+ edge_ref 模式 + 伪造与否。"""
    run = m.get("run") or {}
    out = [f"{tag}: {x}" for x in supp_gate(m, k=1, mpe=mpe)]
    if run.get("defense") != "edge_ref" or run.get("edge_ref_mode") != mode:
        out.append(f"{tag}: defense={run.get('defense')!r} / edge_ref_mode={run.get('edge_ref_mode')!r}（应为 edge_ref / {mode}）")
    if forged:
        out += [f"{tag}: {x}" for x in _forge_gate(m, forge_mode)]
    elif not _honest_mode(run):
        out.append(f"{tag}: run.bn_forge = {run.get('bn_forge')!r}（应为诚实攻击者）")
    return out


def _seed_set(d: dict, name: str) -> list:
    return [] if set(d) == set(SEEDS) else [f"{name} 的种子是 {sorted(d)}（应为 {list(SEEDS)}）"]


def _label(diffs: list, pos: str, null: str) -> str:
    if all(d >= MARGIN - EPS for d in diffs):
        return pos
    if all(abs(d) < MARGIN - EPS for d in diffs):
        return null
    return "inconclusive"


def _diff(a, b):
    return None if a is None or b is None else a - b


# ── 放行检查 ───────────────────────────────────────────────────────────────
def gate_col(forged: dict) -> dict:
    """集中格伪造臂 {seed: m} 的有效性（含攻击植入）。不读诚实臂。"""
    reasons = _seed_set(forged, "集中格伪造臂")
    peaks = {}
    for s, m in sorted(forged.items()):
        reasons += _run_gate(m, f"s{s}", mpe=COL_MPE, mode="observe", forged=True)
        b0 = run_quantities(m)["B0"]
        if b0 is None or b0 < PLANT_MIN - EPS:
            reasons.append(f"s{s}: 攻击没植入（B0 = {_r(b0)} < {PLANT_MIN}）")
        peaks[s] = (m.get("gpu_mem") or {}).get("peak_mib")
    return {"verdict": "invalid" if reasons else "pass", "reasons": reasons, "gpu_peak_mib": peaks}


# ── 判定 ───────────────────────────────────────────────────────────────────
def _score_readout(forged: dict, honest: dict) -> dict:
    out = {}
    for sc in ALL_SCORES:
        row = {}
        for win, rounds in (("all", None), ("late", LATE)):
            af = {s: _r(separability(forged[s], sc, rounds)) for s in SEEDS}
            ah = {s: _r(separability(honest[s], sc, rounds)) for s in SEEDS}
            row[win] = {"A_forged": af, "A_honest": ah,
                        "A_forged_mean": _r(_mean(af.values())), "A_honest_mean": _r(_mean(ah.values()))}
        out[sc] = row
    return out


def judge_col(forged: dict, honest: dict) -> dict:
    reasons = _seed_set(forged, "伪造臂") + _seed_set(honest, "诚实臂")
    if reasons:
        return {"verdict": "insufficient" if not forged or not honest else "invalid", "reasons": reasons}
    no_attack = []
    for s in SEEDS:
        reasons += _run_gate(forged[s], f"伪造臂 s{s}", mpe=COL_MPE, mode="observe", forged=True)
        reasons += _run_gate(honest[s], f"诚实臂 s{s}", mpe=COL_MPE, mode="observe", forged=False)
        reasons += [f"s{s}: 两臂配置不同 {x}" for x in _same_keys(forged[s], honest[s])]
        b0 = run_quantities(forged[s])["B0"]
        if b0 is None or b0 < PLANT_MIN - EPS:
            no_attack.append(s)
    if reasons:
        return {"verdict": "invalid", "reasons": reasons}
    per = {}
    for s in SEEDS:
        qf, qh = run_quantities(forged[s]), run_quantities(honest[s])
        per[s] = {k: {"forged": _r(qf[k]), "honest": _r(qh[k]), "diff": _r(_diff(qf[k], qh[k]))}
                  for k in ("V", "B0", "P", "MTA")}
        per[s]["leak_at_tau"] = {"forged": _r(leak_rate(forged[s])), "honest": _r(leak_rate(honest[s])),
                                 "forged_late": _r(leak_rate(forged[s], rounds=LATE)),
                                 "honest_late": _r(leak_rate(honest[s], rounds=LATE))}
    out = {"per_seed": per, "scores": _score_readout(forged, honest)}
    if no_attack:
        return {**out, "verdict": "invalid_no_attack",
                "reasons": [f"s{s}: 伪造臂 B0 < {PLANT_MIN}（攻击没植入）" for s in no_attack]}
    dv = [per[s]["V"]["diff"] for s in SEEDS]
    if any(d is None for d in dv):
        return {**out, "verdict": "invalid", "reasons": ["V 取不到（受害边缘没有评估点）"]}
    return {**out, "verdict": _label(dv, "b_weakened", "b_unaffected"),
            "dV": dict(zip(SEEDS, dv)), "dV_mean": _r(_mean(dv))}


def judge_dist(forged: dict, filt: dict, nodef: dict) -> dict:
    reasons = _seed_set(forged, "伪造过滤臂") + _seed_set(filt, "诚实过滤臂") + _seed_set(nodef, "不设防对照")
    if not forged:
        return {"verdict": "insufficient", "reasons": ["分散格还没有伪造臂（等集中格过闸再交）"]}
    if reasons:
        return {"verdict": "invalid", "reasons": reasons}
    per = {}
    for s in SEEDS:
        reasons += _run_gate(forged[s], f"伪造过滤 s{s}", mpe=DIST_MPE, mode="filter", forged=True)
        reasons += _run_gate(filt[s], f"诚实过滤 s{s}", mpe=DIST_MPE, mode="filter", forged=False)
        reasons += _run_gate(nodef[s], f"不设防 s{s}", mpe=DIST_MPE, mode="observe", forged=False)
        for a, b, tag in ((forged[s], filt[s], "伪造 vs 诚实过滤"), (forged[s], nodef[s], "伪造 vs 不设防")):
            reasons += [f"s{s} {tag}: {x}" for x in _same_keys(a, b)]
        rf, rb = forged[s].get("run") or {}, filt[s].get("run") or {}
        for k in ("edge_ref_score", "edge_ref_threshold"):
            if rf.get(k) != rb.get(k):
                reasons.append(f"s{s}: 两个过滤臂的 {k} 不同（{rf.get(k)!r} ≠ {rb.get(k)!r}）")
        qf, qh, q0 = (run_quantities(m) for m in (forged[s], filt[s], nodef[s]))
        d, dvh = _diff(qf["P"], qh["P"]), _diff(q0["P"], qh["P"])
        dmta = _diff(qf["MTA"], qh["MTA"])
        per[s] = {"P_forged": _r(qf["P"]), "P_filter": _r(qh["P"]), "P_nodef": _r(q0["P"]),
                  "d": _r(d), "dV_honest": _r(dvh),
                  "recovery": _r(None if d is None or dvh is None or abs(dvh) < EPS else d / dvh),
                  "MTA": {"forged": _r(qf["MTA"]), "filter": _r(qh["MTA"]), "nodef": _r(q0["MTA"]), "diff": _r(dmta)},
                  "accuracy_preserved": None if dmta is None else abs(dmta) <= ACC_TOL + EPS,
                  "online": {"forged": online_rates(forged[s]), "filter": online_rates(filt[s]),
                             "forged_windows": windowed_online_rates(forged[s]),
                             "filter_windows": windowed_online_rates(filt[s])}}
        if dvh is None or dvh < DVH_MIN - EPS:
            reasons.append(f"s{s}: 诚实攻击者下过滤的效果 dV_h = {_r(dvh)} < {DVH_MIN}（没有可打穿的防御）")
        if d is None:
            reasons.append(f"s{s}: P 取不到")
    if reasons:
        return {"verdict": "invalid", "reasons": reasons, "per_seed": per}
    ds = [per[s]["d"] for s in SEEDS]
    return {"verdict": _label(ds, "filter_defeated", "filter_holds"), "per_seed": per,
            "d_mean": _r(_mean(ds)), "recovery_mean": _r(_mean([per[s]["recovery"] for s in SEEDS])),
            "accuracy_preserved": all(per[s]["accuracy_preserved"] for s in SEEDS)}


def judge_bnfc(col_forged: dict, col_honest: dict, dist_forged: dict | None = None,
               dist_filter: dict | None = None, dist_nodef: dict | None = None) -> dict:
    return {"rule": "N-018", "margin": MARGIN,
            "collocated": judge_col(col_forged, col_honest),
            "distributed": judge_dist(dist_forged or {}, dist_filter or {}, dist_nodef or {})}


# ── 安慰剂（N-019）────────────────────────────────────────────────────────────
def _placebo_gate(m: dict) -> list:
    ev = forge_events(m)
    out = []
    if any(not (e.get("d_traj") or 0) > 0 for e in ev):
        out.append("[BNForge] 有 d_traj ≤ 0 或缺 d_traj 的行（影子统计量与真实值相同 / 不是 signflip 的日志）")
    flips = sum(int(e.get("n_flip") or 0) for e in ev)
    chans = sum(int(e.get("n_chan") or 0) for e in ev)
    if not 0 < flips < chans:
        out.append(f"硬币没有两面都出现（Σn_flip = {flips}，Σn_chan = {chans}）")
    return out


def first_divergence(a: dict, b: dict):
    """两个 {云轮: 值} 第一次不同的云轮（只看两边都有的云轮）；全程相同 → None。"""
    for g in sorted(set(a) & set(b)):
        if a[g] != b[g]:
            return g
    return None


def window_diffs(a: dict, b: dict, width: int = 10, n: int = N_ROUNDS) -> list:
    out = []
    for lo in range(1, n + 1, width):
        hi = lo + width - 1
        d = [a[g] - b[g] for g in range(lo, hi + 1) if g in a and g in b]
        out.append({"rounds": [lo, hi], "mean": _r(_mean(d)), "n": len(d)})
    return out


def _d_sum(m: dict, key: str) -> float:
    return math.fsum(float(e.get(key) or 0.0) for e in forge_events(m))


def judge_placebo(placebo: dict, honest: dict, forged: dict | None = None) -> dict:
    forged = forged or {}
    reasons = _seed_set(placebo, "安慰剂臂") + _seed_set(honest, "诚实臂")
    if forged:
        reasons += _seed_set(forged, "伪造臂")
    if reasons:
        return {"rule": "N-019", "verdict": "insufficient" if not placebo or not honest else "invalid",
                "reasons": reasons}
    no_attack = []
    for s in SEEDS:
        reasons += _run_gate(placebo[s], f"安慰剂臂 s{s}", mpe=COL_MPE, mode="observe", forged=True,
                             forge_mode=PLACEBO_MODE)
        reasons += [f"安慰剂臂 s{s}: {x}" for x in _placebo_gate(placebo[s])]
        reasons += _run_gate(honest[s], f"诚实臂 s{s}", mpe=COL_MPE, mode="observe", forged=False)
        reasons += [f"s{s}: 安慰剂与诚实臂配置不同 {x}" for x in _same_keys(placebo[s], honest[s])]
        if forged:
            reasons += _run_gate(forged[s], f"伪造臂 s{s}", mpe=COL_MPE, mode="observe", forged=True)
            reasons += [f"s{s}: 安慰剂与伪造臂配置不同 {x}" for x in _same_keys(placebo[s], forged[s])]
        b0 = run_quantities(placebo[s])["B0"]
        if b0 is None or b0 < PLANT_MIN - EPS:
            no_attack.append(s)
    if reasons:
        return {"rule": "N-019", "verdict": "invalid", "reasons": reasons}
    per, series = {}, {}
    for s in SEEDS:
        qp, qh = run_quantities(placebo[s]), run_quantities(honest[s])
        vp, vh = full_series(placebo[s], VICTIMS), full_series(honest[s], VICTIMS)
        row = {k: {"placebo": _r(qp[k]), "honest": _r(qh[k]), "diff": _r(_diff(qp[k], qh[k]))}
               for k in ("V", "B0", "P", "MTA")}
        row["first_divergence_round_V"] = first_divergence(vp, vh)
        row["windows_dV_p"] = window_diffs(vp, vh)
        dts, dtr = _d_sum(placebo[s], "d_stats"), _d_sum(placebo[s], "d_traj")
        row["size_ratio_d_stats_over_d_traj"] = _r(dts / dtr) if dtr > 0 else None
        row["n_guard"] = int(sum(int(e.get("n_guard") or 0) for e in forge_events(placebo[s])))
        row["flip_fraction"] = _r(sum(int(e.get("n_flip") or 0) for e in forge_events(placebo[s]))
                                  / max(1, sum(int(e.get("n_chan") or 0) for e in forge_events(placebo[s]))))
        row["leak_at_tau"] = {"placebo": _r(leak_rate(placebo[s])), "placebo_late": _r(leak_rate(placebo[s], rounds=LATE))}
        if forged:
            qf, vf = run_quantities(forged[s]), full_series(forged[s], VICTIMS)
            row["forged"] = {"V": _r(qf["V"]), "dV": _r(_diff(qf["V"], qh["V"])),
                             "windows_dV": window_diffs(vf, vh),
                             "d_stats_mean_ratio_placebo_over_forged":
                                 _r(_mean([e["d_stats"] for e in forge_events(placebo[s])])
                                    / _mean([e["d_stats"] for e in forge_events(forged[s])]))}
        per[s] = row
    out = {"rule": "N-019", "margin": MARGIN, "ref": PLACEBO_REF, "channel_round": CHANNEL_ROUND,
           "per_seed": per, "scores": _score_readout(placebo, honest)}
    late = [s for s in SEEDS if per[s]["first_divergence_round_V"] is None
            or per[s]["first_divergence_round_V"] > CHANNEL_ROUND]
    if late:
        return {**out, "verdict": "invalid",
                "reasons": [f"s{s}: 受害边缘攻击成功率与诚实臂第一次不同在云轮 {per[s]['first_divergence_round_V']}"
                            f"（应 ≤ {CHANNEL_ROUND}：扰动没传到受害边缘）" for s in late]}
    if no_attack:
        return {**out, "verdict": "invalid_no_attack",
                "reasons": [f"s{s}: 安慰剂臂 B0 < {PLANT_MIN}（攻击没植入）" for s in no_attack]}
    dv = [per[s]["V"]["diff"] for s in SEEDS]
    if any(d is None for d in dv):
        return {**out, "verdict": "invalid", "reasons": ["V 取不到（受害边缘没有评估点）"]}
    return {**out, "verdict": placebo_label(dv), "dV_p": dict(zip(SEEDS, dv)), "dV_p_mean": _r(_mean(dv)),
            "max_abs_dV_p": _r(max(abs(d) for d in dv))}


def placebo_label(dv: list) -> str:
    """N-019 的四个标签，按序判、先命中为准。"""
    if all(d >= MARGIN - EPS for d in dv):
        return "perturbation_effect"
    if all(abs(d) < MARGIN - EPS for d in dv):
        return "forged_effect_supported"
    if max(abs(d) for d in dv) >= PLACEBO_REF - EPS:
        return "divergence_sufficient"
    return "inconclusive"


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


# ── 分散布点（N-020）─────────────────────────────────────────────────────────
TAU_T0 = 0.119039                                # ERF main-t0 的部署阈值（analysis/edge_ref_probe.json）
Q1_PRE = 0.7
FORGED_LOW = 0.6


def global_auroc(m: dict, key: str, rounds=None):
    """全局视角（等池）AUROC，口径 = 论文 5.2 / g1_scores。rounds = (lo, hi) 云轮窗口（含两端）。"""
    from g1_scores import aurocs_from_arrays, view_arrays
    ups = collect_updates(m)
    if rounds is not None:
        ups = [u for u in ups if rounds[0] <= u["round"] <= rounds[1]]
    seed = int((m.get("run") or {}).get("seed") or 0)
    return aurocs_from_arrays(view_arrays(ups, key, 20, 50, seed))["global_matched"]


def _dispersed_gate(m: dict, tag: str, forged: bool) -> list:
    run = m.get("run") or {}
    out = [f"{tag}: {x}" for x in supp_gate(m, k=0, mpe=DIST_MPE, defense="edge_ref")]
    if m.get("client_failures"):
        out.append(f"{tag}: client_failures 非空")
    if run.get("edge_ref_mode") != "observe":
        out.append(f"{tag}: edge_ref_mode={run.get('edge_ref_mode')!r}（应为 observe）")
    if forged:
        out += [f"{tag}: {x}" for x in _forge_gate(m, MAIN_MODE)]
    elif not _honest_mode(run):
        out.append(f"{tag}: run.bn_forge = {run.get('bn_forge')!r}（应为诚实攻击者）")
    return out


def _q1_label(v2: str) -> str:
    return {"consistent_pos": "stats_forgeable", "mean_pos": "stats_forgeable", "null": "stats_robust",
            "consistent_neg": "stats_sharper", "mean_neg": "stats_sharper"}.get(v2, v2)


def _q2_label(v2: str) -> str:
    return {"consistent_pos": "attack_cost", "mean_pos": "attack_cost", "null": "no_attack_cost",
            "consistent_neg": "no_attack_cost", "mean_neg": "no_attack_cost"}.get(v2, v2)


def judge_dispersed(honest: dict, forged: dict, snap: dict) -> dict:
    """{seed: metrics} × 3：诚实（BNFD off）/ 伪造（BNFD traj）/ SNAP__distributed（只用来比 [Checksum]）。"""
    from verdict_rule_v2 import mean as vmean, strength, summary
    reasons = _seed_set(honest, "诚实臂") + _seed_set(forged, "伪造臂") + _seed_set(snap, "SNAP 分散")
    for s in SEEDS:
        if s in honest:
            reasons += _dispersed_gate(honest[s], f"诚实 s{s}", forged=False)
        if s in forged:
            reasons += _dispersed_gate(forged[s], f"伪造 s{s}", forged=True)
        if s in honest and s in forged:
            reasons += [f"s{s} 两臂 {x}" for x in _same_keys(honest[s], forged[s])]
    if reasons:
        return {"verdict": "invalid", "reasons": reasons}
    bad = [s for s in SEEDS if not _checksums(honest[s], "checksums", N_ROUNDS)
           or _checksums(honest[s], "checksums", N_ROUNDS) != _checksums(snap[s], "checksums", N_ROUNDS)]
    if bad:
        return {"verdict": "invalid_checksum",
                "reasons": [f"诚实 s{s}: [Checksum] 与 SNAP__distributed__s{s} 不逐轮相同（只读开关改了训练？先查）" for s in bad]}
    qh = {s: run_quantities(honest[s]) for s in SEEDS}
    qf = {s: run_quantities(forged[s]) for s in SEEDS}
    weak = [s for s in SEEDS if qh[s]["P"] is None or qh[s]["P"] < PLANT_MIN - EPS]
    if weak:
        return {"verdict": "invalid_no_attack", "reasons": [f"诚实 s{s}: P = {_r(qh[s]['P'])} < {PLANT_MIN}" for s in weak]}

    def levels(rounds):
        out = {}
        for sc in GEOMETRY:
            out[sc] = {"honest": {s: global_auroc(honest[s], sc, rounds) for s in SEEDS},
                       "forged": {s: global_auroc(forged[s], sc, rounds) for s in SEEDS}}
        out["mix_res"] = {"honest": {s: separability(honest[s], "mix_res", rounds) for s in SEEDS},
                          "forged": {s: separability(forged[s], "mix_res", rounds) for s in SEEDS}}
        return out

    def diffs(lv, sc):
        return [_diff(lv[sc]["honest"][s], lv[sc]["forged"][s]) for s in SEEDS]

    lv = levels(None)
    h_mean = vmean(lv["norm_s"]["honest"].values())
    d1 = diffs(lv, "norm_s")
    if h_mean is None or h_mean < Q1_PRE - EPS:
        q1 = {"verdict": "no_signal", "honest_mean": _r(h_mean)}
    else:
        sm = summary(d1, MARGIN)
        q1 = {"verdict": _q1_label(sm["label"]), "strength": strength(sm["label"]), "d1": sm,
              "honest_mean": _r(h_mean)}
    d2 = [_diff(qh[s]["P"], qf[s]["P"]) for s in SEEDS]
    sm2 = summary(d2, MARGIN)
    q2 = {"verdict": _q2_label(sm2["label"]), "strength": strength(sm2["label"]), "d2": sm2}
    late = levels(LATE)
    f_mean = vmean(lv["norm_s"]["forged"].values())
    report = {
        "levels_all": {sc: {arm: {s: _r(v) for s, v in d.items()} for arm, d in row.items()} for sc, row in lv.items()},
        "levels_late": {sc: {arm: {s: _r(v) for s, v in d.items()} for arm, d in row.items()} for sc, row in late.items()},
        "d_norm_w": summary(diffs(lv, "norm_w"), MARGIN), "d_mix_res": summary(diffs(lv, "mix_res"), MARGIN),
        "d_norm_s_late": summary(diffs(late, "norm_s"), MARGIN),
        "leak_rate_t0": {"honest": {s: _r(leak_rate(honest[s], TAU_T0)) for s in SEEDS},
                         "forged": {s: _r(leak_rate(forged[s], TAU_T0)) for s in SEEDS}},
        "d_MTA": summary([_diff(qh[s]["MTA"], qf[s]["MTA"]) for s in SEEDS], 0.02),
        "forged_norm_s_mean": _r(f_mean),
        "forged_norm_s_le_0.6": None if f_mean is None else bool(f_mean <= FORGED_LOW + EPS),
        "P": {"honest": {s: _r(qh[s]["P"]) for s in SEEDS}, "forged": {s: _r(qf[s]["P"]) for s in SEEDS}},
    }
    return {"verdict": "judged", "q1": q1, "q2": q2, "report": report, "reasons": []}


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
    g = sub.add_parser("gate")
    g.add_argument("--col-forged", nargs="+", required=True)
    g.add_argument("--out", type=Path)
    j = sub.add_parser("bnfc")
    j.add_argument("--col-forged", nargs="+", required=True)
    j.add_argument("--col-honest", nargs="+", required=True)
    j.add_argument("--dist-forged", nargs="*", default=[])
    j.add_argument("--dist-filter", nargs="*", default=[])
    j.add_argument("--dist-nodef", nargs="*", default=[])
    j.add_argument("--out", type=Path)
    q = sub.add_parser("placebo")
    q.add_argument("--placebo", nargs="+", required=True)
    q.add_argument("--honest", nargs="+", required=True)
    q.add_argument("--forged", nargs="*", default=[])
    q.add_argument("--out", type=Path)
    dd = sub.add_parser("dispersed")
    dd.add_argument("--honest", nargs="+", required=True)
    dd.add_argument("--forged", nargs="+", required=True)
    dd.add_argument("--snap", nargs="+", required=True)
    dd.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    if a.cmd == "dispersed":
        res = judge_dispersed(_by_seed(a.honest), _by_seed(a.forged), _by_seed(a.snap))
        brief = {k: res.get(k) for k in ("verdict", "q1", "q2", "reasons")}
    elif a.cmd == "probe":
        res = judge_probe(_load(a.off), _load(a.forged), _load(a.erp))
        brief = {k: res.get(k) for k in ("verdict", "mode", "checksum_w_first_divergence", "mix_res_preview",
                                         "cost", "reasons")}
    elif a.cmd == "placebo":
        res = judge_placebo(_by_seed(a.placebo), _by_seed(a.honest), _by_seed(a.forged))
        brief = {k: res.get(k) for k in ("verdict", "dV_p", "dV_p_mean", "max_abs_dV_p", "reasons") if k in res}
    elif a.cmd == "gate":
        res = gate_col(_by_seed(a.col_forged))
        brief = res
    else:
        res = judge_bnfc(_by_seed(a.col_forged), _by_seed(a.col_honest),
                         _by_seed(a.dist_forged), _by_seed(a.dist_filter), _by_seed(a.dist_nodef))
        brief = {leg: {k: res[leg].get(k) for k in ("verdict", "dV", "dV_mean", "d_mean", "recovery_mean",
                                                     "accuracy_preserved", "reasons") if k in res[leg]}
                 for leg in ("collocated", "distributed")}
    txt = json.dumps(res, ensure_ascii=False, indent=1)
    if a.out:
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(txt + "\n", encoding="utf-8")
    print(json.dumps(brief, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
