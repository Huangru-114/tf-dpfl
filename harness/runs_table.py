"""
harness/runs_table.py  —  把一堆 metrics.json 压成两张「整洁表」，所有分析与画图都从这两张表出发

    python3 harness/runs_table.py <结果目录或文件>... --out <目录>
        → <目录>/runs.csv    每个 run 一行：实际因素 / 溯源 / 末 10 点均值 / T_θ / 机时 / replicate 编号
        → <目录>/series.csv  长表：run, r_eff, cloud_round, edge_id, metric, value

为什么是这两张表（FINDINGS F-010）：
  · 旧的 plot_exp3.py 按**文件名**认格子（ORDER_3AB、^3c_R、FLAT_CELL 硬编码），
    新运行组一来就得改代码；analyze_exp3.py 的终值取**单个末轮**，而标定规定用
    末 10 点均值（逐点 σ≈0.09 与效应同量级）。
  · 这里按 run 块里的**实际**因素分组（不看文件名），终值一律用末 10 点均值。
    同一因素键 + 同一 seed 出现多份时编 replicate 号 —— 例：def_median_flat_baseline
    实际没开防御，它就作为 flat_baseline 的第 2 份重复出现（F-002 的噪声估计就是这么来的）。

口径版本（PROTOCOL，不是训练 epoch）：取自 run.provenance.protocol；老文件没有这一行，
用 --legacy-protocol 指定（旧方案的 seed42 批次是 P1）。表里出现两种版本就拒绝输出，
除非显式 --allow-mixed —— P1 和 P2 的数字不能放进同一张结论表（AUDIT.md）。

纯标准库，本地与容器里都能跑，不 import TF / numpy。
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_exp3 import THETAS, effective_round_series, first_crossing, hhi   # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

LAST_K = 10                       # 终值 = 末 LAST_K 个评估点的均值（标定 RESULTS.md §4.2）

ASR_METRICS = ("global_asr", "edge_asr", "local_benign_asr", "local_malicious_asr",
               "same_edge_asr", "diff_edge_asr")
ACC_METRICS = ("gm_acc", "em_acc", "pm_acc")
# A4 副列（collect_metrics schema 3）。老文件里没有 → 末 10 点均值为 None、n = 0。
#   *_unfiltered / local_all_asr：A06 四列；*_whitebox：A02 白盒上界；
#   *_stale / pm_acc_stale：A28 的陈旧 PM（D-029 的 pm_acc 门槛读 pm_acc_stale）。
SIDE_ASR_METRICS = ("local_benign_asr_unfiltered", "local_all_asr",
                    "local_all_asr_unfiltered", "global_asr_unfiltered",
                    "local_benign_asr_whitebox", "local_benign_asr_stale",
                    "local_malicious_asr_stale")
SIDE_ACC_METRICS = ("pm_acc_stale",)
# S9 评估细节（collect_metrics schema 7，每个后门评估点都有；老文件 → None）：
#   margin_p50 不饱和（ASR 接近 1 时仍能分辨强弱）；benign_asr_p90 是尾部；
#   yt_clean_benign 区分「触发器特异」与「整体偏向 y_t」；malicious_clean_acc 给 3.2。
DETAIL_METRICS = ("margin_p50", "benign_asr_p90", "yt_clean_benign", "malicious_clean_acc")
EDGE_DETAIL_METRICS = ("margin_p50", "benign_asr_p90", "yt_clean_benign")
T_THETA_METRICS = ("global_asr", "edge_asr", "local_benign_asr")
# S5（D-084）：轻评估点（light_rounds[]，网格点落在 edge 轮之间）有这些主列 —— 它们的终值与 T_θ
# 按有效轮把全量点与轻评估点合成一条网格序列来算（grid_series）。global ASR 与副列只有全量点。
LIGHT_METRICS = ("edge_asr", "local_benign_asr", "local_malicious_asr", "same_edge_asr",
                 "diff_edge_asr", "pm_acc", "em_acc")
LIGHT_EDGE_METRICS = ("edge_asr", "client_benign", "client_malicious", "pm_acc", "em_acc")

# 实际因素 = 决定「这是哪一格」的 run 块字段（seed 单独一列，不进因素键）。
FACTOR_KEYS = ("method", "attack", "defense", "n_clients", "n_edges", "edge_rounds",
               "client_fraction", "poison_ratio", "malicious_per_edge",
               "malicious_placement", "edge_assignment", "local_epochs", "plocal_epochs",
               "attack_stop_round", "attack_start_round", "generator_schedule",
               "edge_shared_blocks",
               "partition", "partition_condition", "partition_alpha_edge",
               "partition_profile", "partition_lambda",
               "eval_grid", "trigger", "bn_forge", "virtual_groups")
# virtual_groups（MTF / D-153，[设定17]）：扁平匹配臂（n_edges=1）按 G 组复现分层臂；none 是缺省 → 记 None，与老文件同格。
# bn_forge（BNF / D-144，[设定16]）：伪造上传的 BN 统计量的档位；off 是缺省 → 记 None，与老文件同格（FACTOR_DEFAULTS）。
# trigger（D-141，[设定15]）：只有 static 策略打 → 三种静态攻击靠它分格；其余策略 / 老文件为 None，同格不变。
# partition_profile / partition_lambda（阶段三 D-130，[Partition] 行）：Dirichlet 客户端层不打 → None，与之前的文件同格。
# eval_grid（S5，[设定8]）：没开网格打 n/a → None，与 S5 之前的文件同格（不需要 FACTOR_DEFAULTS）。
# partition*（S3，[Partition] 行）：旧划分不打这一行 → None，与 S3 之前的文件同格。
# attack_start_round / generator_schedule（S4，[设定7]）：G5 的 t0 与 A/B 臂靠它们区分。
# 因素的缺省值：等于它就记成 None（「这个因素在本 run 不起作用」）。
#   edge_shared_blocks（S8 / 3-E）：0 = FedRep 基线，与 S8 之前的代码（没有 [设定6] → None）
#   是同一种 run。不做这一步，老文件与新的 k=0 文件会被拆成两格；而**不加**这个因素键，
#   G6 的 (a)/(b)/(c) 又会被当成同一格的重复（三臂塌成一格，比较无从谈起）。
#   generator_schedule（S4）：window 是缺省语义，与 S4 之前的文件（没有 [设定7] → None）是同一种 run。
FACTOR_DEFAULTS = {"edge_shared_blocks": 0, "generator_schedule": "window", "bn_forge": "off",
                   "virtual_groups": "none"}
PROV_KEYS = ("protocol", "git", "config_sha", "study", "group", "run_id")

UNKNOWN_PROTOCOL = "unknown"


class MixedProtocolError(ValueError):
    pass


# ══════════════════════════════════════════════════════════════════════════
# 纯计算
# ══════════════════════════════════════════════════════════════════════════

def last_k_mean(values, k: int = LAST_K):
    """末 k 个**有定义**的点的均值与实际用到的点数；一个都没有 → (None, 0)。"""
    vals = [v for v in values if v is not None][-k:]
    if not vals:
        return None, 0
    return sum(vals) / len(vals), len(vals)


# 副列降频之后（D-050 / D-054）不是每个评估点都有值。last_k_mean 先丢 None 再取末 k 个，
# 隔点的列就会往回够到约 20 个评估点 —— 终值窗口与主列不同。副列一律用这个：
SIDE_COLUMN_ANCHOR = {"pm_acc_stale": "pm_acc"}   # acc_rounds[] 每云轮一行，评估点 = pm_acc 有值的行


def window_mean(rows, key: str, k: int = LAST_K, anchor: str | None = None):
    """「末 k 个评估点」窗口内、`key` 有定义的点的均值与点数；一个都没有 → (None, 0)。

    评估点 = rows 的每一行（rounds[] 每行就是一个评估点），或 `anchor` 列 / 本列有值的行
    （acc_rounds[] 每云轮一行，用 pm_acc 认评估点）。每个点都有值时与 last_k_mean 逐位相同。
    """
    pts = [r for r in rows or []
           if anchor is None or r.get(anchor) is not None or r.get(key) is not None][-k:]
    vals = [r.get(key) for r in pts if r.get(key) is not None]
    if not vals:
        return None, 0
    return sum(vals) / len(vals), len(vals)


def grid_series(m: dict, key: str) -> list:
    """
    [(有效轮, 值), …]，按有效轮排序：全量点（rounds[] 或 acc_rounds[]，有效轮 = 云轮 × R）
    + 轻评估点（light_rounds[]，自带 effective_round；只对 LIGHT_METRICS）。

    没有轻评估点（S5 之前的文件、R5 / flat、没开网格）→ 与 effective_round_series 逐位相同。
    """
    run = m.get("run") or {}
    er = run.get("edge_rounds") or 1
    src = m.get("acc_rounds") if key in ACC_METRICS else m.get("rounds")
    pts = effective_round_series(src or [], er, key)
    light = [(r["effective_round"], r[key]) for r in m.get("light_rounds") or []
             if key in LIGHT_METRICS and r.get(key) is not None]
    if light:
        pts = sorted(pts + light, key=lambda t: t[0])
    return pts


def _factor_value(run_block: dict, k: str):
    v = run_block.get(k)
    if k in FACTOR_DEFAULTS and v == FACTOR_DEFAULTS[k]:
        return None
    return json.dumps(v) if isinstance(v, list) else v


def factor_key(run_block: dict) -> tuple:
    return tuple(_factor_value(run_block, k) for k in FACTOR_KEYS)


def _fmt_key(key: tuple) -> str:
    return " | ".join(f"{k}={v}" for k, v in zip(FACTOR_KEYS, key) if v is not None)


def summarize_run(m: dict, *, name: str, source: str, legacy_protocol=None) -> dict:
    """一个 metrics.json → runs.csv 的一行。"""
    run = m.get("run") or {}
    prov = run.get("provenance") or {}
    er = run.get("edge_rounds") or 1
    row = {"run": prov.get("run_id") or name, "source": source}
    for k in PROV_KEYS:
        row[k] = prov.get(k)
    row["protocol"] = prov.get("protocol") or legacy_protocol or UNKNOWN_PROTOCOL
    row["seed"] = run.get("seed")
    for k in FACTOR_KEYS:
        row[k] = _factor_value(run, k)
    row["hhi"] = hhi(run.get("malicious_per_edge") or [])
    row["factor_key"] = _fmt_key(factor_key(run))
    row["exit_code"] = m.get("exit_code")
    row["cli_overrides"] = (None if run.get("cli_overrides") is None
                            else json.dumps(run["cli_overrides"], ensure_ascii=False))
    row["stop_reason"] = run.get("stop_reason")
    row["stopped_at_effective"] = run.get("stopped_at_effective")

    align = run.get("alignment") or {}
    row["alignment_template"] = align.get("template")      # p2 / legacy / mixed；老文件 None
    row["fedrep_order"] = align.get("fedrep_order")

    rounds = m.get("rounds") or []
    for mk in ASR_METRICS:
        # S5：主列的「末 10 个评估点」含轻评估点（网格下 = 末 50 有效轮，与 R 无关）
        vals = ([v for _, v in grid_series(m, mk)] if mk in LIGHT_METRICS
                else [r.get(mk) for r in rounds])
        mean, n = last_k_mean(vals)
        row[f"{mk}_last{LAST_K}"] = mean
        row[f"{mk}_n"] = n
    for mk in SIDE_ASR_METRICS:                       # 副列：末 10 个评估点窗口（D-050）
        mean, n = window_mean(rounds, mk)
        row[f"{mk}_last{LAST_K}"] = mean
        row[f"{mk}_n"] = n
    for mk in DETAIL_METRICS:                         # S9：每个评估点都有 → 与主列同一口径
        mean, n = last_k_mean([r.get(mk) for r in rounds])
        row[f"{mk}_last{LAST_K}"] = mean
        row[f"{mk}_n"] = n
    acc = m.get("acc_rounds") or []
    for mk in ACC_METRICS:
        vals = ([v for _, v in grid_series(m, mk)] if mk in LIGHT_METRICS
                else [r.get(mk) for r in acc])
        mean, n = last_k_mean(vals)
        row[f"{mk}_last{LAST_K}"] = mean
        row[f"{mk}_n"] = n
    for mk in SIDE_ACC_METRICS:                       # 陈旧 pm_acc：同上（D-054）
        mean, n = window_mean(acc, mk, anchor=SIDE_COLUMN_ANCHOR.get(mk))
        row[f"{mk}_last{LAST_K}"] = mean
        row[f"{mk}_n"] = n

    for mk in T_THETA_METRICS:
        series = grid_series(m, mk)              # = effective_round_series(rounds, …) 当没有轻评估点
        for th in THETAS:
            c = first_crossing(series, th)
            row[f"t{th}_{mk}"] = c.t_theta
            row[f"t{th}_{mk}_state"] = ("crossed" if c.crossed else
                                        "left_censored" if c.left_censored else
                                        c.reason or "censored")

    ts = m.get("timing_summary") or {}
    wall = ts.get("wall_total_s")
    row["gpu_h"] = (wall / 3600.0) if wall else None
    return row


def series_rows(m: dict, run_name: str) -> list:
    """一个 metrics.json → series.csv 的若干行（edge_id=-1 表示全局 / 跨 edge 聚合量）。"""
    run = m.get("run") or {}
    er = run.get("edge_rounds") or 1
    out = []
    for r in m.get("rounds") or []:
        for mk in ASR_METRICS + SIDE_ASR_METRICS + DETAIL_METRICS:
            if r.get(mk) is not None:
                out.append((run_name, r["round"] * er, r["round"], -1, mk, r[mk]))
    for r in m.get("acc_rounds") or []:
        for mk in ACC_METRICS + SIDE_ACC_METRICS:
            if r.get(mk) is not None:
                out.append((run_name, r["round"] * er, r["round"], -1, mk, r[mk]))
    for rnd, edges in (m.get("per_edge_rounds") or {}).items():
        for e in edges:
            for mk in ("edge_asr", "client_benign", "client_malicious"):
                if e.get(mk) is not None:
                    out.append((run_name, int(rnd) * er, int(rnd), e["edge_id"],
                                f"edge.{mk}", e[mk]))
    for rnd, edges in (m.get("per_edge_acc_rounds") or {}).items():
        for e in edges:
            for mk in ("em_acc", "pm_acc"):
                if e.get(mk) is not None:
                    out.append((run_name, int(rnd) * er, int(rnd), e["edge_id"],
                                f"edge.{mk}", e[mk]))
    # S5：轻评估点（同名指标，r_eff 用它自带的 effective_round；cloud_round = 它所在的云轮）
    for r in m.get("light_rounds") or []:
        for mk in LIGHT_METRICS:
            if r.get(mk) is not None:
                out.append((run_name, r["effective_round"], r["round"], -1, mk, r[mk]))
    lcols = m.get("per_edge_light_columns") or []
    for eff, rows in (m.get("per_edge_light_rounds") or {}).items():
        for vals in rows:
            d = dict(zip(lcols, vals))
            for mk in LIGHT_EDGE_METRICS:
                if d.get(mk) is not None:
                    out.append((run_name, int(eff), (int(eff) - 1) // er + 1, d["edge_id"],
                                f"edge.{mk}", d[mk]))
    # S9：紧凑行 [edge_id, margin_p50, benign_asr_p90, yt_clean_benign]（列名随文件给出）
    cols = m.get("per_edge_detail_columns") or []
    for rnd, rows in (m.get("per_edge_detail_rounds") or {}).items():
        for vals in rows:
            d = dict(zip(cols, vals))
            for mk in EDGE_DETAIL_METRICS:
                if d.get(mk) is not None:
                    out.append((run_name, int(rnd) * er, int(rnd), d["edge_id"],
                                f"edge.{mk}", d[mk]))
    out.sort(key=lambda t: (t[4], t[3], t[1]))
    return out


def assign_replicates(rows: list) -> None:
    """同一 (因素键, seed) 的多份结果按 source 排序编号 1, 2, …；并写 n_replicates。"""
    groups = {}
    for r in rows:
        groups.setdefault((r["factor_key"], r["seed"]), []).append(r)
    for rs in groups.values():
        rs.sort(key=lambda r: r["source"])
        for i, r in enumerate(rs, 1):
            r["replicate"] = i
            r["n_replicates"] = len(rs)


# ══════════════════════════════════════════════════════════════════════════
# IO
# ══════════════════════════════════════════════════════════════════════════

def find_metrics(paths) -> list:
    files = []
    for p in paths:
        p = Path(p)
        if p.is_dir():
            files.extend(sorted(p.rglob("*.metrics.json")))
        elif p.name.endswith(".metrics.json"):
            files.append(p)
    return sorted(set(files))


def _rel(p: Path) -> str:
    try:
        return str(p.resolve().relative_to(ROOT))
    except ValueError:
        return str(p)


def build(paths, *, legacy_protocol=None, allow_mixed=False, exclude_archive=True):
    """→ (runs_rows, series_rows)。默认跳过 archive* 目录（P0 归档）。"""
    runs, series = [], []
    for f in find_metrics(paths):
        if exclude_archive and any(part.startswith("archive") for part in f.parts):
            continue
        m = json.loads(f.read_text(encoding="utf-8"))
        name = f.name[:-len(".metrics.json")]
        row = summarize_run(m, name=name, source=_rel(f), legacy_protocol=legacy_protocol)
        runs.append(row)
        series.extend(series_rows(m, row["run"]))
    protocols = sorted({r["protocol"] for r in runs})
    if len(protocols) > 1 and not allow_mixed:
        raise MixedProtocolError(
            f"表里混着多个口径版本 {protocols}：P1 与 P2 的数字不能放进同一张表。"
            "分开跑，或确实要比较时加 --allow-mixed")
    assign_replicates(runs)
    return runs, series


RUN_COLUMNS_HEAD = ("run", "source", "protocol", "study", "group", "run_id", "git",
                    "config_sha", "seed", "replicate", "n_replicates", "factor_key",
                    *FACTOR_KEYS, "hhi", "exit_code", "cli_overrides",
                    "stop_reason", "stopped_at_effective", "gpu_h")
SERIES_COLUMNS = ("run", "r_eff", "cloud_round", "edge_id", "metric", "value")


def run_columns(rows) -> list:
    rest = []
    for r in rows:
        for k in r:
            if k not in RUN_COLUMNS_HEAD and k not in rest:
                rest.append(k)
    return [*RUN_COLUMNS_HEAD, *rest]


def write_tables(runs, series, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    cols = run_columns(runs)
    with (out_dir / "runs.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in sorted(runs, key=lambda r: (r["factor_key"], str(r["seed"]), r["replicate"])):
            w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in cols})
    with (out_dir / "series.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(SERIES_COLUMNS)
        w.writerows(series)


def main(argv=None):
    ap = argparse.ArgumentParser(description="metrics.json → runs.csv + series.csv")
    ap.add_argument("paths", nargs="+", help="结果目录（递归）或单个 metrics.json")
    ap.add_argument("--out", required=True, help="输出目录")
    ap.add_argument("--legacy-protocol", help="没有 [Provenance] 行的老文件算哪个口径版本（如 P1）")
    ap.add_argument("--allow-mixed", action="store_true", help="允许混合口径版本（只用于对照）")
    ap.add_argument("--include-archive", action="store_true", help="连 archive* 目录一起读")
    args = ap.parse_args(argv)
    runs, series = build(args.paths, legacy_protocol=args.legacy_protocol,
                         allow_mixed=args.allow_mixed,
                         exclude_archive=not args.include_archive)
    write_tables(runs, series, Path(args.out))
    reps = sum(1 for r in runs if r["n_replicates"] > 1 and r["replicate"] == 1)
    print(f"[runs_table] {len(runs)} runs / {len(series)} series 行 → {args.out}")
    print(f"[runs_table] 口径版本: {sorted({r['protocol'] for r in runs})} · "
          f"有重复的 (因素键, seed): {reps}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
