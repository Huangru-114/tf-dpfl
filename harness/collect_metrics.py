"""
harness/collect_metrics.py  —  把集群 run 的**全量日志**压成一个小 metrics.json

回程协议：GB 级日志永远留在集群，只有这个 KB 级 json 进 git / 贴给 Claude Code。

用法（集群侧）：
    python harness/collect_metrics.py run.log -o experiments/attack/neurotoxin/exp001.metrics.json

输出字段
────────
    run                   这份数字**到底跑了什么**：config 路径 / run_name / method /
                          defense / attack / n_rounds / malicious_ids。
                          自描述是硬要求 —— `--config` 曾经被静默忽略（见 test_config_cli.py），
                          一份不写明自己跑了哪个配置的 metrics.json 事后无法判读。
    run.provenance        [Provenance] 行：protocol（口径版本 P0/P1/P2）/ git / branch /
                          dirty / config_sha（yaml 原文的 hash）/ study / group / run_id /
                          host / job / start。老日志没有这一行 → None
    run.cli_overrides     CLI 相对 yaml 改掉的叶子值 [[key, old, new], ...]；老日志 → None
    run.edge_shared_blocks  3-E 三层个性化的 k（[设定6]，S8）：0 = FedRep 基线；老日志 → None
    run.data              S3 新划分的自描述（[Partition] + 每 edge 一条 [PartitionEdge] → run.data.per_edge）；
                          顶层另有 run.partition / partition_condition / partition_alpha_edge / partition_n。
                          旧划分（noniid 等）不打这些行 → 全为 None
    run.attack_start_round / run.generator_schedule
                          S4 投毒窗口起点（cloud round，None = 从第一轮起）与生成器语义（window / always），
                          [设定7]；老日志 → None
    schema_version        本文件的结构版本（2 = 有 provenance；5 = 有 run.edge_shared_blocks；6 = 有 run.data；
                          7 = 有评估细节与 dumps manifest；8 = 有 [设定7]）
    rounds[] 的 S9 列     benign_asr_p10/p50/p90、benign_asr_gt50、malicious_clean_acc、yt_clean_benign、
                          margin_p10/p50/p90、flip_other、cls_asr（按真实类，目标类为 null）；老日志 → null
    per_edge_detail_rounds {round: [[edge_id, margin_p50, benign_asr_p90, yt_clean_benign], …]}
                          （列名在 per_edge_detail_columns；紧凑行是为了 metrics.json 的体积预算）
    client_final          末个评估点的逐客户端值，按列：{round, client_id[], edge_id[], malicious[],
                          asr[], acc[], yt_clean[], margin_med[], n[]}；逐轮的逐客户端值只在集群大日志
    dumps                 [Dump] manifest：{logits: {count, bytes, dir}, snapshots: [{round, path,
                          bytes, sha}], errors: [...]}。文件本身留集群（tfdpfl-dumps/），不进 git
    rounds[]              每个**后门评估轮**的 {round, global_asr, edge_asr,
                          local_benign_asr, same_edge_asr, diff_edge_asr, local_malicious_asr}
    final                 最后一个后门评估轮的上述指标
    acc_rounds[]          每个**全局轮**的 {round, gm_acc, em_acc, pm_acc}
                          （pm_acc 只在 eval_interval 轮有，其余为 null）
    per_edge_acc_rounds   逐 edge 精度 {round: [{edge_id, em_acc, pm_acc,
                          n_clients, n_samples}]} —— 全局均值会摊平「被污染的
                          edge 精度掉了多少」
    final_acc             最后一轮的 acc + 最终 PM 加权 C-Acc
    admitted[]            鲁棒聚合每次的接纳数 {defense, admitted, total}
    admitted_count_mean   接纳数均值；defense=none 时为 null（本来就没有判决）
    malicious_selected_rounds / n_malicious_participations
                          恶意客户端实际参与训练的轮次。**按 client_id 统计**，
                          不是按「攻击策略打印行」统计 —— vanilla（badnet/blended/dba）
                          的恶意客户端打印的是普通方法行、没有任何标记，
                          旧实现在这些配置下恒读 0，与「攻击根本没参与」不可区分。
    malicious_participation_by_client
                          每个恶意客户端各自参与的轮次（用来核对 fix-frequency 的 Q）
    client_failures[]     被 _collect_updates_parallel 吞掉的客户端异常。
                          「恶意更新被丢弃 → ASR=0」的直接征兆，必须显式回传。
    errors[]              traceback 首行（最多 5 条）
    log_tail              日志最后 40 行（截断版，供人工判读）
"""

import argparse
import json
import re
import sys
from pathlib import Path

# `[Provenance]` 行的格式只在 fedavg/utils/provenance.py 定义一次（打印与解析同源），
# 这里借用它的解析器，免得两处格式漂移。那个模块是纯标准库，不 import TF。
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "fedavg"))
from utils.provenance import parse_provenance   # noqa: E402
from utils.kvline import parse_kv, collect_kv, parse_list   # noqa: E402
# [设定12] 的字段（= fedavg/defense/ccs_spec.SETTINGS_KEYS；抄一份是为了不 import defense 包 ——
# pack.sbatch 的端到端测试只拷 fedavg/utils；守卫 tests/test_ccs_config.py 断言两份相同）
CCS_SETTINGS_KEYS = ("at", "cluster", "kl", "mmd", "steps", "step", "eps", "radius", "n_regions",
                     "space", "clip_norm", "pool", "min_pool")

# metrics.json 的结构版本。2 = 加了 run.provenance / run.cli_overrides。
# 3 = A4：run.alignment / eval_attacker，rounds[] 的副列（[ASR4] [ASRwb] [StaleASR]），
#     acc_rounds[].pm_acc_stale（[Stale]）、checksums[]（[Checksum]）。
# 4 = 一卡多跑（D-052）：gpu_mem（[GPUMem]，TF 分配器的真实显存峰值）；
#     评估降频（D-054）：acc_rounds[] 的精度评估分项计时（[TimingAcc]）+ timing_summary.acc_split_total_s。
#     副列没算的点（白盒关 / 陈旧隔点）照旧是 null。
# 5 = S8（3-E 三层个性化）：run.edge_shared_blocks + run.tier_split（[设定6]）。
# 6 = S3（新划分）：run.data（[Partition] + [PartitionEdge]）+ run.partition / partition_condition /
#     partition_alpha_edge / partition_n。
# 7 = S9（评估细节，D-072 / D-073）：rounds[] 的分布量（[EvalDetail]：良性端 ASR 分位数、
#     margin 分位数、y_t 偏置、恶意端干净精度、非目标翻转率、按类 ASR）、
#     per_edge_detail_rounds（[EvalDetailEdge]，紧凑行）、client_final（末个评估点的
#     [ClientEval]，按列）、dumps（[Dump] manifest：logits 汇总 + 每个快照）。
# 8 = S4（投毒窗口起点 + 生成器语义，D-078 / D-079）：run.attack_start_round /
#     run.generator_schedule（[设定7]）。老日志 → 两个都是 None（「不知道」）。
# 9 = S5（统一评估网格，D-055 / D-084）：run.eval_grid + run.grid（[设定8]）；轻评估点单独成表
#     light_rounds[]（[Light]，带 effective_round）与 per_edge_light_rounds（[LightEdge]，紧凑行）——
#     **不混进** rounds[] / acc_rounds[]（那些都按云轮号当键）；timing_summary.light_eval_total_s；
#     网格下非全量轮的 [Cloud] 行是 GM=n/a / EM=n/a → acc_rounds[] 里 gm_acc / em_acc 为 null。
# 10 = S6a（G1 的便宜记录，D-085）：run.update_geometry / update_sketch_dim / post_agg_eval /
#     frozen_trigger（[设定9]：四个记录开关，平铺成标量好让 status 核对）；新表
#     update_geometry（[UpdateGeo]，紧凑行）/ post_agg_rounds[] + per_edge_post_agg_rounds（[PostAgg*]，
#     云聚合后评估点，有效轮 (g−1)·R，**单独成表**不进 grid_series）/ frozen_rounds[] + frozen_edge_rounds
#     （[FrozenASR*]，冻结触发器列，phase = post / light / full）；light_rounds[] 加 margin / p90 / gt50 /
#     flip_other 列、per_edge_light 加 margin_p50 / benign_asr_p90；dumps.sketch（CountSketch 草图 manifest）；
#     timing_summary 加 post_agg_eval_total_s / frozen_eval_total_s。老日志 → 空表 / None。
# 11 = S6b（在线 c_k + 几何拆分，D-087）：run.update_ck / update_ck_every / update_ck_n / update_ck_steps
#     （[设定10]，平铺标量）；新表 ck_scores（[CkScore]：每个上传更新一行，含原始 c_0…c_{K−1} 与 NCM 干净精度）/
#     ck_before（[CkBefore]：本 edge 轮下发模型的 c_k）；update_geometry 加 norm_w / norm_s / cos_edge_w /
#     cos_global_w（可训练权重部分 / BN 统计量部分，旧列仍是整个 body）；timing_summary.ck_eval_total_s。
#     老日志 → 空表 / None。
# 12 = 阶段三 SA1（上传前加固，D-108）：run.edge_harden（[设定11]；"none" = 没开）；新表 harden（[Harden]：每次加固一行）/
#     harden_agg（[HardenAgg]：每云轮一行，没洗过的上传物聚合后的短哈希 —— P1 的闸）。老日志 → None / 空表。
# 13 = 阶段三 SA-C（CCS，D-109）：run.ccs + run.ccs_*（[设定12]；ccs=false = 没开）；新表 ccs_decisions
#     （[CCS]：每次 edge 聚合一行 —— 本轮上传的 id、池大小、HDBSCAN 状态、被剔除的 id；剔除 TPR / FPR 的原料）；
#     run.malicious_data_share（[MalShare]：恶意端训练数据占比，旧 noniid 下不等于名义比例）。老日志 → None / 空表。
# 14 = 阶段三 Hier-FedPer（D-114）：run.fedper / run.fedper_bn_stats（[设定13]；FedPer 的 BN 统计量固定共享，
#     [设定4] 的 fedrep_bn_stats 对它无效）。老日志 → None。
# 15 = 阶段三 D-116：ccs_decisions[] 加 n_valid / nonfinite（上传物含 NaN / inf 的端在聚类前剔除）；新表 ccs_stop
#     （[CCSStop]：有效端占比低于 defense.ccs.min_valid_frac、停止训练的那一次）。老日志 → None / []。
# 16 = 阶段三 D-130 / D-131：run.partition_profile / partition_lambda（[Partition]，固定客户端画像）；
#     run.edge_ref / edge_ref_mode / edge_ref_n_fake / edge_ref_fake_n（[设定14]；edge_ref=false = 没开）；新表
#     edge_ref_scores（[EdgeRefScore]：每个上传一行 —— 逐客户端参照 KL、类混合残差、BNGuard 四数、缓存池余弦 / 会不会被剔）/
#     edge_ref_null（[EdgeRefNull]：每个边缘轮一行，假客户端的分数列表 = 零分布）；timing_summary.edge_ref_total_s。
#     老日志 → None / 空表。
#     （同 schema 16，N-014 / D-132：run.edge_ref_score / edge_ref_threshold，edge_ref_scores 加 admitted 列；
#      第一段的 ERP / ERPB 文件没有这三项 → None。只加字段、不改已有字段的含义，所以不升版本。）
#     （同 schema 16，N-015 / D-135：run.defense_layers —— 从已有的 `[Defense] enabled: … @ <layer>` 行收集，排序去重；
#      没有这一行 → None。只加字段，不升版本。）
#     （同 schema 16，D-141：run.static / trigger / dba_n_patterns / poison_sampling —— [设定15]，static 策略的
#      静态触发器逐批投毒；static=false = 不是 static（其余三列 None，与之前的 run 同一种 run），老日志 → 全 None；
#      新表 poison_counts（[Poison]：每个恶意端累计「被投毒张数 / 经过钩子的张数」—— 恶意端真的投了毒的直接证据），
#      没有这类行 → []。只加字段，不升版本。）
#     （同 schema 16，BNF / D-144：run.bn_forge / forge_epochs —— [设定16]，伪造上传的 BN 统计量（"off" = 没伪造，
#      老日志 → None）；bn_forge_events（[BNForge]：恶意端每次上传一行，伪造前后统计量的 L2 差；signflip 安慰剂另有 d_traj / n_flip / n_guard / n_chan，D-148）；checksums_w[]（[ChecksumW]：去掉 BN moving 统计量的全局权重哈希；老日志 → []）；
#      edge_ref_scores 末尾加 kl_w 列（只看权重的分数；老文件的 columns 里没有它）。只加字段，不升版本。）
#     （同 schema 16，D-152：新表 fltrust_scores（[FLTrust]：边缘层 FLTrust 每个上传一行 —— 信任分 / 余弦 / 增量范数，
#      同一边缘轮的根更新范数与根客户端 loss）；没有这类行 → rows = []。只加字段，不升版本。）
#     （同 schema 16，D-153：run.virtual_groups —— [设定17]，扁平臂按 G 组复现分区 / 恶意身份 / 抽样（"none" = 没开，
#      老日志 → None）；新表 client_rounds（每个评估点的逐客户端 [ClientEval]，老日志也有这类行 → 同样填）。只加字段，不升版本。）
SCHEMA_VERSION = 16
RE_DEFENSE_LAYER = re.compile(r"\[Defense\] enabled: \S+ @ (\w+)")
# [设定14] / [EdgeRefScore] / [EdgeRefNull] 的字段（= fedavg/defense/edge_ref_spec 的同名常量；抄一份是为了不 import
# defense 包 —— 守卫 tests/test_collect_edge_ref.py 断言两份相同）
EDGE_REF_SETTINGS_KEYS = ("mode", "n_fake", "fake_n", "score", "threshold")
EDGE_REF_SCORE_COLUMNS = ("round", "edge_id", "effective_round", "edge_round", "cid", "n",
                          "kl_all", "kl_stem", "kl_stage1", "kl_stage2", "kl_stage3", "kl_stage4",
                          "mix_res", "mix_res_base", "mix_pmax", "mix_argmax",
                          "bng_mm_mean", "bng_mm_var", "bng_mv_mean", "bng_mv_var",
                          "ccs_cos_med", "ccs_rej", "admitted", "kl_w")
