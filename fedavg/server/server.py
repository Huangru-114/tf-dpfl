"""
server.py  –  层级 FL Cloud 服务器
支持所有 FL 方法的全局层聚合，通过 config 统一切换。

全局聚合策略
─────────────
  fedavg / fedprox / pfedme / perfedavg / scaffold
      → 标准样本加权 FedAvg（差异在 edge 层及以下）
  feddyn
      → FedDyn 去偏聚合（维护 h_g，unweighted mean + h_g 校正）
  scaffold + scaffold_cloud: true
      → SCAFFOLD 在 cloud 层也做控制变量聚合（维护 c_g）
"""

import random

import numpy as np
import tensorflow as tf
import time

from models.model_utils   import get_model_bytes, clone_model
from alignment            import get_switch
from utils.pm             import compose_pm
from utils.kvline         import format_kv
from utils                import tier_split
from models.cnn           import get_base_head_indices, get_bn_stat_indices
from utils.checksum       import weights_checksum, weights_checksum_excluding
from .participation       import edge_schedule_order
from .                    import eval_grid
from .update_geometry     import UpdateGeometry
from .update_ck           import UpdateCk
from aggregation.fedavg   import aggregate
from server.stopping     import StoppingRule, ASR_KEYS
from aggregation.feddyn   import feddyn_aggregate,   init_h
from aggregation.scaffold import scaffold_aggregate, init_cv
from .robust_aggregation  import RobustAggregationMixin


def gpu_mem_line(round_idx: int):
    """`[GPUMem] Round N | peak_mib=… | current_mib=…`；没有 GPU → None（不打这一行）。

    一卡多跑按它定 K（DECISIONS D-052）：`get_memory_info` 报的是 TF 分配器**实际占用**的峰值，
    不是 nvidia-smi 的 memory.used —— 开了 TF_FORCE_GPU_ALLOW_GROWTH 后分配器按块预留，
    整卡 memory.used 会大于 run 真正需要的量，拿它推 K 不可靠。峰值是进程启动以来的累计值。
    只写日志，不碰训练。
    """
    if not tf.config.list_physical_devices("GPU"):
        return None
    try:
        info = tf.config.experimental.get_memory_info("GPU:0")
    except (ValueError, RuntimeError):
        return None
    mib = 1024.0 * 1024.0
    return format_kv("[GPUMem]", {"peak_mib": round(info["peak"] / mib, 1),
                                  "current_mib": round(info["current"] / mib, 1)},
                     round_idx=round_idx, digits=1)


# S6a ④：轻评估 / 云聚合后评估点上多打的细节字段（从同一次触发前向取；没有干净前向 → 没有 yt_clean）
LIGHT_DETAIL_FIELDS = ("margin_p10", "margin_p50", "margin_p90",
                       "benign_asr_p90", "benign_asr_gt50", "flip_other")
LIGHT_DETAIL_EDGE_FIELDS = ("margin_p50", "benign_asr_p90")


