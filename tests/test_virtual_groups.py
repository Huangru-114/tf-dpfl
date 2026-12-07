"""
tests/test_virtual_groups.py  —  D-153：配对拓扑实验的平坦臂（federation.virtual_groups = G，n_edges = 1）

平坦臂 F 要与分层臂 H5（4 edge × R=5）/ H1（4 edge × R=1）只差聚合拓扑：
  A. 划分：同种子下训练 / 留出 / 干净集索引与 index_sha 和 n_edges = G 时逐个相同（纯 numpy）；
  B. 攻击者：按 G 组的块归属解析，与 n_edges = G 的 by_edge 布点逐个相同（需要 TF：attack.backdoor）；
  C. 选人：每个有效轮被选中的客户端集合 = 4 个真实 edge 在同一有效轮各自选中的并集（需要 TF：真实的
     EdgeServerBase.select_clients 走两条路径）；
  D. 不开（不写 virtual_groups）时旧配置的划分 sha 不变；
  E. config_validate：只放行一种组合，其余拒绝；[设定17] 自描述被 collect_metrics 解析；
  F. collect_metrics.client_rounds：每个评估点的逐客户端值。
"""
import copy
import io
import sys
import types
from contextlib import redirect_stdout
from pathlib import Path

import numpy as np
import pytest
import yaml

from config_validate import ConfigError, validate_config
from data import designed_partition as D
from server.participation import edge_quota, virtual_group_select, virtual_group_rngs

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))
from collect_metrics import collect   # noqa: E402

SNAP = ROOT / "experiments/defense/edge-native/configs/SNAP__collocated__s42.yaml"
LABELS = np.repeat(np.arange(D.K), D.SUPPLY_PER_CLASS)


def _hier(seed=42, per_edge=(10, 0, 0, 0)):
    c = yaml.safe_load(SNAP.read_text())
    c["seed"] = seed
    c["backdoor"]["malicious_per_edge"] = list(per_edge)
    return c


def _flat(seed=42, per_edge=(10, 0, 0, 0)):
    c = _hier(seed, per_edge)
    c["federation"]["n_edges"] = 1
    c["federation"]["virtual_groups"] = 4
    c["federation"]["edge_rounds"] = 1
    c["training"]["n_rounds"] = 300
    # 与登记表 MTF 同：全量评估落在同一批有效轮（每 5 个有效轮一次），R = 1 下不支持的记录开关关掉
    c["evaluation"].update({"eval_interval": 5, "post_agg_eval": False, "frozen_trigger": False})
    c["evaluation"].pop("snapshot_rounds", None)
    c["backdoor"]["eval_interval"] = 5
    return c


def _validate(cfg):
    buf = io.StringIO()
    with redirect_stdout(buf):
        validate_config(copy.deepcopy(cfg))
    return buf.getvalue()


# ── A. 划分 ──────────────────────────────────────────────────────────────────
@pytest.mark.parametrize("seed", [42, 43, 44])
def test_flat_partition_is_identical_to_four_edges(seed):
    h = D.designed_partition(LABELS, _hier(seed), seed=seed)
    f = D.designed_partition(LABELS, _flat(seed), seed=seed)
    assert f["info"]["index_sha"] == h["info"]["index_sha"]
    for key in ("train_indices", "test_indices", "clean_indices"):
        assert len(f[key]) == len(h[key])
        assert all((a == b).all() for a, b in zip(f[key], h[key]))
    assert f["assignments"] == h["assignments"] == [e for e in range(4) for _ in range(25)]
    assert f["info"]["virtual_groups"] == 4 and "virtual_groups" not in h["info"]


def test_partition_groups_falls_back_to_n_edges():
    assert D.partition_groups(_hier()) == 4
    assert D.partition_groups(_flat()) == 4
    c = _hier()
    c["federation"]["n_edges"] = 2
    assert D.partition_groups(c) == 2


