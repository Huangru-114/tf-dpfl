"""
defense/fltrust.py  —  边缘层 FLTrust（D-152；Cao et al., NDSS'21 “FLTrust: Byzantine-robust FL via Trust Bootstrapping”）

边缘服务器可信、持有 500 张干净图（S3 的边缘干净集）= FLTrust 的根数据集。每个 edge 轮：
  1. 根客户端（一个**良性** HierFedRepClient，数据 = 本 edge 干净集）从本轮下发的边缘模型 θ 出发，
     按良性客户端同一个流程训练（头 plocal_epochs → 主干 local_epochs，同 lr 日程 / 批大小 / 增强 / 私有 BN 统计量）；
     它的主干增量就是参照更新 g₀；私有头与私有统计量像良性客户端一样跨轮保留；
  2. 信任分与聚合的算术在 `defense/fltrust_spec.py`（不 import TF）；只用主干的**可训练**权重
     （私有头不进 —— 陷阱 #9；BN 滑动统计量按同一组 TS 加权平均）。
**不读恶意端身份**：只记 client_id；TS > 0 的上传记作接纳（[Decision] 行、TPR / FPR 统计）。

围栏（同 edge_ref）：clone_model 与根客户端训练整段包 `random.getstate()/setstate()`（F-078）；
根客户端的 RNG 是它自己的 default_rng([seed, BASE + edge_id])，不碰全局 np.random；
它的 `[Client …]` 打印被吞掉（不进日志 → collect_metrics 不会把它当成第 1000000 号客户端）。
每轮一行 `[FLTrust]`（字段 = fltrust_spec.FLTRUST_FIELDS）。
"""
from __future__ import annotations

import contextlib
import io
import random
import time

import numpy as np

from utils.kvline import fmt_list, format_kv

from . import fltrust_spec as S
from .base_defense import BaseDefense


class FLTrustDefense(BaseDefense):
    name = "fltrust"
    layers = frozenset({"edge"})

    def __init__(self, params: dict | None = None, seed: int = 42):
        super().__init__(params)
        self.seed = int(seed)
        self.edge = None
        self.stat_idx = None
        self.root = None                # 根客户端（第一次聚合才建，在 random 围栏里）
        self._body_idx = None
        self._rest_idx = None
        self.last = None                # 最近一次聚合的 fltrust_round 结果（测试读）

    @classmethod
    def from_config(cls, config: dict):
        dcfg = ((config or {}).get("defense") or {})
        return cls(dcfg.get("params") or {}, seed=int((config or {}).get("seed", 42)))

    # ── 注入（EdgeServerBase.__init__：生产路径，F-107）──────────────────
    def set_stat_indices(self, stat_idx, label=None):
        self.stat_idx = [int(i) for i in stat_idx]

    def set_edge(self, edge):
        self.edge = edge

    # ── 根客户端 ────────────────────────────────────────────────────────
    def _build(self):
        from client.hier_fedrep import HierFedRepClient
        from models.model_utils import clone_model
        edge = self.edge
        xs, ys = getattr(edge, "clean_x", None), getattr(edge, "clean_y", None)
        if xs is None or ys is None or len(ys) == 0:
            raise ValueError(f"defense.name = fltrust：edge {edge.edge_id} 没有干净集（clean_x / clean_y）。"
                             f"main.py 应在 defense.name = fltrust 时挂上；不静默跳过。")
        base_idx = getattr(edge, "_base_w_idx", None)
        if base_idx is None:
            raise ValueError("defense.name = fltrust 只支持 HierFedRep 边缘（要主干索引 _base_w_idx）")
        mask = [bool(v.trainable) for v in edge.model.weights]
        self._body_idx, self._rest_idx = S.split_indices(base_idx, mask)
        if self.stat_idx is not None and not set(self._rest_idx) <= set(self.stat_idx):
            raise ValueError("fltrust：主干里有既不可训练、又不是 BN 滑动统计量的变量，聚合规则没定义")
        cid = S.ROOT_CLIENT_ID_BASE + int(edge.edge_id)
        model = clone_model(edge.model)
        root = HierFedRepClient(cid, None, model, edge.config, n_samples=int(len(ys)))
        if not root.uses_epoch_pipeline():
            raise ValueError("defense.name = fltrust 需要 data.batch_pipeline = per_epoch")
        root.set_train_source(np.asarray(xs, np.float32), np.asarray(ys).reshape(-1),
                              np.arange(len(ys)))
        self.root = root

    def _root_update(self, ref_weights, g, er):
        """根客户端从 θ 出发训一轮 → (上传权重, 平均 loss)。打印全部吞掉。"""
        edge = self.edge
        ref = [np.array(w, copy=True) for w in ref_weights]
        with contextlib.redirect_stdout(io.StringIO()):
            self.root.set_weights(ref, ref)
            self.root.apply_round_lr(edge._lr_round(g, er))
            up, _, loss, _ = self.root.local_train(g)
        return up, float(loss)

    # ── 聚合 ────────────────────────────────────────────────────────────
    def aggregate(self, client_updates: list, ref_weights: list) -> list:
        edge = self.edge
        if edge is None:
            raise RuntimeError("FLTrustDefense：没有注入 edge（应由 EdgeServerBase.__init__ 注入，F-107）")
        g, er = getattr(edge, "current_round", (None, None))
        R = int(edge.config["federation"].get("edge_rounds", 1) or 1)
        eff = None if g is None else (int(g) - 1) * R + int(er or 1)
        st = random.getstate()
        t0 = time.perf_counter()
        try:
            if self.root is None:                       # clone_model 推进 Python random（F-078）
                self._build()
            root_up, root_loss = self._root_update(ref_weights, int(g or 1), int(er or 1))
        finally:
            random.setstate(st)
        uploads = [[np.asarray(a) for a in u[0]] for u in client_updates]
        res = S.fltrust_round(uploads, ref_weights, root_up, self._body_idx, self._rest_idx)
        elapsed = time.perf_counter() - t0
        self.last_admitted = list(res["admitted"])
        ids = [int(getattr(u, "client_id", j)) for j, u in enumerate(client_updates)]
        row = {"effective_round": eff, "edge_round": er,
               "ids": fmt_list(ids), "ts": fmt_list(res["ts"], digits=6),
               "cos": fmt_list(res["cos"], digits=6), "norm": fmt_list(res["norm"], digits=6),
               "g0_norm": res["g0_norm"], "n_clean": int(self.root.n_samples),
               "root_loss": root_loss, "admitted": len(res["admitted"]),
               "fltrust_s": round(elapsed, 2)}
        print("    " + format_kv("[FLTrust]", row, round_idx=g, edge_id=edge.edge_id, digits=6))
        self.last = res
        return res["weights"]