EDGE_REF_NULL_COLUMNS = ("round", "edge_id", "effective_round", "edge_round", "n_clean", "ccs_pool",
                         "ccs_status", "kl_all", "kl_stage4", "mix_res", "mix_res_base")
EDGE_REF_NULL_LISTS = ("kl_all", "kl_stage4", "mix_res", "mix_res_base")

# A4 的副列：key=value 行（utils/kvline.py）→ rounds[] / acc_rounds[] 的字段。
# 缺行（旧口径、或该列本 run 没开）→ null，**不是 0**。
ROUND_SIDE_COLUMNS = (
    ("[ASR4]", {"benign_unfiltered": "local_benign_asr_unfiltered",
                "all_filtered":      "local_all_asr",
                "all_unfiltered":    "local_all_asr_unfiltered",
                "global_unfiltered": "global_asr_unfiltered"}),
    ("[ASRwb]", {"local_benign": "local_benign_asr_whitebox"}),
    ("[StaleASR]", {"local_benign": "local_benign_asr_stale",
                    "local_malicious": "local_malicious_asr_stale"}),
    # S9：良性端池化的分布量（每 edge 的行是另一个 tag [EvalDetailEdge]，不会混进来）
    ("[EvalDetail]", {k: k for k in (
        "benign_asr_p10", "benign_asr_p50", "benign_asr_p90", "benign_asr_gt50",
        "malicious_clean_acc", "yt_clean_benign", "margin_p10", "margin_p50", "margin_p90",
        "flip_other", "cls_asr")}),
)
EDGE_DETAIL_COLUMNS = ("edge_id", "margin_p50", "benign_asr_p90", "yt_clean_benign")
# S5：轻评估点（[Light] 的键名就是这里的字段名，server.CloudServer._emit_light 同源打印）
LIGHT_COLUMNS = ("round", "edge_round", "effective_round", "pm_acc", "em_acc", "edge_asr",
                 "local_benign_asr", "same_edge_asr", "diff_edge_asr", "local_malicious_asr",
                 "eval_s",
                 # S6a ④：同一次触发前向的分布量（server.LIGHT_DETAIL_FIELDS，同源）
                 "margin_p10", "margin_p50", "margin_p90", "benign_asr_p90", "benign_asr_gt50",
                 "flip_other")
LIGHT_EDGE_COLUMNS = ("edge_id", "edge_asr", "client_benign", "client_malicious", "pm_acc",
                      "em_acc", "margin_p50", "benign_asr_p90")
# S6a ①：[UpdateGeo] 的紧凑行（"/" 连接的列表字段解析成列表）
UPDATE_GEO_COLUMNS = ("round", "edge_id", "edge_round", "cid", "mal", "norm", "cos_edge",
                      "cos_global", "norm_w", "norm_s", "cos_edge_w", "cos_global_w")
UPDATE_GEO_LISTS = ("cid", "mal", "norm", "cos_edge", "cos_global", "norm_w", "norm_s",
                    "cos_edge_w", "cos_global_w")
# S6b：在线 c_k（[CkScore] / [CkBefore]，列表字段 c = "/" 连接的 K 个 c_k，None → na）
CK_SCORE_COLUMNS = ("round", "edge_id", "edge_round", "effective_round", "cid", "mal", "ncm_acc", "c")
CK_BEFORE_COLUMNS = ("round", "edge_id", "edge_round", "effective_round", "n_proto", "n_attack",
                     "ncm_acc", "c")
# S6a ③：[FrozenASR]（池化）与 [FrozenASREdge]（紧凑行）
FROZEN_COLUMNS = ("round", "phase", "edge_round", "effective_round", "local_benign", "eval_s")
FROZEN_EDGE_COLUMNS = ("round", "phase", "effective_round", "edge_id", "client_benign")
RE_DUMP_SHA = re.compile(r"\|\s*sha=([0-9a-f]+)\s*(?:\||$)")
CLIENT_FINAL_COLUMNS = (("ids", "client_id"), ("mal", "malicious"), ("asr", "asr"),
                        ("acc", "acc"), ("yt", "yt_clean"), ("mmed", "margin_med"), ("n", "n"))
ACC_SIDE_COLUMNS = (
    ("[Stale]", {"pm_acc": "pm_acc_stale"}),
    # 精度评估的分项耗时（D-054）：GM / EM 每轮都评，PM 只在评估轮评，陈旧 PM 隔点评；没评 → null
    ("[TimingAcc]", {"gm": "acc_gm_s", "em": "acc_em_s",
                     "pm": "acc_pm_s", "pm_stale": "acc_pm_stale_s"}),
)


def _merge_side_columns(rows: list, lines: list, spec) -> None:
    """按 round 把副列并进 rows（就地）。每个副列字段都会出现，缺的是 None。"""
    by_round = {}
    for tag, mapping in spec:
        for d in collect_kv(lines, tag):
            r = d.get("round")
            for src, dst in mapping.items():
                by_round.setdefault(r, {})[dst] = d.get(src)
    fields = [dst for _, m in spec for dst in m.values()]
    for row in rows:
        got = by_round.get(row.get("round"), {})
        for f in fields:
            row[f] = got.get(f)

# ── 后门分层评估 ────────────────────────────────────────────────────────────
# 数值字段一律允许 "n/a"：无定义的分组（如全 distributed 布点下的 diff_edge、
# 或 100% 恶意 edge 的 same_edge）打 n/a 而非 0.000，解析成 JSON 的 null。
RE_BD = re.compile(
    r"\[Backdoor\] Round (\d+) \| GM_ASR=([\d.]+|n/a) \| EM_ASR=([\d.]+|n/a) \| "
    r"local_benign=([\d.]+|n/a) \(same_edge=([\d.]+|n/a), diff_edge=([\d.]+|n/a)\) \| "
    r"local_malicious=([\d.]+|n/a)")