def test_without_virtual_groups_a_single_edge_cannot_use_the_designed_table():
    """反向锚点：n_edges = 1 而不写 virtual_groups → designed 的 4-edge 比例表直接拒绝
    （平坦臂只有经虚拟组才能拿到同一份划分；A 测的不是恒等）。"""
    c = _flat()
    del c["federation"]["virtual_groups"]
    with pytest.raises(ValueError, match="4 edge"):
        D.designed_partition(LABELS, c, seed=42)


# ── B. 攻击者 ────────────────────────────────────────────────────────────────
@pytest.mark.parametrize("per_edge", [(10, 0, 0, 0), (3, 3, 2, 2)])
@pytest.mark.parametrize("seed", [42, 43, 44])
def test_malicious_ids_are_identical(seed, per_edge):
    pytest.importorskip("tensorflow")
    from attack.backdoor import resolve_malicious_ids
    h, f = _hier(seed, per_edge), _flat(seed, per_edge)
    ah = D.designed_partition(LABELS, h, seed=seed)["assignments"]
    af = D.designed_partition(LABELS, f, seed=seed)["assignments"]
    mh = resolve_malicious_ids(h["backdoor"], 100, assignments=ah, seed=seed)
    mf = resolve_malicious_ids(f["backdoor"], 100, assignments=af, seed=seed)
    assert mh == mf and len(mh) == 10


def test_snap_collocated_s42_malicious_ids_match_the_logged_run():
    pytest.importorskip("tensorflow")
    from attack.backdoor import resolve_malicious_ids
    f = _flat(42)
    af = D.designed_partition(LABELS, f, seed=42)["assignments"]
    got = sorted(resolve_malicious_ids(f["backdoor"], 100, assignments=af, seed=42))
    assert got == [6, 7, 9, 10, 15, 16, 17, 19, 20, 24]      # SNAP__collocated__s42 的 [Backdoor] 行


# ── C. 选人 ──────────────────────────────────────────────────────────────────
def _edge(cfg, edge_id, client_ids):
    """真实的 EdgeServerBase.select_clients / _n_select，挂在一个只带所需属性的对象上（不建模型）。"""
    pytest.importorskip("tensorflow")
    from server.edge_server_base import EdgeServerBase
    from alignment import get_switch
    seed = int(cfg["seed"])
    vg = cfg["federation"].get("virtual_groups")
    ns = types.SimpleNamespace(
        edge_id=edge_id, config=cfg, clients=list(client_ids),
        rng=np.random.default_rng([seed, edge_id]),
        _vg_rngs=virtual_group_rngs(seed, vg) if vg is not None else None,
        _edge_rounds=int(cfg["federation"]["edge_rounds"]),
        _quota_axis=get_switch(cfg, "federation.quota_round_axis"))
    ns._n_select = types.MethodType(EdgeServerBase._n_select, ns)
    ns.select = types.MethodType(EdgeServerBase.select_clients, ns)
    return ns


