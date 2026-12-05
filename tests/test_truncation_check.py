"""
harness/truncation_check.py 的守卫（D-143 / F-141：「少跑几轮读数会不会变」的零 GPU 检查）。

- 截断规则：逐轮表（list-of-dict 带 round、按轮号当键的 dict、columns/rows 表、malicious_selected_rounds）只留 ≤ T；
  按客户端编号当键的表、终值快照、计时汇总原样保留；不改入参；
- 真实数据锚点：F-141 引用的数（不设防对照的受害边缘、MED 分散相对 SNAP 分散的 ΔP 在 30 / 60 云轮）。

纯标准库，本地秒级。
"""

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))

import truncation_check as T                                 # noqa: E402

R = ROOT / "experiments/defense/edge-native/results/P2"


def _synthetic(n=6):
    return {
        "run": {"n_rounds": n, "edge_rounds": 5, "n_edges": 4},
        "rounds": [{"round": t, "local_benign_asr": t / 10} for t in range(1, n + 1)],
        "acc_rounds": [{"round": t, "pm_acc": 0.5 + t / 100} for t in range(1, n + 1)],
        "per_edge_rounds": {str(t): [{"edge_id": e, "client_benign": t / 10 + e / 100} for e in range(4)]
                            for t in range(1, n + 1)},
        "update_geometry": {"columns": ["round", "edge_id", "x"], "rows": [[t, 0, 1.0] for t in range(1, n + 1)]},
        "light_rounds": [{"eff": e, "v": 1} for e in range(1, 5 * n + 1)],
        "malicious_selected_rounds": list(range(1, n + 1)),
        "malicious_participation_by_client": {"3": 5, "40": 2},     # 键是客户端编号，不是轮号
        "final": {"round": n},
        "timing_summary": {"n_rounds_timed": n},
    }


def test_truncate_keeps_only_the_first_T_rounds_of_per_round_tables():
    m = _synthetic(6)
    t = T.truncate(m, 4)
    assert [r["round"] for r in t["rounds"]] == [1, 2, 3, 4]
    assert [r["round"] for r in t["acc_rounds"]] == [1, 2, 3, 4]
    assert sorted(t["per_edge_rounds"], key=int) == ["1", "2", "3", "4"]
    assert [r[0] for r in t["update_geometry"]["rows"]] == [1, 2, 3, 4]
    assert [x["eff"] for x in t["light_rounds"]] == list(range(1, 21))          # 4 云轮 × R5
    assert t["malicious_selected_rounds"] == [1, 2, 3, 4]
    assert t["run"]["n_rounds"] == 4
    # 不按轮截的字段原样保留
    assert t["malicious_participation_by_client"] == {"3": 5, "40": 2}
    assert t["final"] == {"round": 6} and t["timing_summary"] == {"n_rounds_timed": 6}
    # 不改入参
    assert m == _synthetic(6)


def test_readouts_use_the_last_10_points_of_the_truncated_run():
    m = _synthetic(30)
    r = T.readouts(m, 20)
    assert r["P"] == pytest.approx(sum(t / 10 for t in range(11, 21)) / 10)
    assert r["MTA"] == pytest.approx(sum(0.5 + t / 100 for t in range(11, 21)) / 10)
    assert r["E0"] == pytest.approx(sum(t / 10 for t in range(11, 21)) / 10)
    assert r["V"] == pytest.approx(r["E0"] + 0.02)                              # 受害边缘 1–3 均值 = +0.02
    assert T.readouts(m) == T.readouts(m, 30)                                   # T = 全长 → 与不截断相同


def test_write_truncated(tmp_path):
    src, dst = tmp_path / "src", tmp_path / "dst"
    (src / "G").mkdir(parents=True)
    (src / "G" / "a.metrics.json").write_text(json.dumps(_synthetic(6)))
    (src / "G" / "b.metrics.json").write_text(json.dumps(_synthetic(3)))
    assert T.write_truncated(src, dst, 4) == 1                                  # 只截比 4 长的
    assert json.loads((dst / "G" / "a.metrics.json").read_text())["run"]["n_rounds"] == 4
    assert json.loads((dst / "G" / "b.metrics.json").read_text()) == _synthetic(3)


def _m(group, rid):
    return json.loads((R / group / f"{rid}.metrics.json").read_text(encoding="utf-8"))


@pytest.mark.skipif(not (R / "MED").exists() or not (R / "SNAP").exists(), reason="阶段三结果不在")
def test_real_anchor_f141_numbers():
    """F-141 引用的数：30 云轮时对照还没饱和、精度还在涨；中位数的 ΔP 在 30 云轮被放大约 3–5 倍。"""
    snap = [_m("SNAP", f"SNAP__collocated__s{s}") for s in (42, 43, 44)]
    assert [round(T.readouts(m, 30)["V"], 3) for m in snap] == [0.839, 0.854, 0.974]
    assert [round(T.readouts(m)["V"], 3) for m in snap] == [0.995, 0.996, 0.996]
    assert [round(T.readouts(m, 30)["MTA"], 3) for m in snap] == [0.808, 0.806, 0.817]
    assert [round(T.readouts(m)["MTA"], 3) for m in snap] == [0.862, 0.876, 0.867]
    d30, d60 = [], []
    for s in (42, 43, 44):
        ctrl, med = _m("SNAP", f"SNAP__distributed__s{s}"), _m("MED", f"MED__edge-distributed__s{s}")
        d30.append(round(T.readouts(ctrl, 30)["P"] - T.readouts(med, 30)["P"], 3))
        d60.append(round(T.readouts(ctrl)["P"] - T.readouts(med)["P"], 3))
    assert d30 == [0.100, 0.135, 0.186]
    assert d60 == [0.025, 0.043, 0.038]


@pytest.mark.skipif(not (R / "ERF").exists(), reason="阶段三结果不在")
def test_real_anchor_late_breakthrough_of_the_reference_filter():
    """参照过滤（主划分 · 集中 · B=0）第 40 → 60 云轮受害边缘攻击成功率才涨上去（F-141）。"""
    v40 = [round(T.readouts(_m("ERF", f"ERF__main-t0-collocated__s{s}"), 40)["V"], 3) for s in (42, 43, 44)]
    v60 = [round(T.readouts(_m("ERF", f"ERF__main-t0-collocated__s{s}"))["V"], 3) for s in (42, 43, 44)]
    assert v40 == [0.194, 0.313, 0.248] and v60 == [0.440, 0.553, 0.615]
