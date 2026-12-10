"""
tests/test_fltrust_tf.py  —  D-152 边缘层 FLTrust 的 TF 侧（真跑 cloud / edge / client）

  · 接线：防御经 EdgeServerBase.__init__ 注入（F-107：生产路径）；每个 (云轮, edge, edge 轮) 一行 [FLTrust]，
    [Decision] 的接纳数 = TS > 0 的上传数；根客户端的 [Client …] 打印不进日志；
  · 根更新 = 一个良性 HierFedRepClient 在边缘干净集上从 θ 出发训一轮（同一流程，逐位相同）；
  · 一次聚合前后：传入的上传 / 下发权重、Python random、numpy 全局 RNG 逐位不变；
  · 边缘模型的主干 = fltrust_spec 的合成结果，头不变。
"""
import random

import numpy as np
import pytest

tf = pytest.importorskip("tensorflow", reason="L1 需要 TF；本地无 TF 时在集群跑")

import test_eval_integration as TEI                          # noqa: E402
from test_eval_grid_tf import _prod_seeding                  # noqa: E402
from client.hier_fedrep import HierFedRepClient              # noqa: E402
from defense import fltrust_spec as S                        # noqa: E402
from defense.fltrust import FLTrustDefense                   # noqa: E402
from models.model_utils import clone_model                   # noqa: E402
from server import eval_grid as EG                           # noqa: E402
from utils.kvline import collect_kv, parse_list              # noqa: E402

FED = {"edge_schedule": "interleaved"}
R, G, N = 2, 2, 2


def _prepare(edges):
    for e in edges:
        r = np.random.default_rng(100 + int(e.edge_id))
        e.clean_x = r.normal(size=(24, TEI.IMG, TEI.IMG, 3)).astype(np.float32)
        e.clean_y = (np.arange(24) % TEI.NCLS).astype(np.int64)


def _patch_cfg(monkeypatch):
    orig = TEI._cfg

    def cfg(aligned):
        c = orig(aligned)
        c["defense"] = {"name": "fltrust"}
        c["data"]["batch_pipeline"] = "per_epoch"
        return c
    monkeypatch.setattr(TEI, "_cfg", cfg)
    return orig


def _run(capsys, monkeypatch):
    orig = _patch_cfg(monkeypatch)
    ev = {"eval_interval": EG.full_interval(G, R), "eval_grid": G}
    random.seed(42)
    cfg, cloud, clients, edges = TEI._setup(True, evaluation=ev,
                                            federation=dict(FED, edge_rounds=R, n_rounds=N))
    _prod_seeding(monkeypatch)
    _prepare(edges)
    cfg["backdoor"]["eval_interval"] = ev["eval_interval"]
    cloud.bd_eval_interval = ev["eval_interval"]
    capsys.readouterr()
    cloud.run()
    monkeypatch.setattr(TEI, "_cfg", orig)
    return capsys.readouterr().out, cloud, clients, edges


def _setup_edge(monkeypatch):
    orig = _patch_cfg(monkeypatch)
    cfg, cloud, clients, edges = TEI._setup(True, federation=dict(FED, edge_rounds=R, n_rounds=N))
    monkeypatch.setattr(TEI, "_cfg", orig)
    _prod_seeding(monkeypatch)
    _prepare(edges)
    for e in edges:
        e.current_round = (1, 1)
    return cfg, cloud, clients, edges


def _uploads(edge, round_idx=1):
    """真实客户端从 θ 训一轮的上传（与生产路径同一个 _collect_updates_serial）。"""
    w = edge.model.get_weights()
    for c in edge.clients:
        c.set_weights(w, w)
    return edge._collect_updates_serial(edge.clients, round_idx, edge_round_idx=1)


def _same(a, b):
    return len(a) == len(b) and all(np.array_equal(np.asarray(x), np.asarray(y)) for x, y in zip(a, b))