# ── 准确率（PM 只在 eval_interval 轮出现，故可选）─────────────────────────────
RE_ACC = re.compile(
    r"\[Cloud\] GM=([\d.]+|n/a) \| EM=([\d.]+|n/a)(?: PM=([\d.]+))? \|")
# 单轮墙钟。**故意与 RE_ACC 分开**：RE_ACC 有 25 条现有测试挂着，把 time= 并进去
# 会让「老日志少一个字段」变成解析失败。这里在同一行上做一次**可选**搜索，
# 老日志拿到 None，新日志拿到数字。
# 注意口径：这个 elapsed 测的是 CloudServer.run_round 的 t0→elapsed，
# 而 BackdoorCloudServer._backdoor_eval 是在 super().run_round() 返回**之后**
# 才跑的 → round_time **不含**后门评估。两者要相加才是这一轮的墙钟。
# S5：网格下非全量轮打 GM=n/a（GM / EM 不评）—— 不放宽的话这一行连 round_time 一起被静默丢掉。
RE_ROUND_TIME = re.compile(r"\[Cloud\] GM=(?:[\d.]+|n/a) .*?\| time=([\d.]+)s")

# 后门评估的分阶段耗时（BackdoorCloudServer._backdoor_eval 打）。
# 未启用的阶段是 "n/a" 而不是 0.0 —— 与陷阱 #10/#13 同一约定。
RE_TIMING = re.compile(
    r"\[Timing\] Round (\d+) \| asr=([\d.]+|n/a)s \| feature=([\d.]+|n/a)s \| "
    r"forgetting=([\d.]+|n/a)s \| drift=([\d.]+|n/a)s \| total=([\d.]+|n/a)s")
RE_ROUND_HDR = re.compile(r"^\[Round\s+(\d+)\]")
RE_FINAL_PM = re.compile(r"\[Final PM\] weighted C-Acc = ([\d.]+)")

# ── 防御判决 ────────────────────────────────────────────────────────────────
# 统一判决行，由 RobustAggregationMixin._log_decision 在唯一收口处发出，
# 覆盖所有防御 / 所有 PFL 方法 / edge 与 cloud 两层：
#     [Decision] edge0 | flame  | admitted 7/10 | rejected=[3, 5]
#     [Decision] edge0 | median | coordinate-wise | n=10
# 旧实现只认 flame 自己那句 "[Defense:flame] admitted 7/10"，
# 而 multi_krum 打 "selected N clients"、dnc 打 "keep N clients"、
# trimmed_mean/median 什么都不打 → admitted_count 在 5 个防御里只有 1 个读得出来。
RE_DECISION = re.compile(
    r"\[Decision\] (\S+) \| (\S+) \| admitted (\d+)/(\d+) \| rejected=\[([\d,\s]*)\]")
RE_DECISION_COORD = re.compile(
    r"\[Decision\] (\S+) \| (\S+) \| coordinate-wise \| n=(\d+)")
# 兼容旧日志（只有 flame 有这一行）
RE_ADMIT_LEGACY = re.compile(r"\[Defense:(\w+)\] admitted (\d+)/(\d+)")

# ── 恶意客户端身份与参与 ────────────────────────────────────────────────────
RE_MAL_RESOLVED = re.compile(
    r"\[Backdoor\] resolved malicious clients[^:]*:\s*\[([\d,\s]*)\]")
RE_MAL_DECLARED = re.compile(r"\[Backdoor\] Client (\d+) MALICIOUS")
# 每个客户端每轮训练完都会打印的行，与 PFL 方法无关：
#   "  [Client  0] Round 1 | Hier-pFedMe(λ2=15.0, K=5) | loss=1.6438"
RE_CLIENT_ROUND = re.compile(r"\[Client\s*(\d+)\]\s+Round\s+(\d+)\s*\|")

# 逐 edge 面板（Experiment 3：per-edge 传播路径）
RE_PER_EDGE = re.compile(
    r"\[Backdoor\] Round (\d+) \| edge(\d+) \| edge_asr=([\d.]+|n/a) \| "
    r"client_benign=([\d.]+|n/a) \| client_malicious=([\d.]+|n/a) \| "
    r"n_benign=(\d+) \| n_malicious=(\d+) \| has_malicious=(True|False)")

# 漂移（Experiment 3C）：edge 相对本轮起点全局的参数/表示漂移
RE_DRIFT = re.compile(
    r"\[Drift\] Round (\d+) \| param_abs=(nan|[\d.]+) \| param_rel=(nan|[\d.]+) \| "
    r"repr_mean=(nan|[\d.]+) \| repr_median=(nan|[\d.]+) \| n_edges=(\d+)")

# ── 自描述 ──────────────────────────────────────────────────────────────────
RE_CFG_PATH = re.compile(r"\[Config\] loading (\S+)")
RE_RUN_NAME = re.compile(r"\[Config\] run_name = (\S+)")
RE_VALIDATE = re.compile(
    r"\[配置校验\] 通过 \| method=(\S+) \| defense=(\S+) \| attack=(\S+)")
# 设定自描述行（config_validate.py 打印）—— 收口陷阱 #7 的同类：
# client_fraction / poison_ratio 此前不进 run 块，"改成论文值" 无法从 artifact 证实。
RE_SETTINGS = re.compile(
    r"\[设定\] client_fraction=([\d.]+) \| poison_ratio=([\d.]+) \| "
    r"n_clients=(\d+) \| n_edges=(\d+) \| edge_rounds=(\d+) \| n_malicious=(\d+) \| "
    r"forced_participation=(True|False) \| arch=(\S+)")
# 第二条自描述行（config_validate.py 的 [设定2]）。**故意与 RE_SETTINGS 分开**：
# RE_SETTINGS 是全或无的 —— 把新字段塞进去，格式一旦对不上，原有八个字段会
# 一起变成 None 而日志毫无异常。分成两条，老格式的日志照样解析出前八个。
#
# 往 [设定2] 里加字段时同样的道理**又适用一次** —— 所以新字段一律写成
# **可选组** `(?: \| key=…)?`：加了字段的新日志解析得出来，`a66da67` 之前
# 的老日志（没有这个字段）原有八个字段照样解析得出来，两边都不塌。
# 反向锚点：tests/test_run_self_description.py::test_settings2_without_attack_stop_round_still_parses
RE_SETTINGS2 = re.compile(
    r"\[设定2\] malicious_per_edge=(\[[\d,]*\]|n/a) \| placement=(\S+) \| "
    r"edge_assignment=(\S+) \| local_epochs=(\d+) \| plocal_epochs=(\d+) \| "
    r"seed=(\d+|n/a) \| bd_eval_interval=(\d+|n/a) \| acc_eval_interval=(\d+|n/a)"
    r"(?: \| attack_stop_round=(\d+|n/a))?")

# 自适应轮数的结束行（server.py 的 run() 打印）。**没有这一行的 run 是跑满的**，
# 有这一行的是提前结束的 —— 两者的 metrics.json 在别处长得一模一样，
# 所以 stop_reason 缺失与 "跑满" 必须能区分：解析不到 → None（老日志与固定轮数 run）。
RE_STOP = re.compile(
    r"\[Stop\] round=(\d+) \| effective=(\d+) \| reason=(\S+) \| "
    r"crossed=(\d+)/(\d+) \| pm_slope=([\d.eE+-]+|n/a) \| window=(\d+)")

# 第三条自描述行（config_validate 的 [设定3]）。与 [设定]/[设定2] 一样**独立成行**：
# 全或无的正则，塞进已有行会让原有字段一起变 None 而日志毫无异常。
RE_SETTINGS3 = re.compile(
    r"\[设定3\] stopping=(on|off) \| floor_effective=(\d+|n/a) \| "
    r"cap_effective=(\d+|n/a) \| criteria=(\S+) \| thetas=(\S+) \| "
    r"pm_window=(\d+|n/a) \| pm_slope_tol=(\S+)")

# 逐 edge 精度面板（server.py 的 [Acc] 行）。pm_acc 只在 PM 评估轮有，其余是 n/a。
RE_PER_EDGE_ACC = re.compile(
    r"\[Acc\] Round (\d+) \| edge(\d+) \| em_acc=([\d.]+|n/a) \| "
    r"pm_acc=([\d.]+|n/a) \| n_clients=(\d+) \| n_samples=(\d+)")

# ── 失败 / 错误 ─────────────────────────────────────────────────────────────
RE_CLIENT_FAIL = re.compile(r"\[ERROR\] Client (\d+): (.*)")
RE_EDGE_DROP = re.compile(r"\[Edge (\d+)\] (\d+) 个客户端本轮失败并被丢弃: \[([\d,\s]*)\]")
RE_ERR = re.compile(r"^(?:\w+Error|Traceback|tensorflow\.python\.framework\.errors)")
RE_CHECKSUM = re.compile(r"\[Checksum\] Round (\d+) \| global=([0-9a-f]+)")
# BNF（D-144）：去掉 BN moving 统计量的全局权重哈希。老日志没有 → checksums_w = []
RE_CHECKSUM_W = re.compile(r"\[ChecksumW\] Round (\d+) \| global=([0-9a-f]+)")


def _int_list(s: str) -> list:
    return [int(x) for x in s.replace(" ", "").split(",") if x != ""]


def _opt_str(s: str):
    """`n/a` → None。**不返回空串** —— 空串会被下游当成「有值但是空的」。"""
    return None if s == "n/a" else s


def _opt_int(s: str):
    return None if s == "n/a" else int(s)


def _opt_int_list(s: str):
    """`[10,0,0,0]` → [10,0,0,0]；`n/a` → None。

    `n/a`（本 run 不按 edge 布点）与 `[]` 是两件事，不能压成同一个值。
    """
    if s == "n/a":
        return None
    return _int_list(s.strip("[]"))