class CloudServer(RobustAggregationMixin):
    def __init__(self, global_model: tf.keras.Model,
                 edge_servers: list,
                 test_dataset: tf.data.Dataset,
                 config: dict):
        self.global_model = global_model
        self.edge_servers = edge_servers
        self.test_dataset = test_dataset
        self.config       = config
        self.loss_fn      = tf.keras.losses.SparseCategoricalCrossentropy()

        # ── cloud 层防御（接口，默认关）─────────────────────────────────
        # defense.layers 缺省为 ["edge"] → 这里拿到 None → robust_mean 回退
        # aggregation.fedavg.aggregate，与改动前的 _aggregate_global 逐元素相同。
        # 守卫：tests/test_cloud_aggregate_default.py
        self._init_defense(config, layer="cloud")

        self.model_bytes      = get_model_bytes(global_model)
        self.total_comm_bytes = 0

        # ── 3-E 三层个性化（S8 / D-057）：edge 段不上云 ─────────────────────
        #   k = federation.edge_shared_blocks；k = 0 → 空列表，aggregate_edges 一字不变。
        #   [设定6] 在这里（真正算出索引的地方）打印，而不是在 config_validate 回显配置。
        _k = tier_split.edge_shared_blocks(config)
        self._edge_seg_idx = (
            get_base_head_indices(global_model, int(config["data"]["num_classes"]), _k)
            ["edge_weight_indices"] if _k else [])
        print(format_kv("[设定6]", tier_split.describe(_k, self._edge_seg_idx,
                                                       global_model.get_weights())))

        # ── FedDyn 全局校正状态 h_g ────────────────────────────────────
        # 把 edge server 视为"客户端"，做同级的 FedDyn 去偏校正。
        # h_g ← h_g − (α_g/E)·Σ_{e∈active}(θ_e^new − θ_g^prev)
        # θ_g^new = mean(θ_e^new) − (1/α_g)·h_g
        self.h_g = None   # List[np.ndarray]，懒惰初始化

        # ── SCAFFOLD 全局控制变量 c_g（可选）───────────────────────────
        # 仅当 config["training"]["scaffold_cloud"] == True 时使用。
        # c_g ← c_g + (1/E)·Σ_{e∈active} Δc_e
        # 此时 EdgeServer 需上传其 c_delta（待扩展）。
        self.c_g = None   # List[np.ndarray]，懒惰初始化

        print(f"[CloudServer] {len(edge_servers)} edges | "
              f"model: {self.model_bytes / 1024 / 1024:.2f} MB")

        # ── 自适应轮数（地板 + 按需延长；缺省关闭 → 行为与改动前逐字相同）───
        #   固定轮数下跨拓扑比较其实是在比「谁离收敛更近」——n_edges 影响收敛速度，
        #   而它正是 Experiment 3 的自变量。见 server/stopping.py 的模块 docstring。
        _fed = config.get("federation", {}) or {}
        self.stopper = StoppingRule(config.get("stopping"),
                                    edge_rounds=int(_fed.get("edge_rounds", 1) or 1),
                                    n_rounds=int(_fed.get("n_rounds", 0) or 0))

        # ── 统一评估网格（S5 / D-055 / D-084；规则在 server/eval_grid.py）──────────────
        #   None（缺省）= 旧行为：下面每一处网格分支都不进入。G = 有效轮网格：全量评估在网格上的
        #   云轮末（两个 eval_interval 由 config_validate 核对 = lcm(G,R)/R），其余网格点在 edge 轮
        #   之间做轻评估（_light_eval）；停止判据横轴 = eff / G；GM 只在全量点算。
        self.eval_grid = eval_grid.grid_size(config)
        if (self.eval_grid and int(_fed.get("edge_rounds", 1) or 1) > 1
                and get_switch(config, "federation.edge_schedule") != "interleaved"):
            raise ValueError("evaluation.eval_grid 要求 federation.edge_schedule = interleaved"
                             "（顺序调度下没有「所有 edge 都跑完第 er 个 edge 轮」的时刻）")

        # ── S6a ①：逐更新几何记录（evaluation.update_geometry；只读，缺省关）────────────
        self._geo = None
        if get_switch(config, "evaluation.update_geometry"):
            self._geo = UpdateGeometry(
                (), int(get_switch(config, "evaluation.update_sketch_dim")),
                stat_idx=get_bn_stat_indices(global_model))     # S6b：拆「权重 / BN 统计量」（D-087）
            for _e in edge_servers:
                _e.update_observer = self._geo
        # ── S6b：在线 c_k（evaluation.update_ck；只读，缺省关）──────────────────────────
        self._ck = None
        if get_switch(config, "evaluation.update_ck"):
            self._ck = UpdateCk(config, global_model, stat_idx=get_bn_stat_indices(global_model),
                                malicious_fn=lambda: self._malicious_now())
            for _e in edge_servers:
                _e.score_observer = self._ck
        self.post_agg_eval = bool(get_switch(config, "evaluation.post_agg_eval"))
        # ── 阶段三 SA1：edge 上传前加固（defense.edge_harden；缺省关 → 下面的上传路径一字不变）──────
        self._harden = None
        if get_switch(config, "defense.edge_harden"):
            from hardening.online import OnlineHardener
            self._harden = OnlineHardener(config, global_model)

        # ── 评估用的 PM（A28 / D-033，开关 evaluation.pm_model）──────────────
        #   stale（旧）：client.model；fresh：[当前 edge body, 自己的私有部分]。
        #   pm_acc 与 ASR（BackdoorCloudServer）都经 self.main_pm(c) 取模型 → 同一个 PM。
        self.pm_kind = get_switch(config, "evaluation.pm_model")
        # 评估降频（D-054）：陈旧 pm_acc 每 stale_pm_every 个评估点算一次。_eval_seq = 当前评估点
        # 的序号（从 0 起，首点必算）；BackdoorCloudServer 的陈旧 ASR 读同一个序号
        # → 两个陈旧列落在同一批点上（config_validate 核对两个 eval_interval 相等）。
        self.stale_pm_every = int(get_switch(config, "evaluation.stale_pm_every"))
        self._eval_seq = -1
        self._edge_by_id = {int(e.edge_id): e for e in edge_servers}
        self._pm_scratch = {}          # 组装 fresh-PM 用的草稿模型（受害者 / 攻击者各一个）
        self._edge_w_cache = None      # 一次评估内 edge 权重不变，缓存一份

        self.history = {
            "round": [], "global_loss": [], "global_acc": [],
            "avg_edge_loss": [], "round_time": [],
            "avg_client_time": [], "comm_bytes_round": [], "comm_bytes_total": [],
        }

    # ══════════════════════════════════════════════════════════════════════
    # 初始化辅助
    # ══════════════════════════════════════════════════════════════════════

    def _init_h_g(self):
        if self.h_g is None:
            self.h_g = init_h(self.global_model.get_weights())

    def _init_c_g(self):
        if self.c_g is None:
            self.c_g = init_cv(self.global_model.get_weights())

    # ══════════════════════════════════════════════════════════════════════
    # 广播
    # ══════════════════════════════════════════════════════════════════════

    def broadcast_to_edges(self, selected_edges: list = None):
        """广播全局权重给所有（或选定的）Edge Server。"""
        if selected_edges is None:
            selected_edges = self.edge_servers
        gw = self.global_model.get_weights()
        for edge in selected_edges:
            edge.set_weights(gw)
            edge.set_global_ref(gw)

    # ══════════════════════════════════════════════════════════════════════
    # 全局聚合
    # ══════════════════════════════════════════════════════════════════════

    def _aggregate_global(self, edge_updates: list,
                          prev_global_weights: list) -> list:
        """
        在 Cloud 层聚合 edge 模型。

        FedDyn 路径
        ────────────
        α_g 可单独配置（alpha_feddyn_global），默认回退到 alpha_feddyn。
        通常 α_g > α_client（跨 cluster 异质性更高）。

        SCAFFOLD 全局路径（scaffold_cloud: true）
        ─────────────────────────────────────────
        Edge 上传的 c_delta 尚未在当前接口中传递，
        可扩展 edge.run() 返回值以支持。此处预留框架。

        其他方法
        ─────────
        样本加权 FedAvg（标准）。

        **当前实际行为**：下面三个分支全部被注释掉，函数体只剩最后一行
        `return self.aggregate_edges(...)` —— 也就是说不管 drift_correction 是什么，
        cloud 层永远是朴素样本加权 FedAvg。config 里的 `beta_hier`（Hier-pFedMe 式 9
        的 β）、`alpha_feddyn_global` 都是**死配置，读都没读**。
        本会话只把聚合入口收敛到 aggregate_edges（留接口），不改这个行为。
        """
        method = self.config["training"].get("drift_correction", "fedavg")

        # if method == "feddyn":
        #     self._init_h_g()
        #     alpha_g = self.config["training"].get(
        #         "alpha_feddyn_global",
        #         self.config["training"].get("alpha_feddyn", 0.01),
        #     )
        #     return feddyn_aggregate(
        #         h_state        = self.h_g,
        #         active_weights = [w for w, *_ in edge_updates],
        #         prev_anchor    = prev_global_weights,
        #         alpha          = alpha_g,
        #         total_n        = len(self.edge_servers),   # ← 全部 edge
        #     )

        # if method == "hierpfedme":
        #     # 式 (9)：W^{t+1} = (1−β)·W^t + β·(1/N)·Σ W_n^{t,I}
        #     # edge_updates 中每个 w 是 W_n^{t,I}（EdgeServer.run 已正确上传）
        #     # β=1 时退化为标准 FedAvg，与论文默认设置一致
        #     print("  [Cloud] Using Hier-pFedMe global aggregation (式 9).")
        #     beta           = self.config["training"].get("beta_hier", 1.0)
        #     active_weights = [w for w, *_ in edge_updates]
        #     mean_w = [
        #         np.mean([aw[j] for aw in active_weights], axis=0)
        #         for j in range(len(active_weights[0]))
        #     ]
        #     return [
        #         (1.0 - beta) * pw + beta * mw
        #         for pw, mw in zip(prev_global_weights, mean_w)
        #     ]

        # elif method == "scaffold" and self.config["training"].get("scaffold_cloud", False):
        #     # ── 预留：Cloud 层 SCAFFOLD（需 edge 上传 c_delta）────────────
        #     # 当前 edge.run() 不返回 c_delta；扩展后取消注释：
        #     #   self._init_c_g()
        #     #   c_deltas = [ed.get("c_delta") for ed in edge_aux if ed.get("c_delta")]
        #     #   return scaffold_aggregate(self.c_g, active_weights, c_deltas, len(self.edge_servers))
        #     # 暂时退化为 FedAvg（等价于 SCAFFOLD 仅在 edge 层生效）
        #     return aggregate(edge_updates)

        # else:
            # fedavg / fedprox / pfedme / perfedavg / scaffold(无cloud级) → FedAvg
        return self.aggregate_edges(edge_updates, prev_global_weights)

    # ══════════════════════════════════════════════════════════════════════
    # cloud 层聚合入口（防御轴的 cloud 侧接口）
    # ══════════════════════════════════════════════════════════════════════

    def aggregate_edges(self, edge_updates: list,
                        prev_global_weights: list) -> list:
        """
        把各 edge 上传的模型聚合成新的全局模型。

        `defense.layers` 不含 "cloud" 时（默认），`self.defense is None`，
        `robust_mean` 回退 `aggregation.fedavg.aggregate` —— 与改动前的
        `return aggregate(edge_updates)` **逐元素相同**。
        配了 `layers: [edge, cloud]` 就会在这里也跑一遍鲁棒聚合，
        参考点是广播前的全局模型快照 prev_global_weights。

        注意：edge 上传物不带 client_id（它们是 edge 级的 4-元组），
        所以 cloud 层的防御拿不到客户端身份，`record_decision` 会把
        last_admitted_ids 记成 edge 的位置索引。真要在 cloud 层做客户端级
        TPR/FPR 统计，需要 edge 往上透传身份 —— 本会话不做。

        3-E（S8 / D-057）：edge_shared_blocks > 0 时 edge 段**不上云** —— 聚合结果里那一段
        换回聚合前的值，于是全局模型的 edge 段永远是初值（用户拍板 Q4：不聚合，而不是「平均但不下发」）。
        全局模型因此不完整：G6 不读 GM 精度与 global 层 ASR。cloud 层防御会看到 edge 段坐标，
        config_validate 拒绝 k > 0 与 cloud 层防御同开。
        """
        new_w = self.robust_mean(edge_updates, prev_global_weights)
        edge_idx = getattr(self, "_edge_seg_idx", None)
        if edge_idx:
            new_w = tier_split.keep_segment(new_w, prev_global_weights, edge_idx)
        return new_w

    def _default_ref_weights(self) -> list:
        """本层聚合前的模型权重（广播点）= 当前全局模型权重。"""
        return self.global_model.get_weights()

    def _defense_label(self) -> str:
        return "cloud"

    # ══════════════════════════════════════════════════════════════════════
    # 主训练流程
    # ══════════════════════════════════════════════════════════════════════

    def collect_and_aggregate(self, round_idx: int,
                               prev_global_weights: list):
        """
        触发各 edge 执行内部聚合，收集 edge 模型，做全局聚合。

        Args:
            round_idx           : 当前全局轮次
            prev_global_weights : 广播前的全局模型快照（FedDyn anchor）
        """
        edge_updates, comm_ce = [], 0
        if get_switch(self.config, "federation.edge_schedule") == "interleaved":
            # D01 / D-036：外层 edge 轮、内层 edge（HierFAVG hierfavg.py:299-325）。
            # 各 edge 的 rng、配额、上传与顺序调度完全相同，只改先后次序（F-038）。
            R = int(self.config["federation"]["edge_rounds"])
            by_id = {int(e.edge_id): e for e in self.edge_servers}
            losses = {eid: [] for eid in by_id}
            times = {eid: [] for eid in by_id}
            # S5：轻评估点 = 本云轮里 eff % G == 0 且 er < R 的 edge 轮；不开网格 → 空，一字不变
            ids = list(by_id)
            light = (eval_grid.light_edge_rounds(self.eval_grid, R, round_idx)
                     if getattr(self, "eval_grid", None) else ())
            for eid, er in edge_schedule_order(R, ids, "interleaved"):
                loss, t = by_id[eid].run_edge_round(round_idx, er)
                losses[eid].append(loss)
                times[eid].append(t)
                if eid == ids[-1] and self._geo is not None:     # S6a ①：这个 edge 轮的几何（只读）
                    self._geo.malicious_ids = self._malicious_now()
                    for _ln in self._geo.flush(round_idx, er):
                        print(_ln)
                if er in light and eid == ids[-1]:        # 第 er 个 edge 轮在所有 edge 上都跑完了
                    self._light_eval(round_idx, er, (round_idx - 1) * R + er)
            if self._geo is not None:                       # S6a ①：本云轮的草图落盘（子类实现）
                _arr = self._geo.take_round_arrays()
                if _arr is not None:
                    self._write_geo_dump(round_idx, _arr)
            raw = []
            for edge in self.edge_servers:
                eid = int(edge.edge_id)
                w, n, loss, t, comm = edge.cloud_upload(losses[eid], times[eid])
                if self._harden is not None:               # SA1（D-108）：上传前加固
                    raw.append((w, n, loss, t))
                    w, info = self._harden.harden_upload(edge, w, round_idx)
                    print(format_kv("[Harden]", {
                        "round": round_idx, "edge": eid, "cfg": self._harden.cfg_id,
                        "steps": info.get("steps"), "diverged_at": info.get("diverged_at"),
                        "loss_first": info.get("loss_first"), "loss_last": info.get("loss_last"),
                        "probe_acc": info.get("probe_acc"), "ref_acc": info.get("ref_acc"),
                        "lr": info.get("lr"), "dw_body_absmax": info.get("dw_body_absmax"),
                        "seconds": info.get("seconds_total")}))
                edge_updates.append((w, n, loss, t))
                comm_ce += comm
            if self._harden is not None:                   # P1 的闸：没洗过的上传物聚合后的短哈希
                print(format_kv("[HardenAgg]", {"round": round_idx,
                                                "unhardened": weights_checksum(aggregate(raw))}))
        else:
            for edge in self.edge_servers:
                w, n, loss, t, comm = edge.run(round_idx)
                edge_updates.append((w, n, loss, t))
                comm_ce += comm

        new_w = self._aggregate_global(edge_updates, prev_global_weights)
        self.global_model.set_weights(new_w)

        total_n  = sum(n for _, n, *_ in edge_updates)
        avg_loss = sum(l * n / total_n for _, n, l, _ in edge_updates)
        # edge_updates: (w, n, loss, time) → 最后一个是 time
        avg_t    = float(np.mean([eu[3] for eu in edge_updates]))
        return float(avg_loss), avg_t, comm_ce

    def evaluate_global(self):
        """在全局测试集上评估全局模型。"""
        tl = tc = tn = 0
        for images, labels in self.test_dataset:
            pred  = self.global_model(images, training=False)
            tl   += self.loss_fn(labels, pred).numpy() * images.shape[0]
            tc   += np.sum(np.argmax(pred.numpy(), 1) == labels.numpy())
            tn   += images.shape[0]
        return tl / tn, tc / tn

    def run_round(self, round_idx: int):
        """
        一轮完整通信：

        Phase 0  快照全局 anchor（必须在 broadcast 前）
        Phase 1  广播 → Edge 内部聚合（含 client 训练）
        Phase 2  全局聚合（FedDyn/FedAvg/…）
        Phase 3  评估
        """
        t0 = time.time()
        self._edge_w_cache = None      # 上一轮评估缓存的 edge 权重作废（A28）

        # ── Phase 0：anchor 快照 ──────────────────────────────────────────
        # 必须在 broadcast_to_edges() 之前完成深拷贝。
        prev_gw = [w.copy() for w in self.global_model.get_weights()]

        print(f"\n[Round {round_idx:>3}] Broadcasting to {len(self.edge_servers)} edges...")
        self.broadcast_to_edges()
        self._on_round_broadcast(round_idx)

        # ── Phase 1+2：edge 聚合 + 全局聚合 ──────────────────────────────
        avg_edge_loss, avg_ct, comm_ce = self.collect_and_aggregate(round_idx, prev_gw)

        # A15 的验收行：本轮聚合后的全局权重短哈希（同 seed 两次 run 应逐轮相同）
        print(f"[Checksum] Round {round_idx} | "
              f"global={weights_checksum(self.global_model.get_weights())}")
        # BNF（D-144）：同一份全局权重去掉 BN moving 统计量后的哈希。伪造上传的统计量（backdoor.bn_forge）
        # 一定改上一行；这一行只在伪造值经「首次接收」进了训练时才变（F-142）—— 两行一起看才分得清。只多打一行。
        print(f"[ChecksumW] Round {round_idx} | "
              f"global={weights_checksum_excluding(self.global_model.get_weights(), get_bn_stat_indices(self.global_model))}")

        # ── Phase 3：评估 ────────────────────────────────────────────────
        # 分项计时 → [TimingAcc]（D-054：降频省下多少要量得出来；GM / EM 的单价也是 S5 的依据）
        eval_interval = int(self.config.get("evaluation", {}).get("eval_interval", 10))
        n_rounds      = int(self.config["federation"]["n_rounds"])
        do_pm_eval    = (round_idx % eval_interval == 0) or (round_idx == n_rounds)
        # S5：开了网格，GM / EM 只在全量点（网格上的云轮末）算；不开 → 每轮都算（旧行为）
        gm_em_due = (getattr(self, "eval_grid", None) is None) or do_pm_eval

        global_loss = global_acc = t_gm = None
        if gm_em_due:
            _t = time.perf_counter()
            global_loss, global_acc = self.evaluate_global()
            t_gm = time.perf_counter() - _t

        # Edge model：每轮都测（网格下只在全量点），使用 per-edge 测试集（若已设置），按样本数加权。
        # 不评的轮：每个 edge 记 None、样本数照记 → [Acc] 行照打（em_acc=n/a），不会整条消失。
        _t = time.perf_counter()
        em_losses, em_accs, em_ns = [], [], []
        for edge in self.edge_servers:
            if not gm_em_due:
                em_losses.append(None)
                em_accs.append(None)
                em_ns.append(edge.n_samples)
                continue
            e_loss, e_acc = edge.evaluate_on(fallback_dataset=self.test_dataset)
            em_losses.append(e_loss)
            em_accs.append(e_acc)
            em_ns.append(edge.n_samples)
        total_em_n  = sum(em_ns)
        avg_em_acc = avg_em_loss = t_em = None
        if gm_em_due:
            avg_em_acc  = float(sum(a * n / total_em_n for a, n in zip(em_accs, em_ns)))
            avg_em_loss = float(sum(l * n / total_em_n for l, n in zip(em_losses, em_ns)))
            t_em = time.perf_counter() - _t

        # Personalized model：每 eval_interval 轮测一次，按样本数加权
        avg_pm_acc = avg_pm_loss = None
        t_pm = t_pm_stale = None
        # 逐 edge 的 PM 精度：edge_id -> (该 edge 内按样本加权的 pm_acc, 客户端数)。
        # 只是**顺带分组**，下面的全局聚合一字未改（pm_accs/pm_ns 的追加顺序不变）。
        per_edge_pm = {}
        stale_accs, stale_ns = [], []
        if do_pm_eval:
            self._eval_seq = getattr(self, "_eval_seq", -1) + 1
            do_stale_pm = (self.pm_kind == "fresh"
                           and self._side_due(getattr(self, "stale_pm_every", 1)))
            _t_pm = time.perf_counter()
            t_pm_stale = 0.0 if do_stale_pm else None
            if self.pm_kind == "fresh":
                self.begin_pm_eval()
            pm_losses, pm_accs, pm_ns = [], [], []
            for edge in self.edge_servers:
                e_accs, e_ns = [], []
                for client in edge.clients:
                    # A28：主口径的 PM（stale 时就是 client.model，与改动前逐字相同）
                    c_loss, c_acc = client.evaluate_on(
                        fallback_dataset=self.test_dataset,
                        model=self.main_pm(client),
                    )
                    if do_stale_pm:                    # 副列：陈旧 PM（P1 口径，D-029 的门槛读它）
                        _ts = time.perf_counter()
                        _, s_acc = client.evaluate_on(
                            fallback_dataset=self.test_dataset, model=client.model,
                            verbose=False)
                        stale_accs.append(s_acc)
                        stale_ns.append(client.n_samples)
                        t_pm_stale += time.perf_counter() - _ts
                    pm_losses.append(c_loss)
                    pm_accs.append(c_acc)
                    pm_ns.append(client.n_samples)
                    e_accs.append(c_acc)
                    e_ns.append(client.n_samples)
                e_tot = sum(e_ns)
                per_edge_pm[edge.edge_id] = (
                    float(sum(a * n / e_tot for a, n in zip(e_accs, e_ns))) if e_tot else None,
                    len(edge.clients))
            total_pm_n  = sum(pm_ns)
            avg_pm_acc  = float(sum(a * n / total_pm_n for a, n in zip(pm_accs, pm_ns)))
            avg_pm_loss = float(sum(l * n / total_pm_n for l, n in zip(pm_losses, pm_ns)))
            t_pm = time.perf_counter() - _t_pm - (t_pm_stale or 0.0)

        comm_ce_total   = 2 * self.model_bytes * len(self.edge_servers)
        comm_round      = comm_ce_total + comm_ce
        self.total_comm_bytes += comm_round
        elapsed = time.time() - t0

        metrics = {
            "round":            round_idx,
            "edge_rounds":      self.config["federation"]["edge_rounds"],
            "local_epochs":     self.config["training"]["local_epochs"],
            "global_loss":      global_loss,
            "global_acc":       global_acc,
            "avg_edge_loss":    avg_edge_loss,
            "round_time":       elapsed,
            "avg_client_time":  avg_ct,
            "comm_bytes_round": comm_round,
            "comm_bytes_total": self.total_comm_bytes,
            "comm_mb_round":    comm_round          / 1024 / 1024,
            "comm_mb_total":    self.total_comm_bytes / 1024 / 1024,
            "comm_mb_cloud_edge":  comm_ce_total / 1024 / 1024,
            "comm_mb_client_edge": comm_ce       / 1024 / 1024,
            "em_acc":  avg_em_acc,
            "em_loss": avg_em_loss,
            "pm_acc":  avg_pm_acc,
            "pm_loss": avg_pm_loss,
        }
        if getattr(self, "eval_grid", None) is not None:
            metrics["full_eval"] = bool(do_pm_eval)       # S5：run() 只在全量点做停止决定
        
        for k, v in metrics.items():
            if k in self.history:
                self.history[k].append(v)

        if stale_ns:
            _tot = sum(stale_ns)
            metrics["pm_acc_stale"] = float(sum(a * n / _tot for a, n in zip(stale_accs, stale_ns)))
            # 独立的 key=value 行（不扩 [Cloud] 的正则）：陈旧 PM 的 pm_acc，按样本加权。
            print(format_kv("[Stale]", {"pm_acc": metrics["pm_acc_stale"]}, round_idx=round_idx))

        pm_str = (f" PM={avg_pm_acc:.4f}" if avg_pm_acc is not None else "")
        if global_acc is not None:
            print(f"  [Cloud] GM={global_acc:.4f} | EM={avg_em_acc:.4f}{pm_str} | "
                f"loss={global_loss:.4f} | time={elapsed:.1f}s | "
                f"comm={comm_round/1024/1024:.1f}MB "
                f"(total={self.total_comm_bytes/1024/1024:.0f}MB)")
        else:                                  # S5：网格下的非全量轮（GM / EM 不评）
            print(f"  [Cloud] GM=n/a | EM=n/a{pm_str} | "
                f"loss=n/a | time={elapsed:.1f}s | "
                f"comm={comm_round/1024/1024:.1f}MB "
                f"(total={self.total_comm_bytes/1024/1024:.0f}MB)")
        # 独立的 key=value 行，不动 [Cloud]（全或无的正则）。没评的项是 n/a，不是 0。
        print(format_kv("[TimingAcc]", {
            "gm": None if t_gm is None else round(t_gm, 2),
            "em": None if t_em is None else round(t_em, 2),
            "pm": None if t_pm is None else round(t_pm, 2),
            "pm_stale": None if t_pm_stale is None else round(t_pm_stale, 2),
        }, round_idx=round_idx, digits=2))

        # ── 逐 edge 精度面板 ────────────────────────────────────────────────
        #   em_accs / per_edge_pm 上面**已经算出来了**，此前算完就丢，只留一个按样本
        #   加权的均值 —— 于是「被污染的那个 edge 精度掉了多少」在 metrics.json 里
        #   根本问不了（后门的干净精度代价是逐 edge 的，均值会把它摊平）。
        #   格式对齐 backdoor_server 的 `[Backdoor] Round N | edge0 | …`。
        #   未到 PM 评估轮时打 `n/a` 而**不是 0**（0 会被读成「精度归零」，陷阱 #13）。
        #   数值锚点：逐 edge 值按 n_samples 加权回去 == 上面的 avg_em_acc / avg_pm_acc，
        #   tests/test_per_edge_acc.py 断言了这一条。
        def _f4(v):
            return "n/a" if v is None else f"{v:.4f}"

        for edge, e_acc, e_n in zip(self.edge_servers, em_accs, em_ns):
            pm_a, pm_c = per_edge_pm.get(edge.edge_id, (None, len(edge.clients)))
            print(f"[Acc] Round {round_idx} | edge{edge.edge_id} | "
                  f"em_acc={_f4(e_acc)} | pm_acc={_f4(pm_a)} | "
                  f"n_clients={pm_c} | n_samples={e_n}")
        return metrics

    # ══════════════════════════════════════════════════════════════════════
    # 评估用的个性化模型（A28 / D-033）
    # ══════════════════════════════════════════════════════════════════════

    def begin_pm_eval(self):
        """一次评估开始：缓存各 edge 当前权重（评估期间 edge 模型不变）。"""
        self._edge_w_cache = {eid: e.model.get_weights() for eid, e in self._edge_by_id.items()}

    def edge_of(self, client):
        return self._edge_by_id[int(getattr(client, "assigned_edge"))]

    def pm_model(self, client, kind: str, slot: str = "victim"):
        """
        客户端的个性化模型。

        kind="stale" → client.model（上次参与时的状态，P1 口径）
        kind="fresh" → [所在 edge 的当前权重, client.private_state()]，装进草稿模型 `slot`。
                       没有私有部分（FedAvg、或还没参加过训练的 FedRep 端）→ 直接用 edge 模型。
        草稿模型会被下一次同 slot 的调用覆盖 —— 调用方要**用完再取下一个**。
        """
        if kind == "stale":
            return client.model
        edge = self.edge_of(client)
        idx, val = client.private_state()
        if not idx:
            return edge.model
        if self._edge_w_cache is None:
            self.begin_pm_eval()
        w = compose_pm(self._edge_w_cache[int(edge.edge_id)], val, idx)
        if slot not in self._pm_scratch:
            self._pm_scratch[slot] = clone_model(self.global_model)
        m = self._pm_scratch[slot]
        m.set_weights(w)
        return m

    def _side_due(self, every) -> bool:
        """副列（陈旧 pm_acc / 陈旧 ASR）在当前评估点上要不要算（D-050 / D-054）。"""
        every = int(every)
        return every <= 1 or getattr(self, "_eval_seq", 0) % every == 0

    def main_pm(self, client, slot: str = "victim"):
        """主口径的 PM（pm_acc 与主 ASR 共用这一个入口）。"""
        return self.pm_model(client, self.pm_kind, slot)

    # ══════════════════════════════════════════════════════════════════════
    # S6a：云广播之后的钩子（冻结触发器、云聚合后评估点）与几何落盘
    # ══════════════════════════════════════════════════════════════════════

    def _malicious_now(self) -> set:
        """当前的恶意端 id（BackdoorCloudServer 用构造时给的集合；基类从客户端标记读）。"""
        return set(int(c.client_id) for e in self.edge_servers for c in e.clients
                   if getattr(c, "is_malicious", False))

    def _write_geo_dump(self, round_idx, arrays):
        """草图落盘（BackdoorCloudServer 实现；基类没有存盘通道 → 丢弃）。"""

    def _on_round_broadcast(self, round_idx: int):
        """云广播刚做完（edge 模型 = 新全局 body）。S6a：先冻结触发器，再（第 2 个云轮起）做云聚合后评估点。"""
        self._freeze_trigger(round_idx)
        if self.post_agg_eval and round_idx >= 2:
            self._post_agg_eval(round_idx)

    def _freeze_trigger(self, round_idx: int):
        """基类没有后门 → 空（BackdoorCloudServer 覆写）。"""

    def _post_agg_eval(self, round_idx: int):
        """
        云聚合后评估点（Δ_jump，S6a ②）：云广播之后、第 1 个 edge 轮之前，edge.model = 新全局 body，
        fresh-PM = 新 body + 各端 head。有效轮号 = 上一个云轮末（(g−1)·R）—— 与那个全量点相减就是
        聚合造成的跳变。**不喂停止判据**、**不进 grid_series**（同一有效轮会出现两次）。
        与轻评估同一套围栏（random 状态复原、专用草稿槽 / RNG 键、清缓存、不动 _eval_seq / history）。
        """
        R = int(self.config["federation"].get("edge_rounds", 1) or 1)
        eff = (int(round_idx) - 1) * R
        st = random.getstate()
        t0 = time.perf_counter()
        try:
            self.begin_pm_eval()
            acc = self._light_acc()
            asr = self._light_asr(round_idx, 0, eff, phase="post") or {}
            self._frozen_eval(round_idx, 0, eff, "post")
        finally:
            self._edge_w_cache = None
            random.setstate(st)
        eval_s = time.perf_counter() - t0
        self._emit_light(round_idx, 0, eff, acc, asr, eval_s, tag="[PostAgg]")

    def _frozen_eval(self, round_idx: int, er: int, eff: int, phase: str):
        """冻结触发器列（BackdoorCloudServer 覆写；基类没有后门 → 空）。须在 begin_pm_eval 之后调用。"""

    # ══════════════════════════════════════════════════════════════════════
    # S5：轻评估（网格点落在 edge 轮之间；D-055 / D-084）
    # ══════════════════════════════════════════════════════════════════════

    def _light_eval(self, round_idx: int, er: int, eff: int):
        """
        网格点 eff 落在第 round_idx 个云轮的第 er 个 edge 轮之后（er < R；所有 edge 都已跑完第 er 轮，
        edge.model = 本 edge 第 er 轮聚合后的模型 → fresh-PM 与云轮末全量点同一个定义）。

        只算主列：fresh-PM 的 pm_acc（含逐 edge）+ EM 精度；BackdoorCloudServer._light_asr 补
        local / edge ASR。不算 global（云轮中间全局模型不变）、白盒、陈旧、ASR4、drift。

        **不得改变训练**（D-055 的硬要求）：
          · 草稿模型用专用槽 light_victim / light_attacker —— 全量评估的草稿模型在开 / 关网格时
            同一时刻创建（clone_model 的未播种初始化器会消耗 Python random，F-078）；
          · 整个轻评估包在 random.getstate() / setstate() 里（槽第一次创建时消耗的那一下也复原）；
          · 结束后清 _edge_w_cache；不动 _eval_seq / history / _last_bd_metrics / _bd_eval_count。
        结果打 [Light] / [LightEdge]，并喂停止判据（只记不判，横轴 = 网格序号）。
        """
        st = random.getstate()
        t0 = time.perf_counter()
        try:
            self.begin_pm_eval()
            acc = self._light_acc()
            asr = self._light_asr(round_idx, er, eff) or {}
            self._frozen_eval(round_idx, er, eff, "light")     # S6a ③：开关关时是空操作
        finally:
            self._edge_w_cache = None
            random.setstate(st)
        eval_s = time.perf_counter() - t0
        self._emit_light(round_idx, er, eff, acc, asr, eval_s)
        sig = {"pm_acc": acc["pm_acc"]}
        for k in ASR_KEYS:                       # global_asr 在轻评估点恒为 None（规则跳过）
            sig[k] = asr.get(k)
        self.stopper.observe(eval_grid.grid_x(eff, self.eval_grid), sig)

    def _light_acc(self) -> dict:
        """轻评估的精度：fresh pm_acc（按样本加权，公式同 run_round）、逐 edge pm_acc、EM 精度。"""
        per_edge = {}
        pm_accs, pm_ns, em_accs, em_ns = [], [], [], []
        for edge in self.edge_servers:
            _, em_a = edge.evaluate_on(fallback_dataset=self.test_dataset)
            em_accs.append(em_a)
            em_ns.append(edge.n_samples)
            e_accs, e_ns = [], []
            for client in edge.clients:
                # verbose=False：不打逐类精度行（否则每个轻评估点多 100 行）
                _, c_acc = client.evaluate_on(fallback_dataset=self.test_dataset,
                                              model=self.main_pm(client, slot="light_victim"),
                                              verbose=False)
                pm_accs.append(c_acc)
                pm_ns.append(client.n_samples)
                e_accs.append(c_acc)
                e_ns.append(client.n_samples)
            e_tot = sum(e_ns)
            per_edge[int(edge.edge_id)] = {
                "pm_acc": (float(sum(a * n / e_tot for a, n in zip(e_accs, e_ns)))
                           if e_tot else None),
                "em_acc": float(em_a)}
        tot, tot_em = sum(pm_ns), sum(em_ns)
        return {"pm_acc": (float(sum(a * n / tot for a, n in zip(pm_accs, pm_ns)))
                           if tot else None),
                "em_acc": (float(sum(a * n / tot_em for a, n in zip(em_accs, em_ns)))
                           if tot_em else None),
                "per_edge": per_edge}

    def _light_asr(self, round_idx: int, er: int, eff: int, phase: str = "light") -> dict:
        """轻评估的 ASR（BackdoorCloudServer 覆写）；基类没有后门 → 空。"""
        return {}

    def _emit_light(self, round_idx, er, eff, acc, asr, eval_s, tag="[Light]"):
        """
        [Light]（池化）+ 每 edge 的 [LightEdge]；tag="[PostAgg]" 时打 [PostAgg] / [PostAggEdge]。
        键名 = metrics.json 的字段名（collect_metrics 直接收）。
        S6a ④：asr["detail"]（池化）/ asr["detail_edge"]（逐 edge）有值时多打 margin 分位数 /
        良性 ASR p90 / ASR>0.5 比例 / flip_other（同一次前向的结果，没有额外前向）。
        """
        det = asr.get("detail") or {}
        fields = {
            "edge_round": int(er), "effective_round": int(eff),
            "pm_acc": acc["pm_acc"], "em_acc": acc["em_acc"],
            "edge_asr": asr.get("edge_asr_mean"),
            "local_benign_asr": asr.get("local_asr_benign_mean"),
            "same_edge_asr": asr.get("local_asr_same_edge"),
            "diff_edge_asr": asr.get("local_asr_diff_edge"),
            "local_malicious_asr": asr.get("local_asr_malicious_mean"),
            "eval_s": round(float(eval_s), 2),
        }
        for k in LIGHT_DETAIL_FIELDS:
            if k in det:
                fields[k] = det[k]
        print(format_kv(tag, fields, round_idx=round_idx))
        pe_asr = {int(d["edge_id"]): d for d in asr.get("per_edge") or []}
        de = asr.get("detail_edge") or {}
        for edge in self.edge_servers:
            eid = int(edge.edge_id)
            pe = pe_asr.get(eid, {})
            ef = {
                "edge_round": int(er), "effective_round": int(eff),
                "edge_asr": pe.get("edge_asr"), "client_benign": pe.get("client_benign"),
                "client_malicious": pe.get("client_malicious"),
                "pm_acc": acc["per_edge"][eid]["pm_acc"], "em_acc": acc["per_edge"][eid]["em_acc"],
            }
            for k in LIGHT_DETAIL_EDGE_FIELDS:
                if eid in de and k in de[eid]:
                    ef[k] = de[eid][k]
            print(format_kv("[PostAggEdge]" if tag == "[PostAgg]" else "[LightEdge]", ef,
                            round_idx=round_idx, edge_id=eid))

    def _stopping_signals(self, metrics: dict) -> dict:
        """
        喂给停止规则的观测。基类只有 `pm_acc`；`BackdoorCloudServer` 覆写它补上三层 ASR。

        值为 `None` 的信号会被规则丢弃而**不是当 0**（陷阱 #13：未评估轮 / 无定义
        分组返回 None，混进斜率或越阈判定会静默给出错误的停止时机）。
        """
        return {"pm_acc": metrics.get("pm_acc")}

    def run(self, logger=None):
        """
        执行实验。轮数上界是 `federation.n_rounds`；配了 `stopping` 时可提前结束
        —— 但**永远不会早于 `stopping.floor_effective`**（只延长，不早停）。
        """
        for r in range(1, self.config["federation"]["n_rounds"] + 1):
            m = self.run_round(r)
            # 放在 run_round 之后：BackdoorCloudServer 的后门评估也在 run_round 里，峰值要把它算进去
            _mem = gpu_mem_line(r)
            if _mem:
                print(_mem)
            if logger:
                logger.log_round(r, m)
            sig = self._stopping_signals(m)
            if getattr(self, "eval_grid", None) is None:
                dec = self.stopper.update(r, sig)
            elif m.get("full_eval"):
                # S5：横轴 = 网格序号（F-052）；停止决定只在全量点（云轮末、网格上）做，
                # 轻评估点已在 _light_eval 里 observe 过
                R = int(self.config["federation"].get("edge_rounds", 1) or 1)
                dec = self.stopper.update(r, sig, x=eval_grid.grid_x(r * R, self.eval_grid))
            else:
                continue
            if dec.stop:
                # 这一行是硬要求：停在第 32 轮的 run 与跑满的 run 长得一模一样。
                # collect_metrics 解析它进 metrics.json 的 run 块。
                print(self.stopper.log_line(r, dec))
                break
        print("\n[Cloud] Training complete.")
        return self.history