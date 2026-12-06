"""
client/bn_forge_mixin.py  —  伪造上传的 BN 统计量的攻击 mixin（`backdoor.bn_forge`，阶段三 BNF，D-144 / N-018）

自适应攻击者：知道边缘按 BN 统计量检测（CCS 聚类、BNGuard 四数、参照过滤 mix_res / kl_all），
投毒训练与生成器照旧，只把**上传**里的 BN moving 统计量换成「看起来良性」的值。档位与纯算术见 `attack/bn_forge.py`。

  - **是 mixin，不是 Client 子类**（陷阱 #1）：main.resolve_client_classes 只在 bn_forge ≠ off 时把它组合在恶意端的
    **最外层**（MRO：BNForge → 攻击 mixin → 防御 mixin → 方法类）→ 它对上传做最后一次变换，其余钩子不受影响。
  - `on_upload` 是**纯函数**：只返回新列表，不碰 `self.model`（FedRep 此时停在 PM 上）、不碰私有快照。
  - 只换统计量（`self._stat_w_idx`，FedRep 私有统计量的索引）；可训练权重逐位不变（守卫 tests/test_bn_forge_tf.py）。
  - clean 档：专用草稿模型（第一次用到才 clone；clone_model 推进 Python random → 整段包 getstate/setstate，F-078），
    洗牌与增强只用 `bn_forge.forge_rng`，不碰客户端的 rng / data_rng，也不碰全局 np.random。
  - 自描述：每次上传一行 `[BNForge]`（client / mode / 前向批数 / 伪造前后统计量的 L2 差）
    → collect_metrics 的 bn_forge_events —— 「伪造真的发生了」的直接证据。
"""

import random
import time

import numpy as np
import tensorflow as tf

from alignment import get_switch
from attack.bn_forge import forge_rng, replace_stats
from data.epoch_pipeline import augment_batch, epoch_index_batches
from utils.kvline import format_kv


class BNForgeMixin:

    def __init__(self, client_id, dataset, model, config, n_samples=None):
        super().__init__(client_id, dataset, model, config, n_samples)
        self._bnf_mode = get_switch(config, "backdoor.bn_forge")
        self._bnf_seed = int((config or {}).get("seed", 42))
        self._bnf_model = None                       # clean 档的草稿模型（第一次用到才建）

    # ── clean 档：用最终上传的权重，在自己的干净图上重放训练模式前向 ─────────────────
    def _bnf_clean_stats(self, weights, stat_idx, round_idx: int):
        if self._train_src is None:
            raise RuntimeError(f"Client {self.client_id}: bn_forge=clean 需要 per_epoch 的数据源（set_train_source）")
        images, _labels, idx = self._train_src
        cfg = self.config
        bs = int(cfg["data"]["batch_size"])
        aug = bool(get_switch(cfg, "data.augment"))
        epochs = int((cfg.get("training") or {}).get("local_epochs", 1))
        rng = forge_rng(self._bnf_seed, self.client_id, round_idx)
        st = random.getstate()
        try:
            if self._bnf_model is None:
                self._bnf_model = tf.keras.models.clone_model(self.model)
            self._bnf_model.set_weights(weights)
            n_batches = 0
            for _ in range(epochs):
                for b in epoch_index_batches(len(idx), bs, rng):
                    x = images[idx[b]]
                    if aug:
                        x = augment_batch(x, rng)
                    self._bnf_model(tf.convert_to_tensor(np.asarray(x, np.float32)), training=True)
                    n_batches += 1
            w = self._bnf_model.get_weights()
            return [np.array(w[i], copy=True) for i in stat_idx], n_batches
        finally:
            random.setstate(st)

    # ── 钩子 ──────────────────────────────────────────────────────────────
    def on_upload(self, upload: list, round_idx: int):
        upload = super().on_upload(upload, round_idx)
        if self._bnf_mode == "off":
            return upload
        stat_idx = list(getattr(self, "_stat_w_idx", []) or [])
        snap = getattr(self, "_stats", None)
        if not stat_idx or snap is None:
            raise RuntimeError(f"Client {self.client_id}: bn_forge={self._bnf_mode} 需要 FedRep 的私有统计量"
                               f"（training.fedrep_bn_stats = private）—— 不许静默不伪造。")
        t0 = time.perf_counter()
        start = replace_stats(upload, stat_idx, snap)            # 两档都从私有快照起步
        if self._bnf_mode == "snap":
            forged, n_batches = start, 0
        else:
            stats, n_batches = self._bnf_clean_stats(start, stat_idx, round_idx)
            forged = replace_stats(upload, stat_idx, stats)
        d = float(np.sqrt(sum(float(np.sum((np.asarray(forged[i], np.float64)
                                           - np.asarray(upload[i], np.float64)) ** 2)) for i in stat_idx)))
        print(format_kv("[BNForge]", {
            "client": int(self.client_id),
            "mode": self._bnf_mode,
            "n_batches": int(n_batches),
            "d_stats": d,
            "t": time.perf_counter() - t0,
        }, round_idx=round_idx, digits=6))
        return forged