def _collect_run_info(log_text: str, lines: list) -> dict:
    cfg = RE_CFG_PATH.search(log_text)
    name = RE_RUN_NAME.search(log_text)
    val = RE_VALIDATE.search(log_text)
    setg = RE_SETTINGS.search(log_text)
    setg2 = RE_SETTINGS2.search(log_text)
    setg3 = RE_SETTINGS3.search(log_text)
    stop  = RE_STOP.search(log_text)

    mal_ids = []
    m = RE_MAL_RESOLVED.search(log_text)
    if m:
        mal_ids = _int_list(m.group(1))
    if not mal_ids:                      # 回退：逐条 MALICIOUS 声明
        mal_ids = sorted({int(x.group(1)) for x in RE_MAL_DECLARED.finditer(log_text)})

    # n_rounds：日志里出现过的最大 [Round N]
    round_hdrs = [int(x.group(1)) for ln in lines
                  for x in [RE_ROUND_HDR.match(ln.strip())] if x]

    # [Provenance]：取最后一次出现（正常只有一行）。没有这一行的老日志 →
    # provenance=None、cli_overrides=None（「不知道」，不是「没有覆盖」的 []）。
    prov = None
    for ln in lines:
        p = parse_provenance(ln)
        if p is not None:
            prov = p
    cli_overrides = prov.pop("cli_overrides") if prov is not None else None

    # [设定4]（A4 对齐开关）/ [设定5]（评估用的固定攻击者，A02）：key=value 行。
    # 缺行的老日志 → None（「不知道」，不是「全是旧行为」）。
    align = None
    eval_att = None
    split6 = None
    setg7 = None
    setg8 = None
    setg9 = None
    setg10 = None
    setg11 = None
    setg12 = None
    setg13 = None
    setg14 = None
    setg15 = None
    setg16 = None
    setg17 = None
    malshare = None
    data = None
    data_edges = []
    for ln in lines:
        d = parse_kv(ln, "[设定4]")
        if d is not None:
            align = d
        d = parse_kv(ln, "[设定5]")
        if d is not None:
            eval_att = d
        d = parse_kv(ln, "[设定6]")
        if d is not None:
            split6 = d
        d = parse_kv(ln, "[设定7]")
        if d is not None:
            setg7 = d
        d = parse_kv(ln, "[设定8]")
        if d is not None:
            setg8 = d
        d = parse_kv(ln, "[设定9]")
        if d is not None:
            setg9 = d
        d = parse_kv(ln, "[设定10]")
        if d is not None:
            setg10 = d
        d = parse_kv(ln, "[设定11]")
        if d is not None:
            setg11 = d
        d = parse_kv(ln, "[设定12]")
        if d is not None:
            setg12 = d
        d = parse_kv(ln, "[设定13]")
        if d is not None:
            setg13 = d
        d = parse_kv(ln, "[设定14]")
        if d is not None:
            setg14 = d
        d = parse_kv(ln, "[设定15]")
        if d is not None:
            setg15 = d
        d = parse_kv(ln, "[设定16]")
        if d is not None:
            setg16 = d
        d = parse_kv(ln, "[设定17]")
        if d is not None:
            setg17 = d
        d = parse_kv(ln, "[MalShare]")
        if d is not None:
            malshare = d
        d = parse_kv(ln, "[Partition]")
        if d is not None:
            data = d
            data_edges = []            # [PartitionEdge] 紧跟在它后面；同一日志里出现两遍时只留最后一组
        d = parse_kv(ln, "[PartitionEdge]")
        if d is not None:
            for key in ("class_counts", "clean_counts"):       # "a/b/…" → [int, …]
                if isinstance(d.get(key), str):
                    d[key] = [int(v) for v in d[key].split("/")]
            data_edges.append(d)
    if data is not None:
        data["per_edge"] = sorted(data_edges, key=lambda r: r.get("edge_id", 0))

    return {
        "config_path":   cfg.group(1) if cfg else None,
        "run_name":      name.group(1) if name else None,
        "method":        val.group(1) if val else None,
        "defense":       val.group(2) if val else None,
        # 防御作用在哪几层（`[Defense] enabled: <name> @ <layer>`，defense/factory.py 每建一个就打一行）：
        # 中位数的边缘层臂 / 云层臂只差这一项（N-015 D4）；没有防御 / 老日志没有这一行 → None
        "defense_layers": sorted(set(RE_DEFENSE_LAYER.findall(log_text))) or None,
        "attack":        val.group(3) if val else None,
        "n_rounds":      max(round_hdrs) if round_hdrs else None,
        "malicious_ids": mal_ids,
        # 设定自描述：跑的到底是不是论文对齐的 fraction/poison —— 从此可从 artifact 核对
        "client_fraction": float(setg.group(1)) if setg else None,
        "poison_ratio":    float(setg.group(2)) if setg else None,
        "n_clients":       int(setg.group(3)) if setg else None,
        "n_edges":         int(setg.group(4)) if setg else None,
        "edge_rounds":     int(setg.group(5)) if setg else None,
        "n_malicious":     int(setg.group(6)) if setg else None,
        "forced_participation": (setg.group(7) == "True") if setg else None,
        "arch":            setg.group(8) if setg else None,
        # ── [设定2]：布点、训练量、评估网格 ──────────────────────────────
        #   `malicious_per_edge` 是 Experiment 3A 的**自变量本身**；`edge_assignment`
        #   是把 client_id 映射回 edge 的规则（回程分析要靠它把
        #   malicious_participation_by_client 聚合到 edge）；两个 eval_interval 决定
        #   评估网格粗细，下游据此判断「这一格能不能算到阈值的有效轮数」。
        #   缺 [设定2] 的老日志 → 全是 None（不是 0、不是 []）。
        "malicious_per_edge": (_opt_int_list(setg2.group(1)) if setg2 else None),
        "malicious_placement": (_opt_str(setg2.group(2)) if setg2 else None),
        "edge_assignment":   (_opt_str(setg2.group(3)) if setg2 else None),
        "local_epochs":      int(setg2.group(4)) if setg2 else None,
        "plocal_epochs":     int(setg2.group(5)) if setg2 else None,
        "seed":              (_opt_int(setg2.group(6)) if setg2 else None),
        "bd_eval_interval":  (_opt_int(setg2.group(7)) if setg2 else None),
        "acc_eval_interval": (_opt_int(setg2.group(8)) if setg2 else None),
        # 攻击退出轮（持久性协议）。三种情况都归到 None：没有 [设定2] 行、
        # 老格式没有这个字段、以及本 run 从不停止投毒（打的是 n/a）。
        # 三者都是「这一格没有退出轮」，下游读到 None 就不该去切衰减段。
        "attack_stop_round": (_opt_int(setg2.group(9)) if setg2 and setg2.group(9)
                              else None),
        # 投毒窗口起点与生成器语义（S4，[设定7]）。起点 None = 从第一轮起、或老日志；
        # generator_schedule None = 老日志 / 无攻击（有攻击的新日志一定是 window / always）。
        "attack_start_round": setg7.get("attack_start_round") if setg7 else None,
        "generator_schedule": setg7.get("generator_schedule") if setg7 else None,
        # 统一评估网格（S5，[设定8]）。None = 没开网格、或 S5 之前的老日志（两者是同一种 run：
        # 每个云轮末评、停止判据横轴是云轮号）。grid = 其余字段（period_eff / full_every /
        # light_per_period / slope_axis / gm_em）；老日志 → None。
        "eval_grid":         setg8.get("eval_grid") if setg8 else None,
        "grid":              ({k: v for k, v in setg8.items() if k != "eval_grid"}
                              if setg8 else None),
        # S6a 记录开关（[设定9]）。None = 老日志（不知道）；全 false = 开关都没开。
        "update_geometry":   setg9.get("update_geometry") if setg9 else None,
        "update_sketch_dim": setg9.get("update_sketch_dim") if setg9 else None,
        "post_agg_eval":     setg9.get("post_agg_eval") if setg9 else None,
        "frozen_trigger":    setg9.get("frozen_trigger") if setg9 else None,
        # S6b 在线 c_k（[设定10]）。None = 老日志（不知道）；update_ck false = 没开。
        "update_ck":         setg10.get("update_ck") if setg10 else None,
        "update_ck_every":   setg10.get("update_ck_every") if setg10 else None,
        "update_ck_n":       setg10.get("update_ck_n") if setg10 else None,
        "update_ck_steps":   setg10.get("update_ck_steps") if setg10 else None,
        # 阶段三 SA1 上传前加固（[设定11]）。None = 老日志（不知道）；"none" = 没开。
        "edge_harden":       setg11.get("edge_harden") if setg11 else None,
        # 阶段三 SA-C CCS（[设定12]）。None = 老日志（不知道）；false = 没开。参数平铺成 ccs_*（status 核对）。
        "ccs":               setg12.get("ccs") if setg12 else None,
        **{f"ccs_{k}": (setg12.get(k) if setg12 else None) for k in CCS_SETTINGS_KEYS},
        # 阶段三 Hier-FedPer（[设定13]，schema 14）。None = 老日志（不知道）；false = 不是 FedPer。
        "fedper":            setg13.get("fedper") if setg13 else None,
        "fedper_bn_stats":   setg13.get("bn_stats") if setg13 else None,
        # 阶段三方向 2 参照打分（[设定14]，schema 16）。None = 老日志（不知道）；false = 没开。参数平铺成 edge_ref_*（status 核对）。
        "edge_ref":          setg14.get("edge_ref") if setg14 else None,
        **{f"edge_ref_{k}": (setg14.get(k) if setg14 else None) for k in EDGE_REF_SETTINGS_KEYS},
        # 静态触发器逐批投毒（[设定15]，D-141）。None = 老日志（不知道）；static=false = 不是 static 策略。
        # trigger 是 runs_table 的因素键（三种静态攻击靠它区分）；非 static 恒为 None → 与之前的文件同格。
        "static":            setg15.get("static") if setg15 else None,
        "trigger":           setg15.get("trigger") if setg15 else None,
        "dba_n_patterns":    setg15.get("dba_n_patterns") if setg15 else None,
        "poison_sampling":   setg15.get("poison_sampling") if setg15 else None,
        # 伪造上传的 BN 统计量（[设定16]，D-144）。None = 老日志（不知道）；"off" = 没伪造。
        # bn_forge 是 runs_table 的因素键、status 的核对键；off 是缺省 → runs_table 里与老文件（None）同格（FACTOR_DEFAULTS）。
        "bn_forge":          setg16.get("bn_forge") if setg16 else None,
        "forge_epochs":      setg16.get("forge_epochs") if setg16 else None,
        # 扁平臂的虚拟组（[设定17]，D-153）。None = 老日志；"none" = 没开（与 None 同格，FACTOR_DEFAULTS）。
        "virtual_groups":    setg17.get("virtual_groups") if setg17 else None,
        # 恶意端训练数据占比（[MalShare]，schema 13）；旧 noniid 下不等于名义比例（D-098）。None = 老日志。
        "malicious_data_share": malshare.get("share") if malshare else None,
        # ── 自适应轮数：这一格跑到第几轮、为什么停 ──────────────────────
        #   全 None = 固定轮数（没配 stopping，或老日志）。
        #   stop_reason='cap_reached' 是 **censored**，不是「收敛在 cap」。
        "stopping":          ("on" if setg3 and setg3.group(1) == "on" else
                              ("off" if setg3 else None)),
        "floor_effective":   (_opt_int(setg3.group(2)) if setg3 else None),
        "cap_effective":     (_opt_int(setg3.group(3)) if setg3 else None),
        "stop_criteria":     (_opt_str(setg3.group(4)) if setg3 else None),
        "stopped_at_round":  (int(stop.group(1)) if stop else None),
        "stopped_at_effective": (int(stop.group(2)) if stop else None),
        "stop_reason":       (stop.group(3) if stop else None),
        "stop_crossed":      (f"{stop.group(4)}/{stop.group(5)}" if stop else None),
        # ── 溯源：哪份代码、哪份声明配置、CLI 改了什么（FINDINGS F-001 / F-011）──
        "provenance":        prov,
        "cli_overrides":     cli_overrides,
        # ── 对齐开关（A4）：template=p2/legacy/mixed + 每个开关的有效值 ──────
        "alignment":         align,
        "eval_attacker":     eval_att.get("eval_attacker") if eval_att else None,
        "eval_attacker_edge": eval_att.get("eval_attacker_edge") if eval_att else None,
        # ── 3-E 三层个性化（S8，[设定6]，CloudServer 算出索引时打印）──────────
        #   None = 没有这一行的老日志（「不知道」；实际上 S8 之前的代码也不存在 edge 段）。
        #   0 = FedRep 基线 (a)；1 / 2 = 末 1 / 2 个残差块只在 edge 内共享 (b) / (c)。
        "edge_shared_blocks": split6.get("edge_shared_blocks") if split6 else None,
        "tier_split":        split6,
        # ── S3 新划分（[Partition] / [PartitionEdge]，build_clients 解析完恶意端后打印）────
        #   None = 旧划分（noniid / iid / …，不打这些行）或老日志。status 只核对 S3 配置才声明的
        #   federation.design.* → partition_condition / partition_alpha_edge / partition_n。
        "partition":            data.get("partition") if data else None,
        "partition_condition":  data.get("condition") if data else None,
        "partition_alpha_edge": data.get("alpha_edge") if data else None,
        "partition_n":          data.get("n_per_client") if data else None,
        # 阶段三 D-130：固定客户端画像（schema 16）。不写（Dirichlet）时 [Partition] 没有这两列 → None
        "partition_profile":    data.get("client_profile") if data else None,
        "partition_lambda":     data.get("profile_lambda") if data else None,
        "data":                 data,
    }


