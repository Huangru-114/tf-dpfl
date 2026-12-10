"""
utils/checksum.py  —  权重的短哈希（AUDIT A15 / D-028 的验收：`[Checksum]` 行）

每个云轮聚合后打一行 `[Checksum] Round N | global=<sha256 前 12 位>`。
同 seed 两次 run 的前 5 轮逐轮相同，才算 `enable_op_determinism()` 真的生效
（F-002：P1 同 seed 重跑第 1 轮即分叉，来源没有证据）。

纯 numpy + hashlib，不 import TF。
"""

import hashlib

import numpy as np


def weights_checksum(weights, n: int = 12) -> str:
    """权重列表（numpy 数组）→ sha256 十六进制前 n 位。形状与 dtype 也进哈希。"""
    h = hashlib.sha256()
    for w in weights:
        a = np.ascontiguousarray(np.asarray(w))
        h.update(str(a.shape).encode())
        h.update(str(a.dtype).encode())
        h.update(a.tobytes())
    return h.hexdigest()[:n]


def weights_checksum_excluding(weights, skip_idx, n: int = 12) -> str:
    """同 weights_checksum，但跳过 skip_idx 处的数组（BNF / D-144 的 [ChecksumW]：去掉 BN moving 统计量）。
    伪造上传的统计量一定改 [Checksum]；这个哈希只在伪造值经「首次接收」进了训练时才变（F-142）。"""
    skip = {int(i) for i in skip_idx}
    return weights_checksum([w for i, w in enumerate(weights) if i not in skip], n=n)
