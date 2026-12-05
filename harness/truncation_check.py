#!/usr/bin/env python3
"""
harness/truncation_check.py  —  「少跑几轮，读数会不会变」的零 GPU 检查（D-143 / F-141 的证据出处）

前提（为什么截断等于短跑）：P2 下训练不读 `federation.n_rounds`（学习率按当前轮号衰减、配额按有效轮轮转），
`stopping` 关、确定性开 → 一个 N 云轮 run 的前 T 轮与直接跑 T 云轮的 run 逐位相同（GPU 确定性 F-045）。
所以把 metrics.json 的逐轮表截到 T 轮，就是「只跑 T 轮」会得到的数据（快照、计时汇总等非逐轮字段原样保留）。

    python3 harness/truncation_check.py                       # 阶段三 60 云轮 run 的读数表（T = 20 / 30 / 40 / 60）
    python3 harness/truncation_check.py --write /tmp/P2_T30 --T 30
        # 把整个 results/P2 截到 30 云轮写到别处，可直接喂判定脚本（例：edge_ref_filter_verdict.py --filter /tmp/P2_T30/ERF/*.json …；
        #  要求「跑满 60 云轮」的判定脚本（supp_verdict 等）要把它的 N_ROUNDS 常量临时改成 T 再跑）

读数（与各判定脚本同口径：末 10 个有定义的点的均值，`d0_power.last_k_mean`）：
  V     受害边缘（1–3）良性端攻击成功率的均值   E0  边缘 0 良性端
  P     全部良性端池化 `local_benign_asr`         MTA `acc_rounds[].pm_acc`

纯标准库（+ 已有 harness 模块），不 import TF。
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from d0_power import last_k_mean                       # noqa: E402
from decay_verdict import edge_by_round                # noqa: E402

ROOT = HERE.parent
RESULTS = ROOT / "experiments/defense/edge-native/results/P2"
HORIZONS = (20, 30, 40, 60)

# 不按轮截断的字段：终值快照 / 汇总 / 按客户端编号当键的表（键是数字但不是轮号）
_KEEP = {"run", "final", "final_acc", "per_edge_final", "per_edge_acc_final", "client_final",
         "malicious_participation_by_client", "timing_summary", "gpu_mem", "dumps", "pack"}


def _is_int(k) -> bool:
    try:
        int(k)
        return True
    except (TypeError, ValueError):
        return False


def truncate(m: dict, T: int) -> dict:
    """逐轮表只留第 1–T 云轮；`run.n_rounds = T`。不改入参。"""
    m = json.loads(json.dumps(m))
    R = int((m.get("run") or {}).get("edge_rounds") or 1)
    for key, v in list(m.items()):
        if key in _KEEP:
            continue
        if key == "malicious_selected_rounds":
            m[key] = [r for r in v if int(r) <= T]
        elif isinstance(v, dict) and "columns" in v and "rows" in v:
            cols = list(v["columns"])
            if "round" in cols:
                i = cols.index("round")
                m[key] = {**v, "rows": [r for r in v["rows"] if r[i] is None or int(r[i]) <= T]}
        elif isinstance(v, dict) and v and all(_is_int(k) for k in v):
            m[key] = {k: x for k, x in v.items() if int(k) <= T}
        elif isinstance(v, list) and v and isinstance(v[0], dict) and "round" in v[0]:
            m[key] = [x for x in v if x.get("round") is None or int(x["round"]) <= T]
        elif isinstance(v, list) and v and isinstance(v[0], dict) and "eff" in v[0]:
            m[key] = [x for x in v if int(x["eff"]) <= T * R]
    m["run"]["n_rounds"] = T
    return m


def readouts(m: dict, T: int | None = None) -> dict:
    """末 10 点读数（T 给了就只看第 1–T 云轮）。"""
    m = truncate(m, T) if T is not None else m

    def l10(pairs):
        return last_k_mean([v for _, v in sorted(pairs)])[0]

    e = {i: l10(edge_by_round(m, i).items()) for i in range(4)}
    vic = [e[i] for i in (1, 2, 3)]
    return {"E0": e[0], "V": None if None in vic else sum(vic) / 3,
            "P": l10((r["round"], r.get("local_benign_asr")) for r in m.get("rounds") or []),
            "MTA": l10((r["round"], r.get("pm_acc")) for r in m.get("acc_rounds") or [])}


def table(results: Path = RESULTS, horizons=HORIZONS, n_rounds: int = 60) -> dict:
    """{run_id: {T: 读数}}，只取 4 边缘、跑满 n_rounds 云轮的 run。"""
    out = {}
    for f in sorted(results.glob("*/*.metrics.json")):
        m = json.loads(f.read_text(encoding="utf-8"))
        run = m.get("run") or {}
        if run.get("n_rounds") != n_rounds or run.get("n_edges") != 4:
            continue
        out[f.name.replace(".metrics.json", "")] = {T: readouts(m, None if T == n_rounds else T) for T in horizons}
    return out


def write_truncated(src: Path, dst: Path, T: int) -> int:
    n = 0
    for f in src.rglob("*.metrics.json"):
        m = json.loads(f.read_text(encoding="utf-8"))
        out = dst / f.relative_to(src)
        out.parent.mkdir(parents=True, exist_ok=True)
        if int((m.get("run") or {}).get("n_rounds") or 0) > T:
            out.write_text(json.dumps(truncate(m, T)), encoding="utf-8")
            n += 1
        else:
            shutil.copy(f, out)
    for f in src.rglob("*.gpu.json"):
        out = dst / f.relative_to(src)
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(f, out)
    return n


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--results", type=Path, default=RESULTS)
    ap.add_argument("--write", type=Path, help="把 results 截到 --T 云轮写到这个目录")
    ap.add_argument("--T", type=int, default=30)
    a = ap.parse_args(argv)
    if a.write:
        print(f"[truncation] 截到 {a.T} 云轮的 run：{write_truncated(a.results, a.write, a.T)} 个 → {a.write}")
        return 0
    f = lambda x: "    na" if x is None else f"{x:6.3f}"                          # noqa: E731
    print(f"{'run':34s} " + "  ".join(f"V@{T:<4d}" for T in HORIZONS) + "   " + "  ".join(f"MTA@{T:<3d}" for T in HORIZONS))
    for rid, d in table(a.results).items():
        print(f"{rid:34s} " + "  ".join(f(d[T]["V"]) for T in HORIZONS) + "   " + "  ".join(f(d[T]["MTA"]) for T in HORIZONS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