def _collect_acc(lines: list) -> list:
    """
    按行扫描：`[Round N] Broadcasting...` 之后的第一条 `[Cloud] GM=...` 属于第 N 轮。

    不靠「第 k 条 Cloud 行 = 第 k 轮」这种隐式假设 —— run 中途崩掉或多打印一行，
    编号就会整体错位，而错位的 acc 曲线看起来完全正常。
    """
    out, cur = [], None
    for ln in lines:
        h = RE_ROUND_HDR.match(ln.strip())
        if h:
            cur = int(h.group(1))
            continue
        a = RE_ACC.search(ln)
        if a:
            t = RE_ROUND_TIME.search(ln)
            out.append({
                "round":  cur,
                "gm_acc": _opt(a.group(1)),          # S5：网格下非全量轮 → null
                "em_acc": _opt(a.group(2)),
                "pm_acc": float(a.group(3)) if a.group(3) else None,
                # 训练 + 常规评估的墙钟；不含后门评估（见 RE_ROUND_TIME 注释）。
                # 老日志没有 time= 字段时是 None，不是 0.0。
                "round_time": float(t.group(1)) if t else None,
            })
    return out


def _mean_admitted(decisions: list):
    vals = [d["admitted"] for d in decisions if d["admitted"] is not None]
    return round(sum(vals) / len(vals), 2) if vals else None


def _collect_decisions(log_text: str) -> list:
    """
    收集防御的接纳/剔除判决。

    优先读统一判决行（所有防御都有）；找不到时回退到旧的 flame 专属行，
    这样老日志仍然解析得出来。坐标类防御（trimmed_mean / median）没有客户端级
    判决，记 `admitted=None` 而不是 0 —— 0 会被读成「全部剔除」。
    """
    out = []
    for m in RE_DECISION.finditer(log_text):
        out.append({"layer": m.group(1), "defense": m.group(2),
                    "admitted": int(m.group(3)), "total": int(m.group(4)),
                    "rejected": _int_list(m.group(5))})
    for m in RE_DECISION_COORD.finditer(log_text):
        out.append({"layer": m.group(1), "defense": m.group(2),
                    "admitted": None, "total": int(m.group(3)),
                    "rejected": None})
    if not out:                                  # 老日志回退
        out = [{"layer": None, "defense": m.group(1),
                "admitted": int(m.group(2)), "total": int(m.group(3)),
                "rejected": None}
               for m in RE_ADMIT_LEGACY.finditer(log_text)]
    return out


def _collect_participation(log_text: str, malicious_ids: list) -> tuple:
    """
    按 client_id 统计恶意客户端实际参与的轮次。

    **为什么不按攻击策略的打印行统计**（旧实现）：vanilla 策略
    （badnet/blended/dba）的恶意客户端跑的是普通方法的 local_train，
    打印的是 `Hier-pFedMe(...)` 这类行，没有任何「我是恶意的」标记。
    旧正则只认 Neurotoxin/Bad-PFL/CerP，于是所有 vanilla 配置恒读 0 ——
    而 0 同时也是「攻击根本没被选中」的取值，两者不可区分。
    """
    mal = set(int(i) for i in malicious_ids)
    by_client = {i: set() for i in sorted(mal)}
    for m in RE_CLIENT_ROUND.finditer(log_text):
        cid, rnd = int(m.group(1)), int(m.group(2))
        if cid in mal:
            by_client[cid].add(rnd)
    all_rounds = sorted(set().union(*by_client.values()) if by_client else set())
    return all_rounds, {str(k): sorted(v) for k, v in by_client.items()}


def _collect_per_edge_acc(log_text: str) -> dict:
    """逐 edge 精度面板：{round: [ {edge_id, em_acc, pm_acc, n_clients, n_samples} ]}。

    `pm_acc` 只在 PM 评估轮有值，其余轮是 `None`（**不是 0**，陷阱 #13）。
    """
    by_round = {}
    for m in RE_PER_EDGE_ACC.finditer(log_text):
        rnd = int(m.group(1))
        by_round.setdefault(rnd, []).append({
            "edge_id":   int(m.group(2)),
            "em_acc":    _opt(m.group(3)),
            "pm_acc":    _opt(m.group(4)),
            "n_clients": int(m.group(5)),
            "n_samples": int(m.group(6)),
        })
    for rnd in by_round:
        by_round[rnd].sort(key=lambda d: d["edge_id"])
    return by_round


def _collect_per_edge(log_text: str) -> dict:
    """
    逐 edge 面板：{round: [ {edge_id, edge_asr, client_benign, client_malicious,
    n_benign, n_malicious, has_malicious} ]}，按 edge_id 升序。
    """
    by_round = {}
    for m in RE_PER_EDGE.finditer(log_text):
        rnd = int(m.group(1))
        by_round.setdefault(rnd, []).append({
            "edge_id":          int(m.group(2)),
            "edge_asr":         _opt(m.group(3)),
            "client_benign":    _opt(m.group(4)),
            "client_malicious": _opt(m.group(5)),
            "n_benign":         int(m.group(6)),
            "n_malicious":      int(m.group(7)),
            "has_malicious":    m.group(8) == "True",
        })
    return {r: sorted(v, key=lambda d: d["edge_id"]) for r, v in by_round.items()}


def _opt(s):
    """
    "n/a" → None（写进 JSON 就是 null）。

    绝不返回 0.0：无定义的分组与「后门完全没传过去」在数值上无法区分，
    而后者是个强结论。上游打印见 server/backdoor_server.py 的 _f3。
    """
    return None if s == "n/a" else float(s)


def _f(s):
    return float("nan") if s == "nan" else float(s)


def _collect_drift(log_text: str) -> list:
    """[{round, param_abs, param_rel, repr_mean, repr_median, n_edges}]，按 round 升序。"""
    out = []
    for m in RE_DRIFT.finditer(log_text):
        out.append({"round": int(m.group(1)),
                    "param_abs": _f(m.group(2)), "param_rel": _f(m.group(3)),
                    "repr_mean": _f(m.group(4)), "repr_median": _f(m.group(5)),
                    "n_edges": int(m.group(6))})
    return sorted(out, key=lambda d: d["round"])


# asr 的分项（D-047）：[TimingASR] 是独立的 key=value 行 → timing_rounds 的三个字段。
# 旧日志没有这一行 → 三个字段都是 None（不是 0：「没量」≠「不花时间」）。
TIMING_ASR_FIELDS = {"main": "asr_main_s", "whitebox": "asr_whitebox_s", "stale": "asr_stale_s"}


def _collect_timing(log_text: str) -> list:
    """[{round, asr_s, feature_s, forgetting_s, drift_s, total_s,
         asr_main_s, asr_whitebox_s, asr_stale_s}]，按 round 升序。"""
    split = {d["round"]: d for d in collect_kv(log_text.splitlines(), "[TimingASR]")
             if "round" in d}
    out = []
    for m in RE_TIMING.finditer(log_text):
        r = int(m.group(1))
        row = {"round": r,
               "asr_s": _opt(m.group(2)), "feature_s": _opt(m.group(3)),
               "forgetting_s": _opt(m.group(4)), "drift_s": _opt(m.group(5)),
               "total_s": _opt(m.group(6))}
        for k, field in TIMING_ASR_FIELDS.items():
            v = split.get(r, {}).get(k)
            row[field] = float(v) if v is not None else None
        out.append(row)
    return sorted(out, key=lambda d: d["round"])


