#!/usr/bin/env python3
"""判定规则 v2（FINDINGS N-020 … N-023 共用；DECISIONS D-149）。纯标准库。

一个比较有三个种子的配对差 d（正号 = 该比较关心的方向），门槛 θ。按序判、先命中为准：

  1. 有种子 d ≥ θ、又有种子 d ≤ −θ           → mixed          （方向不一致）
  2. 三个都 d ≥ θ / 三个都 d ≤ −θ            → consistent_pos / consistent_neg
  3. 均值 ≥ θ / 均值 ≤ −θ                     → mean_pos / mean_neg
  4. 三个都 |d| < θ                           → null
  5. 其余（均值未过 θ，但有一个种子单方向过 θ）→ inconclusive

门槛比较带 EPS 容差（与 bnf_verdict / supp_verdict 一致）。缺值（None）→ insufficient。
"""
from __future__ import annotations

import math

EPS = 1e-9
POSITIVE = ("consistent_pos", "mean_pos")
NEGATIVE = ("consistent_neg", "mean_neg")


def mean(xs):
    xs = [float(x) for x in xs if x is not None]
    return math.fsum(xs) / len(xs) if xs else None


def label(diffs, theta: float) -> str:
    """配对差列表 → v2 标签。"""
    ds = list(diffs)
    if not ds or any(d is None for d in ds):
        return "insufficient"
    th = float(theta)
    up = [d >= th - EPS for d in ds]
    down = [d <= -th + EPS for d in ds]
    if any(up) and any(down):
        return "mixed"
    if all(up):
        return "consistent_pos"
    if all(down):
        return "consistent_neg"
    m = mean(ds)
    if m >= th - EPS:
        return "mean_pos"
    if m <= -th + EPS:
        return "mean_neg"
    if all(abs(d) < th - EPS for d in ds):
        return "null"
    return "inconclusive"


def summary(diffs, theta: float, nd: int = 4) -> dict:
    """标签 + 逐种子值 + 均值 + 最小–最大（论文与判定 JSON 都从这里取）。"""
    ds = list(diffs)
    vals = [None if d is None else round(float(d), nd) for d in ds]
    ok = [d for d in ds if d is not None]
    return {
        "label": label(ds, theta),
        "theta": theta,
        "per_seed": vals,
        "mean": None if not ok else round(mean(ok), nd),
        "min": None if not ok else round(min(ok), nd),
        "max": None if not ok else round(max(ok), nd),
        "n_pass": sum(1 for d in ok if d >= theta - EPS),
    }


def strength(lbl: str) -> str | None:
    """consistent_* → 'consistent'；mean_* → 'mean'；其余 None。"""
    if lbl.startswith("consistent_"):
        return "consistent"
    if lbl.startswith("mean_"):
        return "mean"
    return None
