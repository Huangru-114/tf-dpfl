"""
tests/test_fltrust_spec.py  —  D-152 边缘层 FLTrust 的算术（defense/fltrust_spec.py，纯 numpy）+ 配置校验 + 日志解析

  · TS = ReLU(cos(gᵢ, g₀))；任一范数为 0 → TS = 0、cos 记 None；
  · 主干可训练权重 = θ + Σ TSᵢ·gᵢ·‖g₀‖/‖gᵢ‖ / Σ TSᵢ（手算值；上传放大 10 倍结果不变 = 幅度归一真的生效）；
  · 统计量位置 = TS 加权平均（不归一）；头位置 = θ；Σ TS = 0 → θ 的副本；
  · config_validate 只放行 hier_fedrep + S3 + [edge] + per_epoch + edge_shared_blocks = 0；
  · collect_metrics.fltrust_scores 把 [FLTrust] 行展开成每个上传一行。
"""
import copy
import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

import numpy as np
import pytest
import yaml

from config_validate import ConfigError, validate_config
from defense import fltrust_spec as S
from utils.kvline import fmt_list, format_kv

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))
from collect_metrics import collect   # noqa: E402

SNAP = ROOT / "experiments/defense/edge-native/configs/SNAP__distributed__s42.yaml"

# 一个四变量的「模型」：0 = 主干可训练（2 维）、1 = BN 统计量（1 维）、2 = 私有头、3 = 主干可训练（1 维）
BASE, MASK = [0, 1, 3], [True, False, True, True]
REF = [np.array([1.0, 1.0], np.float32), np.array([0.5], np.float32),
       np.array([9.0], np.float32), np.array([0.0], np.float32)]


def _up(d_body0, stat, d_body3, head=7.0):
    return [REF[0] + np.asarray(d_body0, np.float32), np.array([stat], np.float32),
            np.array([head], np.float32), REF[3] + np.array([d_body3], np.float32)]


# ── 算术 ─────────────────────────────────────────────────────────────────────
def test_split_indices():
    assert S.split_indices(BASE, MASK) == ([0, 3], [1])


def test_trust_scores_relu_cos_and_zero_norms():
    ts, cs, ns, n0 = S.trust_scores([[1, 0], [-1, 0], [1, 1], [0, 0]], [2, 0])
    assert n0 == 2.0
    assert ts == pytest.approx([1.0, 0.0, 2 ** -0.5, 0.0])
    assert cs[:3] == pytest.approx([1.0, -1.0, 2 ** -0.5]) and cs[3] is None
    assert ns == pytest.approx([1.0, 1.0, 2 ** 0.5, 0.0])
    ts0, cs0, _, _ = S.trust_scores([[1, 0]], [0, 0])
    assert ts0 == [0.0] and cs0 == [None]


def test_round_matches_hand_computation():
    body, rest = S.split_indices(BASE, MASK)
    root = _up([2.0, 0.0], 0.0, 0.0)                # g₀ = (2, 0, 0)，‖g₀‖ = 2
    a = _up([1.0, 0.0], 0.2, 0.0)                    # 同向：TS = 1
    b = _up([1.0, 1.0], 0.8, 0.0)                    # 45°：TS = 1/√2
    c = _up([-3.0, 0.0], 5.0, 0.0)                   # 反向：TS = 0（不进主干、也不进统计量）
    res = S.fltrust_round([a, b, c], REF, root, body, rest)
    t1, t2 = 1.0, 2 ** -0.5
    ga = np.array([1.0, 0.0, 0.0]) * 2 / 1
    gb = np.array([1.0, 1.0, 0.0]) * 2 / 2 ** 0.5
    g = (t1 * ga + t2 * gb) / (t1 + t2)
    w = res["weights"]
    assert w[0] == pytest.approx(REF[0] + g[:2], abs=1e-6)
    assert w[3] == pytest.approx(REF[3] + g[2:], abs=1e-6)
    assert w[1] == pytest.approx([(t1 * 0.2 + t2 * 0.8) / (t1 + t2)], abs=1e-6)
    assert w[2] == pytest.approx(REF[2])            # 头 = θ
    assert res["admitted"] == [0, 1] and res["ts"][2] == 0.0
    assert all(x.dtype == np.float32 for x in w)