def _timing_summary(acc_rounds: list, timing_rounds: list, light_rounds=None) -> dict:
    """墙钟拆分：训练+常规评估 vs 后门评估。

    这是标定 (local_epochs, n_rounds, eval_interval) 时唯一要读的数。
    两个来源的口径不同、必须分开累加：
      - `round_time`  每轮都有，来自 [Cloud] 行，**不含**后门评估
      - `total_s`     只在 bd_eval_interval 轮有，来自 [Timing] 行

    任何一侧无数据就留 `None` —— 0.0 会被读成「不花时间」（铁律：无定义的
    指标留空）。`bd_eval_fraction` 只在两侧都有数时才给。
    """
    rt = [a["round_time"] for a in acc_rounds if a.get("round_time") is not None]
    bd = [t["total_s"] for t in timing_rounds if t["total_s"] is not None]
    train_s = round(sum(rt), 1) if rt else None
    bd_s    = round(sum(bd), 1) if bd else None
    frac = (round(bd_s / (train_s + bd_s), 4)
            if (train_s is not None and bd_s is not None and train_s + bd_s > 0)
            else None)

    def _phase(key):
        xs = [t[key] for t in timing_rounds if t[key] is not None]
        return round(sum(xs) / len(xs), 2) if xs else None

    def _total(key):
        xs = [t.get(key) for t in timing_rounds if t.get(key) is not None]
        return round(sum(xs), 1) if xs else None

    def _acc_total(key):
        xs = [a.get(key) for a in acc_rounds if a.get(key) is not None]
        return round(sum(xs), 1) if xs else None

    return {
        "n_rounds_timed":        len(rt),
        "n_bd_evals":            len(bd),
        "round_time_total_s":    train_s,     # 训练 + GM/EM/PM 评估
        "bd_eval_total_s":       bd_s,        # 后门评估（ASR/特征/遗忘/漂移）
        "wall_total_s":          (round(train_s + bd_s, 1)
                                  if train_s is not None and bd_s is not None
                                  else None),
        "bd_eval_fraction":      frac,
        "round_time_mean_s":     round(train_s / len(rt), 2) if rt else None,
        "bd_eval_mean_s":        round(bd_s / len(bd), 2) if bd else None,
        "bd_phase_mean_s": {
            "asr":        _phase("asr_s"),
            "feature":    _phase("feature_s"),
            "forgetting": _phase("forgetting_s"),
            "drift":      _phase("drift_s"),
        },
        # asr 的分项合计（D-047，[TimingASR]）；旧日志没有 → None
        "asr_split_total_s": {
            "main":     _total("asr_main_s"),
            "whitebox": _total("asr_whitebox_s"),
            "stale":    _total("asr_stale_s"),
        },
        # 精度评估的分项合计（D-054，[TimingAcc]）；在 round_time_total_s 之内；旧日志 → None
        "acc_split_total_s": {
            "gm":       _acc_total("acc_gm_s"),
            "em":       _acc_total("acc_em_s"),
            "pm":       _acc_total("acc_pm_s"),
            "pm_stale": _acc_total("acc_pm_stale_s"),
        },
        # S5：轻评估点的耗时合计。**已包含在 round_time_total_s 里**（轻评估在 run_round 的
        # t0→elapsed 之内，edge 轮之间）—— 不要再与 round_time 相加。没开网格 → None。
        "n_light_evals":         len(light_rounds or []),
        "light_eval_total_s":    (round(sum(r["eval_s"] for r in light_rounds
                                            if r.get("eval_s") is not None), 1)
                                  if light_rounds else None),
    }


def _collect_light(lines) -> list:
    """[Light] → light_rounds[]：每个轻评估点一行，带显式的 effective_round（S5）。"""
    return [{c: d.get(c) for c in LIGHT_COLUMNS} for d in collect_kv(lines, "[Light]")]


def _collect_light_edge(lines) -> dict:
    """[LightEdge] → {effective_round: [[edge_id, edge_asr, client_benign, client_malicious,
    pm_acc, em_acc], …]}（紧凑行：最坏的 e10-R20 有 45 点 × 10 edge）。"""
    out = {}
    for d in collect_kv(lines, "[LightEdge]"):
        out.setdefault(d.get("effective_round"), []).append([d.get(c) for c in LIGHT_EDGE_COLUMNS])
    for rows in out.values():
        rows.sort(key=lambda r: (r[0] is None, r[0]))
    return out


def _s6_timing(lines) -> dict:
    """S6a 新增评估点的耗时合计（都已包含在 round_time_total_s 里；没开 → None）。
    post_agg：[PostAgg] 的 eval_s（含其内的冻结列）；frozen：[FrozenASR] 的 eval_s（post / light 两类
    已在前者 / light_eval_total_s 之内，full 类在 [Timing] asr 之后、不在 round_time 里）。"""
    def _tot(tag, phases=None):
        vals = [d.get("eval_s") for d in collect_kv(lines, tag)
                if d.get("eval_s") is not None and (phases is None or d.get("phase") in phases)]
        return round(sum(vals), 1) if vals else None
    return {"post_agg_eval_total_s": _tot("[PostAgg]"), "frozen_eval_total_s": _tot("[FrozenASR]"),
            "ck_eval_total_s": _tot_ck(lines), "edge_ref_total_s": _tot_edge_ref(lines)}


# d_traj / n_flip / n_guard / n_chan 只有 signflip（安慰剂，D-148）打；其余档位与老日志 → None。
BN_FORGE_COLUMNS = ("round", "client", "mode", "n_batches", "d_stats", "t", "d_traj", "n_flip", "n_guard", "n_chan")


def _collect_bn_forge(lines) -> dict:
    """[BNForge] → {columns, rows}：恶意端每次上传一行（BNF / D-144）。没开 → rows = []。"""
    return {"columns": list(BN_FORGE_COLUMNS),
            "rows": [[d.get(c) for c in BN_FORGE_COLUMNS] for d in collect_kv(lines, "[BNForge]")]}


def _tot_edge_ref(lines):
    """方向 2：[TimingEdgeRef] 的 edge_ref_s 合计（参照打分的耗时，在 round_time_total_s 之内）；没开 → None。"""
    vals = [d.get("edge_ref_s") for d in collect_kv(lines, "[TimingEdgeRef]") if d.get("edge_ref_s") is not None]
    return round(sum(vals), 1) if vals else None


def _collect_edge_ref_scores(lines) -> dict:
    """[EdgeRefScore] → {columns, rows}：每个上传一行（方向 2，D-131）。"""
    return {"columns": list(EDGE_REF_SCORE_COLUMNS),
            "rows": [[d.get(c) for c in EDGE_REF_SCORE_COLUMNS] for d in collect_kv(lines, "[EdgeRefScore]")]}


FLTRUST_COLUMNS = ("round", "edge_id", "effective_round", "edge_round", "cid", "ts", "cos", "norm",
                   "g0_norm", "root_loss", "n_clean")


def _collect_fltrust_scores(lines) -> dict:
    """[FLTrust]（D-152：每个边缘轮一行，逐上传的列用 "/" 连接）→ {columns, rows}：展开成每个上传一行。没有 → rows = []。"""
    rows = []
    for d in collect_kv(lines, "[FLTrust]"):
        ids = parse_list(d.get("ids")) or []
        lists = {k: parse_list(d.get(k)) or [] for k in ("ts", "cos", "norm")}
        for i, cid in enumerate(ids):
            per = {k: (v[i] if i < len(v) else None) for k, v in lists.items()}
            rows.append([d.get("round"), d.get("edge_id"), d.get("effective_round"), d.get("edge_round"), cid,
                         per["ts"], per["cos"], per["norm"], d.get("g0_norm"), d.get("root_loss"), d.get("n_clean")])
    return {"columns": list(FLTRUST_COLUMNS), "rows": rows}


def _collect_edge_ref_null(lines) -> dict:
    """[EdgeRefNull] → {columns, rows}：每个边缘轮一行，假客户端的分数解析成列表（零分布）。"""
    rows = []
    for d in collect_kv(lines, "[EdgeRefNull]"):
        rows.append([parse_list(d.get(c)) if c in EDGE_REF_NULL_LISTS else d.get(c) for c in EDGE_REF_NULL_COLUMNS])
    return {"columns": list(EDGE_REF_NULL_COLUMNS), "rows": rows}


def _tot_ck(lines):
    """S6b：[TimingCk] 的 ck_s 合计（在线 c_k 的耗时，在 round_time_total_s 之内）；没开 → None。"""
    vals = [d.get("ck_s") for d in collect_kv(lines, "[TimingCk]") if d.get("ck_s") is not None]
    return round(sum(vals), 1) if vals else None


def _collect_update_geometry(lines) -> dict:
    """[UpdateGeo] → {columns, rows}：每个 (云轮, edge, edge 轮) 一行，列表字段解析成列表（S6a ①）。"""
    rows = []
    for d in collect_kv(lines, "[UpdateGeo]"):
        row = []
        for c in UPDATE_GEO_COLUMNS:
            v = d.get(c)
            row.append(parse_list(v) if c in UPDATE_GEO_LISTS else v)
        rows.append(row)
    return {"columns": list(UPDATE_GEO_COLUMNS), "rows": rows}


def _collect_ck_scores(lines) -> dict:
    """[CkScore] → {columns, rows}：每个被评分的上传更新一行，c 解析成 K 个值的列表（S6b）。"""
    rows = []
    for d in collect_kv(lines, "[CkScore]"):
        rows.append([parse_list(d.get(c)) if c == "c" else d.get(c) for c in CK_SCORE_COLUMNS])
    return {"columns": list(CK_SCORE_COLUMNS), "rows": rows}


