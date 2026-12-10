"""判定规则 v2（FINDINGS N-020 … N-023）：每个分支 + 门槛反向锚点。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "harness"))

import pytest  # noqa: E402

from verdict_rule_v2 import label, summary, strength  # noqa: E402

T = 0.10


@pytest.mark.parametrize("ds,want", [
    ([0.20, 0.15, 0.11], "consistent_pos"),
    ([-0.20, -0.15, -0.11], "consistent_neg"),
    ([0.30, 0.15, 0.02], "mean_pos"),            # 一个种子没过 θ，均值过了
    ([-0.30, -0.15, -0.02], "mean_neg"),
    ([0.30, -0.12, 0.20], "mixed"),              # 两个方向都有种子过 θ
    ([0.05, -0.05, 0.09], "null"),
    ([0.12, 0.05, 0.02], "inconclusive"),        # 均值 0.063 < θ，但一个种子过了
    ([0.30, 0.0, -0.05], "inconclusive"),        # 均值 0.0833 < θ：一个大种子撑不起「均值支持」
])
def test_branches(ds, want):
    assert label(ds, T) == want


def test_threshold_is_inclusive_with_tolerance():
    assert label([0.10, 0.10, 0.10], T) == "consistent_pos"
    assert label([0.10 - 1e-12, 0.10, 0.10], T) == "consistent_pos"   # 容差内
    # 两个种子恰在门槛上、一个差一点：均值 0.09997 < θ → 不是「均值支持」
    assert label([0.0999, 0.10, 0.10], T) == "inconclusive"
    # 反向锚点：若把 >= 写成 >，第一条会变成 null
    assert label([0.0999, 0.0999, 0.0999], T) == "null"


def test_mixed_takes_precedence_over_mean():
    assert label([0.6, 0.6, -0.11], T) == "mixed"


def test_missing_value_is_insufficient():
    assert label([0.2, None, 0.3], T) == "insufficient"
    assert label([], T) == "insufficient"


def test_summary_fields():
    s = summary([0.30, 0.15, 0.02], T)
    assert s["label"] == "mean_pos"
    assert s["per_seed"] == [0.3, 0.15, 0.02]
    assert s["mean"] == pytest.approx(0.1567, abs=1e-4)
    assert (s["min"], s["max"], s["n_pass"]) == (0.02, 0.3, 2)


def test_strength():
    assert strength("consistent_pos") == "consistent"
    assert strength("mean_neg") == "mean"
    assert strength("null") is None