def test_magnitude_normalisation_makes_scaling_irrelevant():
    body, rest = S.split_indices(BASE, MASK)
    root = _up([0.3, 0.1], 0.0, 0.2)
    a = _up([0.2, 0.1], 0.4, 0.1)
    big = _up([2.0, 1.0], 0.4, 1.0)                  # 同方向放大 10 倍
    r1 = S.fltrust_round([a], REF, root, body, rest)["weights"]
    r2 = S.fltrust_round([big], REF, root, body, rest)["weights"]
    for x, y in zip(r1, r2):
        assert x == pytest.approx(y, abs=1e-6)
    # 反向锚点：不归一时（直接平均增量）两者不同
    assert not np.allclose(a[0], big[0])


def test_all_zero_trust_leaves_the_model_unchanged():
    body, rest = S.split_indices(BASE, MASK)
    root = _up([1.0, 0.0], 0.0, 0.0)
    res = S.fltrust_round([_up([-1.0, 0.0], 3.0, 0.0), _up([0.0, 0.0], 3.0, 0.0)], REF, root, body, rest)
    assert res["admitted"] == []
    for x, y in zip(res["weights"], REF):
        assert np.array_equal(x, y) and x is not y


def test_inputs_are_not_modified():
    body, rest = S.split_indices(BASE, MASK)
    ups = [_up([1.0, 0.0], 0.2, 0.1), _up([0.5, 0.5], 0.3, 0.0)]
    root = _up([1.0, 0.2], 0.0, 0.1)
    snap = [copy.deepcopy(u) for u in ups] + [copy.deepcopy(REF), copy.deepcopy(root)]
    S.fltrust_round(ups, REF, root, body, rest)
    for x, y in zip(ups + [REF, root], snap):
        assert all(np.array_equal(p, q) for p, q in zip(x, y))


# ── 配置校验 ─────────────────────────────────────────────────────────────────
def _cfg(**over):
    c = yaml.safe_load(SNAP.read_text())
    c["defense"]["name"] = "fltrust"
    for path, v in over.items():
        cur = c
        *head, last = path.split("__")
        for k in head:
            cur = cur.setdefault(k, {})
        cur[last] = v
    return c


def _validate(c):
    buf = io.StringIO()
    with redirect_stdout(buf):
        validate_config(copy.deepcopy(c))
    return buf.getvalue()


def test_snap_with_fltrust_validates():
    assert "[配置校验] 通过" in _validate(_cfg())


@pytest.mark.parametrize("over,match", [
    ({"training__drift_correction": "hier_ditto"}, "hier_fedrep"),
    ({"defense__layers": ["edge", "cloud"]}, "fltrust"),
    ({"federation__edge_shared_blocks": 1}, "edge_shared_blocks"),
    ({"federation__design__clean_per_edge": 0}, "clean_per_edge"),
    ({"data__batch_pipeline": "legacy"}, "per_epoch|batch_pipeline"),
])
def test_config_validate_rejects(over, match):
    with pytest.raises(ConfigError, match=match):
        _validate(_cfg(**over))


# ── 日志解析 ─────────────────────────────────────────────────────────────────
def test_collect_fltrust_scores_expands_per_upload():
    ln = "    " + format_kv("[FLTrust]", {
        "effective_round": 7, "edge_round": 2, "ids": fmt_list([12, 3]), "ts": fmt_list([0.5, 0.0], 6),
        "cos": fmt_list([0.5, None], 6), "norm": fmt_list([1.25, 0.0], 6), "g0_norm": 2.0,
        "n_clean": 500, "root_loss": 1.5, "admitted": 1, "fltrust_s": 3.1}, round_idx=2, edge_id=1, digits=6)
    t = collect(ln)["fltrust_scores"]
    assert t["columns"][:5] == ["round", "edge_id", "effective_round", "edge_round", "cid"]
    assert t["rows"] == [[2, 1, 7, 2, 12, 0.5, 0.5, 1.25, 2.0, 1.5, 500],
                         [2, 1, 7, 2, 3, 0.0, None, 0.0, 2.0, 1.5, 500]]
    assert collect("")["fltrust_scores"]["rows"] == []


def test_fields_constant_matches_the_printed_line():
    """[FLTrust] 行的字段集合 = FLTRUST_FIELDS（collect 侧靠这些名字取值）。"""
    src = (ROOT / "fedavg/defense/fltrust.py").read_text()
    for f in S.FLTRUST_FIELDS:
        assert f'"{f}"' in src