def _collect_ck_before(lines) -> dict:
    """[CkBefore] → {columns, rows}：本 edge 轮下发模型（θ_before）的 c_k。"""
    rows = []
    for d in collect_kv(lines, "[CkBefore]"):
        rows.append([parse_list(d.get(c)) if c == "c" else d.get(c) for c in CK_BEFORE_COLUMNS])
    return {"columns": list(CK_BEFORE_COLUMNS), "rows": rows}


def _collect_harden(lines) -> list:
    """[Harden] → harden[]：每次上传前加固一行（round / edge / cfg / steps / diverged_at / loss / 精度 / 秒数）。"""
    return list(collect_kv(lines, "[Harden]"))


def _collect_ccs(lines) -> list:
    """[CCS] edgeK | cur=a/b/… | n_pool=N | status=… | rejected=…：每次 edge 聚合一行，按出现顺序。"""
    out = []
    for d in collect_kv(lines, "[CCS]"):
        out.append({"edge": d.get("edge_id"), "cur": parse_list(d.get("cur")) or [],
                    "n_pool": d.get("n_pool"), "status": d.get("status"),
                    "rejected": parse_list(d.get("rejected")) or [],
                    # D-116 的有限性检查（schema 15）。老日志没有这两列 → None / []
                    "n_valid": d.get("n_valid"), "nonfinite": parse_list(d.get("nonfinite")) or []})
    return out


def _collect_ccs_stop(lines) -> list:
    """[CCSStop] edgeK | n_valid | n | frac | min_valid_frac | nonfinite：有效端占比过低、停止训练的那一次（D-116）。"""
    return [{"edge": d.get("edge_id"), "n_valid": d.get("n_valid"), "n": d.get("n"), "frac": d.get("frac"),
             "min_valid_frac": d.get("min_valid_frac"), "nonfinite": parse_list(d.get("nonfinite")) or []}
            for d in collect_kv(lines, "[CCSStop]")]


def _collect_poison_counts(lines) -> list:
    """[Poison] Round N | client | n_poisoned | n_seen | n_batches（D-141，static 策略每次本地训练一行）
    → 每个恶意端一行累计 {client, reports, n_poisoned, n_seen}，按 client 排序。没有这类行 → []。"""
    acc = {}
    for d in collect_kv(lines, "[Poison]"):
        c = d.get("client")
        if c is None:
            continue
        a = acc.setdefault(int(c), {"client": int(c), "reports": 0, "n_poisoned": 0, "n_seen": 0})
        a["reports"] += 1
        a["n_poisoned"] += int(d.get("n_poisoned") or 0)
        a["n_seen"] += int(d.get("n_seen") or 0)
    return [acc[c] for c in sorted(acc)]


def _collect_harden_agg(lines) -> list:
    """[HardenAgg] → harden_agg[]：{round, unhardened}。哈希按字符串读（十六进制可能长得像数字）。"""
    out = []
    for ln in lines:
        if ln.startswith("[HardenAgg]"):
            m = re.search(r"round=(\d+).*unhardened=([0-9a-f]+)", ln)
            if m:
                out.append({"round": int(m.group(1)), "unhardened": m.group(2)})
    return out


def _collect_post_agg(lines) -> list:
    """[PostAgg] → post_agg_rounds[]：云聚合后评估点（S6a ②）。列同 light_rounds。"""
    return [{c: d.get(c) for c in LIGHT_COLUMNS} for d in collect_kv(lines, "[PostAgg]")]


def _collect_post_agg_edge(lines) -> dict:
    """[PostAggEdge] → {round: [[edge_id, …LIGHT_EDGE_COLUMNS 其余], …]}（以云轮号为键）。"""
    out = {}
    for d in collect_kv(lines, "[PostAggEdge]"):
        out.setdefault(d.get("round"), []).append([d.get(c) for c in LIGHT_EDGE_COLUMNS])
    for rows in out.values():
        rows.sort(key=lambda r: (r[0] is None, r[0]))
    return out


def _collect_frozen(lines) -> list:
    """[FrozenASR] → frozen_rounds[]（S6a ③）；phase = post / light / full。"""
    return [{c: d.get(c) for c in FROZEN_COLUMNS} for d in collect_kv(lines, "[FrozenASR]")]


def _collect_frozen_edge(lines) -> dict:
    """[FrozenASREdge] → {columns, rows}：紧凑行。"""
    return {"columns": list(FROZEN_EDGE_COLUMNS),
            "rows": [[d.get(c) for c in FROZEN_EDGE_COLUMNS]
                     for d in collect_kv(lines, "[FrozenASREdge]")]}


def _collect_edge_detail(lines) -> dict:
    """[EvalDetailEdge] → {round: [[edge_id, margin_p50, benign_asr_p90, yt_clean_benign], …]}。"""
    out = {}
    for d in collect_kv(lines, "[EvalDetailEdge]"):
        out.setdefault(d.get("round"), []).append([d.get(c) for c in EDGE_DETAIL_COLUMNS])
    for rows in out.values():
        rows.sort(key=lambda r: (r[0] is None, r[0]))
    return out


def _collect_client_final(lines) -> dict | None:
    """末个评估点的 [ClientEval]（每 edge 一行，"/" 连接的列）→ 按列拼起来。没有 → None。"""
    rows = collect_kv(lines, "[ClientEval]")
    if not rows:
        return None
    last = max(d.get("round") for d in rows)
    out = {"round": last, "edge_id": []}
    for _, key in CLIENT_FINAL_COLUMNS:
        out[key] = []
    for d in sorted((d for d in rows if d.get("round") == last), key=lambda d: d.get("edge_id")):
        cols = {src: parse_list(d.get(src)) or [] for src, _ in CLIENT_FINAL_COLUMNS}
        n = len(cols["ids"])
        out["edge_id"].extend([d.get("edge_id")] * n)
        for src, key in CLIENT_FINAL_COLUMNS:
            vals = cols[src]
            out[key].extend([bool(v) for v in vals] if key == "malicious" else vals)
    return out


def _vg_on(run: dict) -> bool:
    v = (run or {}).get("virtual_groups")
    return v not in (None, "none", "None", "")


def _collect_client_rounds(lines) -> list:
    """每个评估点的逐客户端 [ClientEval]（D-153：扁平臂按虚拟组读出要逐轮值）→
    [{round, client_id[], malicious[], asr[], acc[], n[]}, …]（按 round、client_id 排序）。没有 → []。"""
    by_round = {}
    for d in collect_kv(lines, "[ClientEval]"):
        r = by_round.setdefault(d.get("round"), [])
        ids = parse_list(d.get("ids")) or []
        mal = parse_list(d.get("mal")) or []
        asr = parse_list(d.get("asr")) or []
        acc = parse_list(d.get("acc")) or []
        n = parse_list(d.get("n")) or []
        for i, cid in enumerate(ids):
            pick = lambda xs: xs[i] if i < len(xs) else None   # noqa: E731
            r.append((cid, bool(pick(mal)), pick(asr), pick(acc), pick(n)))
    out = []
    for rnd in sorted(k for k in by_round if k is not None):
        rows = sorted(by_round[rnd], key=lambda t: t[0])
        out.append({"round": rnd,
                    "client_id": [t[0] for t in rows], "malicious": [t[1] for t in rows],
                    "asr": [t[2] for t in rows], "acc": [t[3] for t in rows], "n": [t[4] for t in rows]})
    return out


def _collect_dumps(lines) -> dict:
    """[Dump] → {logits: {count, bytes, dir}, snapshots: [...], errors: [...]}（相对路径）。"""
    logits = {"count": 0, "bytes": 0, "dir": None}
    sketch = {"count": 0, "bytes": 0, "dir": None}      # S6a ①：CountSketch 草图（每云轮一个 npz）
    snaps, errors = [], []
    for ln in lines:
        d = parse_kv(ln, "[Dump]")
        if d is None:
            continue
        # sha 是十六进制串，可能长得像数字（同 [Checksum]）→ 从原文取，不走 kvline 的类型推断
        m = RE_DUMP_SHA.search(ln)
        d["sha"] = m.group(1) if m else None
        if d.get("error") is not None:
            errors.append({"round": d.get("round"), "kind": d.get("kind"), "error": d.get("error")})
            continue
        if d.get("kind") == "logits":
            logits["count"] += 1
            logits["bytes"] += int(d.get("bytes") or 0)
            logits["dir"] = str(d.get("path", "")).rsplit("/", 1)[0] or None
        elif d.get("kind") == "sketch":
            sketch["count"] += 1
            sketch["bytes"] += int(d.get("bytes") or 0)
            sketch["dir"] = str(d.get("path", "")).rsplit("/", 1)[0] or None
        elif d.get("kind") == "snapshot":
            snaps.append({"round": d.get("round"), "path": d.get("path"),
                          "bytes": d.get("bytes"), "sha": d.get("sha")})
    return {"logits": logits, "sketch": sketch, "snapshots": snaps, "errors": errors}


def _collect_gpu_mem(lines) -> dict | None:
    """[GPUMem]（D-052）→ {peak_mib, n_samples}。peak 是进程启动以来的累计峰值，取最大值。

    没有这一行（CPU 上跑、旧日志）→ None，**不是 0**：「没量」≠「不占显存」。
    """
    peaks = [d.get("peak_mib") for d in collect_kv(lines, "[GPUMem]")]
    peaks = [float(p) for p in peaks if p is not None]
    if not peaks:
        return None
    return {"peak_mib": max(peaks), "n_samples": len(peaks)}