def _hier_selection(cfg):
    R = int(cfg["federation"]["edge_rounds"])
    G = int(cfg["federation"]["n_edges"])
    edges = [_edge(cfg, e, range(25 * e, 25 * e + 25)) for e in range(G)]
    out = {}
    for g in range(1, 300 // R + 1):
        for er in range(1, R + 1):
            t = (g - 1) * R + er
            for e in edges:
                out.setdefault(t, set()).update(e.select(g, er))
    return out


@pytest.mark.parametrize("seed", [42, 44])
def test_flat_selection_equals_union_of_the_four_edges(seed):
    f = _flat(seed)
    edge = _edge(f, 0, range(100))
    flat = {t: set(edge.select(t, 1)) for t in range(1, 301)}
    h5 = _hier(seed)
    assert int(h5["federation"]["edge_rounds"]) == 5
    assert flat == _hier_selection(h5)
    h1 = _hier(seed)
    h1["federation"]["edge_rounds"] = 1
    assert flat == _hier_selection(h1)                     # H1 臂逐轮也相同
    assert all(len(s) == 10 for s in flat.values())


def test_flat_selection_without_virtual_groups_differs():
    """反向锚点：单个边缘不分组地抽 10 个 → 与 4 个 edge 的并集不同（证明 C 的相等不是平凡的）。"""
    f = _flat(42)
    del f["federation"]["virtual_groups"]
    edge = _edge(f, 0, range(100))
    flat = {t: set(edge.select(t, 1)) for t in range(1, 301)}
    assert flat != _hier_selection(_hier(42))


def test_virtual_group_select_quota_and_errors():
    rngs = virtual_group_rngs(42, 4)
    for t in range(1, 9):
        ids = virtual_group_select(rngs, t, n_clients=100, client_fraction=0.1)
        assert len(ids) == 10 and len(set(ids)) == 10
        per = [sum(1 for i in ids if i // 25 == g) for g in range(4)]
        assert per == [edge_quota(g, t, n_clients=100, n_edges=4, client_fraction=0.1,
                                  n_local_clients=25) for g in range(4)]
    with pytest.raises(ValueError):
        virtual_group_select(virtual_group_rngs(42, 3), 1, n_clients=100, client_fraction=0.1)


# ── E. 配置校验与自描述 ──────────────────────────────────────────────────────
def test_flat_config_validates_and_prints_settings17():
    out = _validate(_flat())
    ln = next(x for x in out.splitlines() if x.startswith("[设定17]"))
    assert "virtual_groups=4" in ln
    m = collect(out)
    assert m["run"]["virtual_groups"] == 4


def test_hier_config_prints_none():
    out = _validate(_hier())
    m = collect(out)
    assert m["run"]["virtual_groups"] == "none"
    assert collect("no settings here")["run"]["virtual_groups"] is None


@pytest.mark.parametrize("path,value,match", [
    ("federation.n_edges", 4, "只配 n_edges = 1"),
    ("federation.partition", "noniid", "S3 划分"),
    ("backdoor.malicious_placement", "concentrated", "by_edge"),
    ("defense.name", "median", "不设防"),
    ("federation.quota_round_axis", "cloud", "quota_round_axis"),   # P2 口径先拦（同样拒绝）
    ("evaluation.update_ck", True, "update_ck"),
    ("evaluation.test_client_eval", True, "test_client_eval"),
    ("backdoor.forced_participation", True, "forced_participation"),
])
def test_config_validate_rejects(path, value, match):
    c = _flat()
    cur = c
    *head, last = path.split(".")
    for k in head:
        cur = cur.setdefault(k, {})
    cur[last] = value
    with pytest.raises(ConfigError, match=match):
        _validate(c)


@pytest.mark.parametrize("vg,per_edge", [(1, [10]), (True, [10]), (3, [4, 3, 3]), ("4", [10, 0, 0, 0])])
def test_config_validate_rejects_bad_group_counts(vg, per_edge):
    c = _flat()
    c["federation"]["virtual_groups"] = vg
    c["backdoor"]["malicious_per_edge"] = per_edge
    with pytest.raises(ConfigError, match="virtual_groups"):
        _validate(c)


# ── F. client_rounds ────────────────────────────────────────────────────────
def test_client_rounds_collects_every_eval_point():
    log = "\n".join([
        "[设定17] virtual_groups=4",
        "[ClientEval] round=5 | edge_id=0 | ids=1/0 | mal=0/1 | asr=0.2/0.9 | acc=0.7/0.6 | yt=0.1/0.1 | mmed=1/1 | n=125/125",
        "[ClientEval] round=10 | edge_id=0 | ids=0/1 | mal=1/0 | asr=0.8/0.3 | acc=0.6/0.7 | yt=0.1/0.1 | mmed=1/1 | n=125/125",
    ])
    rows = collect(log)["client_rounds"]
    assert [r["round"] for r in rows] == [5, 10]
    assert rows[0]["client_id"] == [0, 1] and rows[0]["asr"] == [0.9, 0.2]
    assert rows[0]["malicious"] == [True, False]
    assert rows[1]["asr"] == [0.8, 0.3]
    assert collect("")["client_rounds"] == []
    # 体积预算：没开 virtual_groups 的 run 不收（每 run 约 +540 KB），同样的 [ClientEval] 行 → []
    assert collect(log.replace("virtual_groups=4", "virtual_groups=none"))["client_rounds"] == []
    assert collect(log.split("\n", 1)[1])["client_rounds"] == []
