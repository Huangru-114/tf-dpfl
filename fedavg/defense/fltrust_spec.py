"""
defense/fltrust_spec.py  —  边缘层 FLTrust 的算术（D-152；Cao et al., NDSS'21）。纯 numpy，不 import TF。

一次边缘聚合（本 edge 轮的上传 u₁…u_m，下发权重 θ）：
  · 主干可训练权重的增量 gᵢ = uᵢ[body] − θ[body]，参照增量 g₀ = 根客户端（边缘干净集）训练后的主干 − θ[body]；
  · 信任分 TSᵢ = ReLU(cos(gᵢ, g₀))；‖gᵢ‖ = 0 或 ‖g₀‖ = 0 → TSᵢ = 0（方向无定义，不给信任）；
  · 主干可训练权重 = θ + Σ TSᵢ · gᵢ · ‖g₀‖/‖gᵢ‖ / Σ TSᵢ；
  · 其余主干位置（BN 滑动统计量）= Σ TSᵢ · uᵢ / Σ TSᵢ（统计量不是增量，不做幅度归一）；
  · 不在主干里的位置（私有头）原样返回 θ（HierFedRep 只取主干索引，头的值本来就弃用）；
  · Σ TSᵢ = 0 → 返回 θ 的副本（边缘模型本轮不变）。
"""
from __future__ import annotations

import math

import numpy as np

ROOT_CLIENT_ID_BASE = 1_000_000        # 根客户端的 client_id = BASE + edge_id（只用于给它的 RNG 播种；不出现在日志的 [Client …] 行里）
FLTRUST_FIELDS = ("effective_round", "edge_round", "ids", "ts", "cos", "norm", "g0_norm",
                  "n_clean", "root_loss", "admitted", "fltrust_s")


def flat(ws, idx) -> np.ndarray:
    """按 idx 取出若干层、展平拼接成 float64 向量。"""
    if not idx:
        return np.zeros(0, np.float64)
    return np.concatenate([np.asarray(ws[i], np.float64).reshape(-1) for i in idx])


def split_indices(base_idx, trainable_mask) -> tuple[list, list]:
    """主干索引分成（可训练，其余）。trainable_mask[i] = get_weights() 第 i 个变量是否可训练。"""
    body = [int(i) for i in base_idx if trainable_mask[int(i)]]
    rest = [int(i) for i in base_idx if not trainable_mask[int(i)]]
    return body, rest


def trust_scores(deltas, g0) -> tuple[list, list, list, float]:
    """(TS, cos, ‖gᵢ‖, ‖g₀‖)。cos 在任一范数为 0 时记 None、TS 记 0。"""
    g0 = np.asarray(g0, np.float64)
    n0 = float(np.linalg.norm(g0))
    ts, cs, ns = [], [], []
    for d in deltas:
        d = np.asarray(d, np.float64)
        n = float(np.linalg.norm(d))
        ns.append(n)
        if n == 0.0 or n0 == 0.0:
            cs.append(None)
            ts.append(0.0)
            continue
        c = float(np.dot(d, g0) / (n * n0))
        c = max(-1.0, min(1.0, c))
        cs.append(c)
        ts.append(max(0.0, c))
    return ts, cs, ns, n0


def aggregate(uploads, ref, body_idx, rest_idx, ts, norms, g0_norm) -> list:
    """按上面的规则合成完整权重列表（与 ref 同形、同 dtype）。"""
    out = [np.array(w, copy=True) for w in ref]
    tot = math.fsum(ts)
    if tot <= 0.0:
        return out
    for j in body_idx:
        r = np.asarray(ref[j], np.float64)
        acc = np.zeros_like(r)
        for u, t, n in zip(uploads, ts, norms):
            if t > 0.0:
                acc += (t * g0_norm / n) * (np.asarray(u[j], np.float64) - r)
        out[j] = (r + acc / tot).astype(np.asarray(ref[j]).dtype)
    for j in rest_idx:
        acc = np.zeros_like(np.asarray(ref[j], np.float64))
        for u, t in zip(uploads, ts):
            if t > 0.0:
                acc += t * np.asarray(u[j], np.float64)
        out[j] = (acc / tot).astype(np.asarray(ref[j]).dtype)
    return out


def fltrust_round(uploads, ref, root_upload, body_idx, rest_idx) -> dict:
    """一次边缘聚合的全部量：{weights, ts, cos, norm, g0_norm, admitted}。admitted = TS > 0 的位置。"""
    r = flat(ref, body_idx)
    g0 = flat(root_upload, body_idx) - r
    deltas = [flat(u, body_idx) - r for u in uploads]
    ts, cs, ns, n0 = trust_scores(deltas, g0)
    w = aggregate(uploads, ref, body_idx, rest_idx, ts, ns, n0)
    return {"weights": w, "ts": ts, "cos": cs, "norm": ns, "g0_norm": n0,
            "admitted": [i for i, t in enumerate(ts) if t > 0.0]}