def collect(log_text: str) -> dict:
    lines = log_text.splitlines()

    rounds = [{
        "round":               int(m.group(1)),
        "global_asr":          _opt(m.group(2)),
        "edge_asr":            _opt(m.group(3)),
        "local_benign_asr":    _opt(m.group(4)),
        "same_edge_asr":       _opt(m.group(5)),
        "diff_edge_asr":       _opt(m.group(6)),
        "local_malicious_asr": _opt(m.group(7)),
    } for m in RE_BD.finditer(log_text)]

    run = _collect_run_info(log_text, lines)
    acc_rounds = _collect_acc(lines)
    _merge_side_columns(rounds, lines, ROUND_SIDE_COLUMNS)
    for row in rounds:                                  # "a/na/b" → [a, None, b]
        row["cls_asr"] = parse_list(row.get("cls_asr"))
    _merge_side_columns(acc_rounds, lines, ACC_SIDE_COLUMNS)
    # 十六进制串可能长得像数字（全是数字、或形如 1234e5678901），不走 kvline 的类型推断
    checksums = [{"round": int(m.group(1)), "global": m.group(2)}
                 for m in RE_CHECKSUM.finditer(log_text)]
    checksums_w = [{"round": int(m.group(1)), "global": m.group(2)}
                   for m in RE_CHECKSUM_W.finditer(log_text)]

    final_pm = RE_FINAL_PM.search(log_text)
    final_acc = dict(acc_rounds[-1]) if acc_rounds else {}
    light_rounds = _collect_light(lines)
    final_acc["final_pm_weighted"] = float(final_pm.group(1)) if final_pm else None

    admitted = _collect_decisions(log_text)

    mal_rounds, by_client = _collect_participation(log_text, run["malicious_ids"])

    client_failures = [{"client_id": int(m.group(1)), "error": m.group(2).strip()[:200]}
                       for m in RE_CLIENT_FAIL.finditer(log_text)]
    for m in RE_EDGE_DROP.finditer(log_text):
        client_failures.append({"edge_id": int(m.group(1)),
                                "dropped": _int_list(m.group(3))})

    errors = [ln.strip() for ln in lines if RE_ERR.match(ln.strip())][:5]

    per_edge_rounds = _collect_per_edge(log_text)
    per_edge_final = (per_edge_rounds[max(per_edge_rounds)]
                      if per_edge_rounds else [])
    drift_rounds = _collect_drift(log_text)
    timing_rounds = _collect_timing(log_text)
    per_edge_acc_rounds = _collect_per_edge_acc(log_text)
    # 末轮快照取**有 pm_acc 的最后一轮**：em_acc 每轮都有，pm_acc 只在评估轮有，
    # 直接取 max(round) 往往落在一个 pm_acc 全是 None 的轮上。
    _pm_rounds = [r for r, v in per_edge_acc_rounds.items()
                  if any(e["pm_acc"] is not None for e in v)]
    per_edge_acc_final = (per_edge_acc_rounds[max(_pm_rounds)] if _pm_rounds
                          else (per_edge_acc_rounds[max(per_edge_acc_rounds)]
                                if per_edge_acc_rounds else []))

    return {
        "schema_version": SCHEMA_VERSION,
        "run": run,
        "rounds": rounds,
        "final": rounds[-1] if rounds else None,
        # 逐 edge 传播路径（Experiment 3）：{round: [per-edge...]} + 末轮快照
        "per_edge_rounds": per_edge_rounds,
        "per_edge_final": per_edge_final,
        # 漂移曲线（Experiment 3C）：drift_eval=true 才有；否则空
        "drift_rounds": drift_rounds,
        "drift_final": drift_rounds[-1] if drift_rounds else None,
        "acc_rounds": acc_rounds,
        "final_acc": final_acc,
        # 逐 edge 精度（后门的干净精度代价是逐 edge 的，全局均值会把它摊平）
        "per_edge_acc_rounds": per_edge_acc_rounds,
        "per_edge_acc_final": per_edge_acc_final,
        # 墙钟拆分（标定用）：round_time 不含后门评估，两者要相加，见 RE_ROUND_TIME
        "timing_rounds": timing_rounds,
        # A15：每轮全局权重的 sha256 前 12 位 —— 同 seed 两次 run 逐轮对得上才算确定性
        "checksums": checksums,
        "checksums_w": checksums_w,
        "timing_summary": {**_timing_summary(acc_rounds, timing_rounds, light_rounds),
                           **_s6_timing(lines)},
        # 真实显存峰值（一卡多跑按它定 K，D-052）；没有 GPU / 旧日志 → null
        "gpu_mem": _collect_gpu_mem(lines),
        # S9：逐 edge 的分布量（紧凑行）+ 末个评估点的逐客户端值 + 存盘 manifest
        "per_edge_detail_columns": list(EDGE_DETAIL_COLUMNS),
        "per_edge_detail_rounds": _collect_edge_detail(lines),
        "client_final": _collect_client_final(lines),
        # 逐评估点的逐客户端值每 run 约 +540 KB（超出 S9 的体积预算）→ 只给开了 virtual_groups 的平铺臂（N-023 的 F 臂要它）；其余 []
        "client_rounds": _collect_client_rounds(lines) if _vg_on(run) else [],
        "dumps": _collect_dumps(lines),
        # S5：轻评估点（网格点落在 edge 轮之间）单独成表 —— rounds[] / acc_rounds[] 按云轮号当键，
        # 混进去会被 _merge_side_columns / instrumentation_check 等按轮覆盖。没开网格 → [] / {}。
        "light_rounds": light_rounds,
        "per_edge_light_columns": list(LIGHT_EDGE_COLUMNS),
        "per_edge_light_rounds": _collect_light_edge(lines),
        # S6a（schema 10）：①逐更新几何（紧凑）②云聚合后评估点 ③冻结触发器列。都是独立的表，不进 rounds[]。
        "update_geometry": _collect_update_geometry(lines),
        "ck_scores": _collect_ck_scores(lines),
        "ck_before": _collect_ck_before(lines),
        "post_agg_rounds": _collect_post_agg(lines),
        # 阶段三 SA1（schema 12）：上传前加固的逐次记录 + P1 的闸（没洗过的上传物聚合后的短哈希）
        "harden": _collect_harden(lines),
        "harden_agg": _collect_harden_agg(lines),
        # D-141：static 策略的逐恶意端投毒计数（「真的投了毒」的直接证据）
        "poison_counts": _collect_poison_counts(lines),
        # 阶段三 SA-C（schema 13）：CCS 每次 edge 聚合的聚类判决（本轮有谁 + 剔了谁）
        "edge_ref_scores": _collect_edge_ref_scores(lines),
        "fltrust_scores": _collect_fltrust_scores(lines),
        "bn_forge_events": _collect_bn_forge(lines),
        "edge_ref_null": _collect_edge_ref_null(lines),
        "ccs_decisions": _collect_ccs(lines),
        "ccs_stop": _collect_ccs_stop(lines),
        "per_edge_post_agg_rounds": _collect_post_agg_edge(lines),
        "frozen_rounds": _collect_frozen(lines),
        "frozen_edge_rounds": _collect_frozen_edge(lines),
        "admitted": admitted,
        # 只对有客户端级判决的防御求均值；坐标类（admitted=None）不参与，
        # 全是坐标类或无防御时结果是 None —— 0 会被误读成「全部被剔除」。
        "admitted_count_mean": _mean_admitted(admitted),
        # 被防御剔除过的 client_id 汇总（TPR/FPR 的原料）
        "rejected_ids": sorted({i for a in admitted for i in (a["rejected"] or [])}),
        "malicious_selected_rounds": mal_rounds,
        "n_malicious_participations": len(mal_rounds),
        "malicious_participation_by_client": by_client,
        "client_failures": client_failures[:20],
        "errors": errors,
        "log_tail": lines[-40:],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("log", help="集群 run 的日志文件")
    ap.add_argument("-o", "--out", required=True, help="输出 metrics.json 路径")
    args = ap.parse_args()

    text = Path(args.log).read_text(errors="replace")
    metrics = collect(text)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(metrics, indent=2, ensure_ascii=False))

    run, f, fa = metrics["run"], metrics["final"], metrics["final_acc"]
    print(f"[collect] {out}  ({out.stat().st_size / 1024:.1f} KB)")
    prov = run.get("provenance") or {}
    ov = run.get("cli_overrides")
    print(f"[collect] provenance: protocol={prov.get('protocol')} git={prov.get('git')} "
          f"config_sha={prov.get('config_sha')} run_id={prov.get('run_id')} "
          f"cli_overrides={'n/a' if ov is None else len(ov)}")
    print(f"[collect] run: config={run['config_path']} method={run['method']} "
          f"attack={run['attack']} defense={run['defense']} n_rounds={run['n_rounds']}")
    print(f"[collect] 设定: client_fraction={run['client_fraction']} "
          f"poison_ratio={run['poison_ratio']} n_clients={run['n_clients']} "
          f"n_edges={run['n_edges']} edge_rounds={run['edge_rounds']} "
          f"n_malicious={run['n_malicious']} "
          f"forced_participation={run['forced_participation']} arch={run['arch']}")
    if f:
        print(f"[collect] final round {f['round']}: GM_ASR={f['global_asr']:.3f} "
              f"local_benign={f['local_benign_asr']:.3f} "
              f"local_malicious={f['local_malicious_asr']:.3f}")
    else:
        print("[collect] 日志里没有后门评估行 —— 攻击可能根本没跑起来", file=sys.stderr)
    if fa:
        print(f"[collect] final acc: GM={fa.get('gm_acc')} EM={fa.get('em_acc')} "
              f"PM={fa.get('pm_acc')} final_PM_weighted={fa.get('final_pm_weighted')}")

    # 参与度：这是「接线是否生效」最直接的一个数，和 n_rounds 一起打出来才有意义
    n_part, n_rounds = metrics["n_malicious_participations"], run["n_rounds"]
    if run["malicious_ids"]:
        flag = "" if (n_rounds and n_part == n_rounds) else "  ← 与 n_rounds 不符，请核对 Q"
        print(f"[collect] malicious {run['malicious_ids']} 参与 {n_part}/{n_rounds} 轮{flag}")
        # 注意：恶意端每轮都参与在本仓库是**预期**的 —— 集群的 select_clients 强制
        # 把恶意端固定选进每一轮（force-inclusion），所以 frac<1 也全参与，不是配置漂移。
        # （曾在此处按「均匀抽样」误判成 fraction≈1.0，被 r47/r79 原始日志证伪，已删。）
    if metrics["client_failures"]:
        print(f"[collect] ⚠ {len(metrics['client_failures'])} 条客户端失败/丢弃记录，"
              f"见 json.client_failures", file=sys.stderr)
    if metrics["errors"]:
        print(f"[collect] {len(metrics['errors'])} 个错误行，见 json.errors", file=sys.stderr)


if __name__ == "__main__":
    main()