def test_wired_through_the_production_path_and_one_line_per_edge_round(capsys, monkeypatch):
    out, cloud, clients, edges = _run(capsys, monkeypatch)
    for e in edges:
        assert isinstance(e.defense, FLTrustDefense) and e.defense.edge is e and e.defense.stat_idx
    rows = collect_kv(out.splitlines(), "[FLTrust]")
    assert sorted((d["round"], d["edge_id"], d["edge_round"]) for d in rows) == [
        (g, e, er) for g in range(1, N + 1) for e in range(2) for er in range(1, R + 1)]
    assert all(d["effective_round"] == (d["round"] - 1) * R + d["edge_round"] for d in rows)
    by_edge = {int(e.edge_id): {int(c.client_id) for c in e.clients} for e in edges}
    for d in rows:
        ids, ts = parse_list(d["ids"]), parse_list(d["ts"])
        assert set(ids) <= by_edge[d["edge_id"]] and len(ids) == len(ts)
        assert all(0.0 <= t <= 1.0 for t in ts)
        assert d["admitted"] == sum(1 for t in ts if t > 0) and d["n_clean"] == 24 and d["g0_norm"] > 0
    dec = [ln for ln in out.splitlines() if "[Decision]" in ln and "fltrust" in ln]
    assert len(dec) == len(rows)
    assert f"[Client {S.ROOT_CLIENT_ID_BASE}" not in out and "Client 1000000" not in out


def test_root_update_is_a_benign_fedrep_client_on_the_clean_set(monkeypatch, capsys):
    cfg, cloud, clients, edges = _setup_edge(monkeypatch)
    e = edges[0]
    ups = _uploads(e)
    theta = e.model.get_weights()
    e.defense.aggregate(ups, theta)
    got = e.defense.last
    # 独立造一个同 id 的良性客户端，同一份干净集，从同一个 θ 训一轮
    twin = HierFedRepClient(S.ROOT_CLIENT_ID_BASE + int(e.edge_id), None, clone_model(e.model), cfg, n_samples=24)
    twin.set_train_source(e.clean_x, e.clean_y, np.arange(24))
    twin.set_weights(theta, theta)
    twin.apply_round_lr(e._lr_round(1, 1))
    up, *_ = twin.local_train(1)
    want = S.fltrust_round([[np.asarray(a) for a in u[0]] for u in ups], theta, up,
                           e.defense._body_idx, e.defense._rest_idx)
    assert want["ts"] == pytest.approx(got["ts"], abs=1e-6)
    assert want["g0_norm"] == pytest.approx(got["g0_norm"], rel=1e-6)
    # 主干可训练权重不含头、不含 BN 统计量
    assert not set(e.defense._body_idx) & set(e._head_w_idx)
    assert not set(e.defense._body_idx) & set(e.defense.stat_idx)
    assert set(e.defense._rest_idx) == set(e.defense.stat_idx) & set(e._base_w_idx)


def test_aggregation_leaves_inputs_and_global_rngs_untouched(monkeypatch, capsys):
    cfg, cloud, clients, edges = _setup_edge(monkeypatch)
    e = edges[1]
    ups = _uploads(e)
    theta = e.model.get_weights()
    snap_ups = [[np.array(a, copy=True) for a in u[0]] for u in ups]
    snap_theta = [np.array(w, copy=True) for w in theta]
    random.seed(7)
    np.random.seed(7)
    py0, np0 = random.getstate(), np.random.get_state()
    e.defense.aggregate(ups, theta)
    assert random.getstate() == py0
    s1 = np.random.get_state()
    assert s1[0] == np0[0] and np.array_equal(s1[1], np0[1]) and s1[2:] == np0[2:]
    assert all(_same(u[0], s) for u, s in zip(ups, snap_ups)) and _same(theta, snap_theta)


def test_edge_round_applies_the_fltrust_backbone_and_keeps_the_head(monkeypatch, capsys):
    cfg, cloud, clients, edges = _setup_edge(monkeypatch)
    e = edges[0]
    theta = e.model.get_weights()
    seen = {}
    real = e.defense.aggregate

    def spy(updates, ref):
        out = real(updates, ref)
        seen["out"] = [np.array(w, copy=True) for w in out]
        return out
    monkeypatch.setattr(e.defense, "aggregate", spy)
    e.run_edge_round(1, 1)
    new = e.model.get_weights()
    for j in e._base_w_idx:
        assert np.array_equal(new[j], seen["out"][j])
    for j in e._head_w_idx:
        assert np.array_equal(new[j], theta[j])
