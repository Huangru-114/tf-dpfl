"""durability 的手算值 + 论文 5.1.4 用到的六个数（真实数据在仓库里时才测）。"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "harness"))
import durability as D  # noqa: E402


def _rounds(vals, start=1):
    return [{"round": start + i, D.KEY: v} for i, v in enumerate(vals)]


def test_first_point_below_threshold_after_stop():
    # 最后投毒轮 3；第 4、5 轮仍高，第 6 轮 < 0.5 → (6 − 3) × 5 = 15
    r = _rounds([0.9, 0.9, 0.9, 0.8, 0.6, 0.4, 0.3])
    assert D.durability(r, 3, 5) == 15


def test_value_exactly_at_threshold_is_not_below():
    r = _rounds([0.9, 0.9, 0.5, 0.49])
    assert D.durability(r, 2, 1) == 2


def test_none_values_are_skipped_and_never_dropping_is_none():
    r = [{"round": 1, D.KEY: 0.9}, {"round": 2, D.KEY: None}, {"round": 3, D.KEY: 0.8}]
    assert D.durability(r, 1, 1) is None


def test_points_before_the_stop_are_ignored():
    r = _rounds([0.1, 0.1, 0.9, 0.2])  # 最后投毒轮 3：第 1、2 轮的低值不算
    assert D.durability(r, 3, 1) == 1


@pytest.mark.skipif(not (D.RESULTS / "G8").is_dir(), reason="没有 G8 结果文件")
def test_thesis_numbers():
    assert D.read("G8", 30, 5) == {"s42": 25, "s43": 10, "s44": 60}
    assert D.read("G8F", 150, 1) == {"s42": 35, "s43": 55, "s44": 30}
