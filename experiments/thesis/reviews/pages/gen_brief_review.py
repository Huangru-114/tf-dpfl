"""简报审阅页（块号 br1）+ 出处对照表 + 群消息文本（中 / 英）。2026-12-05。

每条信息：简报里的说法 → 出处（仓库文件）→ 仓库里的记录值 → 核对方式 → 结论。
核对方式：
  [重算]  本会话直接读 json / metrics 重算，数字与简报一致或差别已写明；
  [记录]  对照 FACTCHECK.md / FINDINGS.md / DECISIONS.md 里已核过的条目，本会话没有重算；
  [结构]  检查文件、登记表或目录是否存在。
用法：python3 gen_brief_review.py <data.js 输出路径>
"""
import sys, os
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))        # experiments/thesis

M_RECOMP, M_REC, M_STRUCT = "重算", "记录", "结构"

# (id, 组, 简报里的说法 zh, en, 出处, 仓库里的记录值, 方式, 结论('ok'|'note'), 说明 / 已做的修正)
CLAIMS = [
 ("C01", "设定", "CIFAR-10、ResNet-10、FedRep；4 个边缘 × 25 个客户端；10 个恶意客户端（Bad-PFL，投毒率 0.2）；300 个有效轮；3 个种子（42–44）。",
  "CIFAR-10, ResNet-10, FedRep; 4 edge servers × 25 clients; 10 malicious clients (Bad-PFL, poisoning ratio 0.2); 300 effective rounds; 3 seeds (42–44).",
  "论文 4.4 节设置表（`04_methodology.tex` 的 `tab:experimental_setup`）；`experiments/attack/hfl-mechanism/base.yaml`；`experiments/defense/edge-native/registry.yaml` 各组的 `set:`",
  "base.yaml：n_clients 100、n_malicious 10、poison_ratio 0.2、edge_rounds 5、n_rounds 60（= 300 有效轮）；`n_edges` 在 base 里是 2，4 个边缘由各组 `set:` 覆盖（TBH、MED、ATK 等都写 4）",
  M_STRUCT, "ok", "base.yaml 的默认边缘数是 2，主设定的 4 是各组覆盖的，这不是矛盾。"),
 ("C02", "设定", "每个运行固定 4 核时，结果逐位可复现。",
  "With exactly 4 CPU cores per run, results are bit-reproducible.",
  "`CLAUDE.md` 陷阱 #20（F-045 / F-047）；论文 4.4 节",
  "确定性算子下，同配置同种子、不同节点的 checksum 逐轮相同；CPU 核数不同则 checksum 不同",
  M_REC, "note", "**已修正**：原简报写「逐位可复现」，漏了「每个运行恰好 4 核」这个前提，现在写进去了。"),
 ("C03", "设定", "与官方实现对照找出 24 处差异：修正 14 处，有意保留 10 处。",
  "Checked against the official implementation: 24 differences, 14 resolved, 10 kept deliberately.",
  "`experiments/attack/hfl-mechanism/AUDIT.md`（A01–A16、A22–A29 的状态列）；`FACTCHECK.md` 4-S17",
  "重算：这 24 行里 14 行 `done`、10 行 `deviate`，保留的是 A04、A07、A08、A09、A10、A11、A12、A13、A23、A26，与论文表 4.x 一致",
  M_RECOMP, "ok", "AUDIT.md 全表共 29 行（含 A17–A21 的核查项），24 是其中真正的差异行。"),
 ("C04", "发现 1", "植入：攻击者一开始投毒，所在边缘的良性客户端立刻饱和，与训练阶段无关（起点第 20 到 180 个有效轮）；高出触发器底线 0.61–0.96。",
  "Implantation: the benign clients of the attacker edge saturate as soon as poisoning starts, at every stage of training (start points 20 to 180); peak 0.61–0.96 above the trigger floor.",
  "`FACTCHECK.md` 5.2-05、5.2-06（`harness/thesis_figures.py:data_gating`）；`experiments/attack/hfl-mechanism/analysis/g5_verdict.json`",
  "FACTCHECK：重算最小值 0.6145（每个起点、每个种子）；受害边缘 0.02–0.20。g5_verdict 的 `per_run` 是全部良性端池化的峰值（0.14–0.25），与「攻击者边缘 0.61–0.96」不是同一个量",
  M_REC, "ok", "两个量不要混：0.61–0.96 是攻击者所在边缘的良性端，0.14–0.25 是所有良性端池化。简报只用前者。"),
 ("C05", "发现 1", "触发器底线本身很低（0.04–0.10）。",
  "The trigger floor itself is low (0.04–0.10).",
  "`experiments/attack/hfl-mechanism/analysis/flr_verdict.json`；`FACTCHECK.md` 5.2-01、5.2-02",
  "随机分配池化 0.04–0.10；主划分有毒 0.996 / 0.997 / 0.997，不投毒 0.095 / 0.058 / 0.055；判定标签 `not_negligible`（单个边缘的底线随目标类占比上升，最高约 0.20）",
  M_REC, "note", "「0.04–0.10」对随机分配池化成立，主划分是 0.055–0.095，都在这个范围内；单个边缘最高到 0.20，简报没写，这一点已在论文 5.1.1 里。"),
 ("C06", "发现 2", "每次云聚合灌入 0.13–0.27 的攻击成功率，边缘内训练在下一次聚合前洗掉 0.11–0.22。",
  "Each cloud aggregation injects 0.13–0.27 of ASR; training inside an edge washes out 0.11–0.22 before the next one.",
  "`experiments/attack/hfl-mechanism/analysis/g1_verdict.json` 的 `3C`（五个格）；论文表 5.2",
  "重算（三个种子均值）：灌入 0.197 / 0.268 / 0.180（机构式 R = 5 / 10 / 20）、0.228 / 0.130（随机 R = 10 / 20）；每周期洗掉 0.166 / 0.223 / 0.138 / 0.177 / 0.111；R = 20 的随机格标签是 `user_decides`（种子 44 的洗掉速率 0.0049 < 0.005）",
  M_RECOMP, "ok", "范围正好是五格的最小到最大。"),
 ("C07", "发现 2", "净值为正，受害边缘从 0.03–0.08 升到 0.85–0.98（R = 10，机构式划分）。",
  "The net is positive; the victim edges rise from 0.03–0.08 to 0.85–0.98 (R = 10, institution-style partition).",
  "`FACTCHECK.md` 5.2-09（`harness/thesis_figures.py:data_sawtooth`）",
  "重算：第 5 个有效轮 0.03–0.08，第 300 个有效轮 0.85–0.98；攻击者边缘第一个评估点 0.76–1.00",
  M_REC, "ok", ""),
 ("C08", "发现 3", "攻击者停止后，ASR 降到 0.5 以下平均需要 32 个有效轮（分层）/ 40（不分层）。",
  "After the attackers stop, ASR takes 32 effective rounds on average (hierarchical) / 40 (flat) to fall below 0.5.",
  "`harness/durability.py`；`FACTCHECK.md` 5.1-c",
  "重算：分层 25 / 10 / 60（均值 31.7），不分层 35 / 55 / 30（均值 40）。种子 43 分层在最后投毒云轮是 0.415、下一云轮 0.607，所以这个数依赖周期相位",
  M_RECOMP, "note", "三个种子之间 10–60，分辨率很低；论文 5.1.4 已写明相位依赖。"),
 ("C09", "发现 3", "105–150 轮后仍剩停止时超出底线部分的约 0.15–0.17。",
  "About 0.15–0.17 of the excess over the floor remains after 105–150 rounds.",
  "`experiments/attack/hfl-mechanism/analysis/decay_verdict.json`；`FACTCHECK.md` 5.2-18、5.2-23；`DECISIONS.md` D-076",
  "重算：受害边缘 retention 0.1554 / 0.1521 / 0.1707；攻击者边缘良性端窗口均值 0.213 / 0.145 / 0.216。**判定标签是 `user_decides`**（超出量介于 0.05 与 0.1 之间，规则留给作者判断），论文写的「退回底线」是作者的判断（D-076）",
  M_RECOMP, "note", "**已修正**：简报里这条原来没说判定标签；现在在可信度一栏注明「预注册规则留给我们判断」。"),
 ("C10", "发现 3", "分层并不比不分层更持久。",
  "The hierarchy does not prolong the backdoor.",
  "论文 5.1.4；`FACTCHECK.md` 5.2 系列；`experiments/attack/hfl-mechanism/analysis/flat_verdict.json`",
  "剩余比例：不分层 0.23（0.18–0.31），分层 0.26（0.22–0.31），分层多保留 0.01–0.05；持续时间 32 对 40",
  M_REC, "note", "三个种子下这个差别分不出来，所以说法是「不更持久」，不是「更不持久」。"),
 ("C11", "发现 4", "分散布点下边缘与全局视角的 AUROC 相同（权重范数 0.78 对 0.77）；集中布点下边缘更差（0.65 对 0.79）。",
  "With dispersed attackers the edge and global views separate attackers equally (weight-norm AUROC 0.78 vs 0.77); with concentrated attackers the edge view is worse (0.65 vs 0.79).",
  "`g1_verdict.json` 的 `cells`（`norm_w` 的 `edge` 与 `global_matched`）；`FACTCHECK.md` 5.2o-3、5.2o-6",
  "重算（三个种子均值，R = 10，机构式划分）：分散 0.783 / 0.766；集中 0.654 / 0.790",
  M_RECOMP, "ok", ""),
 ("C12", "发现 4", "最好的信号是上传的批归一化统计量的变化（AUROC 0.90–0.91），但攻击者原则上可以免费伪造（推断，未测）。",
  "The best signal is the change in uploaded batch-normalization statistics (AUROC 0.90–0.91), which an attacker could in principle forge (inferred, not tested).",
  "`g1_verdict.json` 的 `cells`（`norm_s`）；`FACTCHECK.md` 5.2o-5；论文 4.3.1 的 D3",
  "重算：分散布点 0.904 / 0.905；集中布点 0.657 / 0.823。「可伪造」没有实验，来自「这些统计量不进任何受害者的模型」的代码推断",
  M_RECOMP, "ok", "推断与测量在简报里已分开写。"),
 ("C13", "防御表", "不设防：受害边缘 0.996、攻击者边缘 0.999、分散 0.986。",
  "No defense: victim edges 0.996, attacker edge 0.999, dispersed 0.986.",
  "`experiments/thesis/analysis/defense_balance.json`（`cells`）；论文表 5.5",
  "重算：V 0.996、B0 0.999、P 0.986（分散）；MTA 0.868",
  M_RECOMP, "ok", ""),
 ("C14", "防御表", "边缘共享块 B = 1：0.281 / 0.988 / 0.956；精度代价 0.002；三个种子 0.331 / 0.197 / 0.315。",
  "Edge-shared block B = 1: 0.281 / 0.988 / 0.956; accuracy cost 0.002; seeds 0.331 / 0.197 / 0.315.",
  "`defense_balance.json`；`experiments/defense/edge-native/analysis/supp_verdict.json` 的 `d1.report`",
  "重算：V 0.3308 / 0.1966 / 0.3151（均值 0.281），B0 0.988，P 0.956；逐种子配对精度降 −0.002 / 0.001 / 0.006（均值 0.0016）；降幅 0.715（达标）",
  M_RECOMP, "ok", "逐种子精度降里有一个是负的（种子 42 精度反而略升）。"),
 ("C15", "防御表", "上传前加固：0.587 / 0.982 / 0.713（单种子）；精度代价 0.012；三个种子降 0.48 / 0.52 / 0.23，平均 0.41（未达标）。",
  "Pre-upload hardening: 0.587 / 0.982 / 0.713 (one seed); accuracy cost 0.012; reductions 0.48 / 0.52 / 0.23, mean 0.41 (below goal).",
  "`defense_balance.json`；`experiments/defense/edge-native/analysis/h1_pre_verdict.json`；`p1_dist_verdict.json`",
  "重算：V 0.5189 / 0.4745 / 0.7686（均值 0.587），降 0.476 / 0.522 / 0.228（均值 0.409 < 0.5）；B0 均值 0.9825（四舍五入 0.982 或 0.983）；精度降 0.0086 / 0.0127 / 0.0145（均值 0.0119）；分散布点只有种子 42：P 0.713，精度降 0.030",
  M_RECOMP, "ok", "三个种子里只有种子 43 达到 0.5。"),
 ("C16", "防御表", "加固：每个运行 3.7 GPU 小时，训练时间约 +116%（三个种子 113–122%）。",
  "Hardening: 3.7 GPU hours per run; training time about +116% (113–122% over the seeds).",
  "`experiments/defense/edge-native/results/P2/P1`、`H1` 的 `metrics.json`（`harden[].seconds`、`timing_summary.round_time_total_s`）；`FINDINGS.md` F-103",
  "重算：加固时间 3.55 / 3.85 / 3.72 小时（均值 3.71）；轮时间对 SNAP 对照 +116%（种子 42）/ +113%（种子 43）/ +122%（种子 44）",
  M_RECOMP, "note", "**已修正**：论文 4.3.3 与 FINDINGS 的 +116% 是种子 42 的单个数；三个种子是 113–122%。简报和群消息写「约 +116%（113–122%）」。论文是否改，请你定。"),
 ("C17", "防御表", "参照过滤：0.536 / 0.781 / 0.607；精度代价 0.021；降 0.46，两项都略未达标；GPU 0.24 小时。与 B = 1 合用：0.184 / 0.800 / 0.622，精度 0.015。",
  "Reference filtering: 0.536 / 0.781 / 0.607; accuracy cost 0.021; reduction 0.46, slightly below both goals; 0.24 GPU hours. With B = 1: 0.184 / 0.800 / 0.622, accuracy 0.015.",
  "`defense_balance.json`；`results/P2/ERF/*.metrics.json`（`timing_summary.edge_ref_total_s`）",
  "重算：V 0.440 / 0.553 / 0.615（均值 0.536，降 0.460）；B0 0.781；P 0.607；精度降 0.0208 / 0.0256 / 0.0162（均值 0.0209）；计算 0.241–0.250 小时；+B = 1：V 0.184、B0 0.8005、P 0.622、精度 0.0152",
  M_RECOMP, "note", "**已修正**：原简报没写过滤自己的降幅 0.46 < 0.5 与精度 0.021 > 0.02，现在写进去。注意仓库里 ERF 判定用的是另一套门槛（「只有共享块开 + 分散」一格过），简报用的是论文 4.7 的统一目标。"),
 ("C18", "防御表", "边缘层 / 云层坐标中位数：受害边缘 0.976 / 0.935，精度代价 0.002 / 0.001；每次聚合只有 2–3 个上传，检验不公平。",
  "Coordinate-wise median at edges / cloud: 0.976 / 0.935, accuracy cost 0.002 / 0.001; only 2–3 uploads per aggregation, so the test is not fair.",
  "`defense_balance.json`；论文 5.4 节；`DECISIONS.md` D-142 / D-143",
  "重算：V 0.976 / 0.935；精度降（配对均值）0.0017 / 0.0009；分散 0.950 / 0.991。D-143 把公平检验（参与率 0.2）改成跑 60 云轮（30 云轮会把中位数效果放大 3–5 倍，F-141）",
  M_RECOMP, "ok", ""),
 ("C19", "防御表", "块数扫描：B = 2 → 0.046（精度代价 0.010，上云 6.3%）；B = 4 → 0.027（0.022，超限，上云 0.04%）；B = 1 上云约 25%。",
  "Block sweep: B = 2 → 0.046 (cost 0.010, 6.3% uploaded); B = 4 → 0.027 (0.022, above the limit, 0.04% uploaded); B = 1 uploads about 25%.",
  "`supp_verdict.json` 的 `d1.report`（`cloud_fraction`）；`defense_balance.json`；论文表 4.2",
  "重算：cloud_fraction 0.2504 / 0.0626 / 0.0004；V 0.046 / 0.027；配对精度降 0.0098 / 0.0218（B = 4 超过 0.02）；降幅 0.950 / 0.969",
  M_RECOMP, "ok", "B = 2 同时满足两项目标，且比 B = 1 效果更强。**已修正**：简报补写了「B = 4 超限」。"),
 ("C20", "边界", "攻击者所在边缘得不到保护（0.99）；一个攻击者就足以破坏所在边缘的保护（0.93–1.00）；分散布点下 B = 1 只从 0.986 降到 0.956。",
  "The attacker edge is not protected (0.99); one attacker breaks the protection of its own edge (0.93–1.00); under dispersed placement B = 1 only lowers 0.986 to 0.956.",
  "`supp_verdict.json` 的 `d2.report`（TBH 组 [9,1,0,0]）；`defense_balance.json`",
  "重算：有 1 个攻击者的边缘 0.931 / 0.999 / 0.941；两个干净边缘 0.246–0.504；攻击者边缘 B0 0.988；分散 P 0.956。TBH 只有 B = 0 与 B = 1 两格",
  M_RECOMP, "ok", "B = 2 的威胁边界没有跑（TBH 只有 k0、k1）。"),
 ("C21", "对照", "统计量聚类（不分层）：五个种子降幅 0.614 / 0.139 / 0.762 / 0.753 / 0.345，均值 0.523；精度代价 0.008–0.016。",
  "Statistics clustering (flat): reductions 0.614 / 0.139 / 0.762 / 0.753 / 0.345 over five seeds, mean 0.523; accuracy cost 0.008–0.016.",
  "`experiments/defense/edge-native/analysis/ccsd5_verdict.json`（`headline`）",
  "重算：与简报逐个相同；均值 0.5228；精度降 0.0081–0.0162；仓库的预注册标签是 `cluster_alone_sufficient`（均值 ≥ 0.5），但 5 个种子里 2 个未达标",
  M_RECOMP, "ok", "论文写的是「刚过线、有两个种子只防住一部分」，与标签不矛盾。"),
 ("C22", "对照", "对抗训练使训练崩溃：精度 0.42 / 0.62 / 0.84（对照约 0.89）；与聚类合用精度降 0.11 / 0.43 / 0.50。",
  "Adversarial training makes training collapse: accuracy 0.42 / 0.62 / 0.84 (control about 0.89); together with clustering the accuracy drops by 0.11 / 0.43 / 0.50.",
  "`ccsd5_verdict.json` 的 `runs.at`、`runs.both`、`runs.off`",
  "重算：at：P 0.133 / 0.128 / 0.092，MTA 0.419 / 0.623 / 0.836；both：MTA 0.783 / 0.461 / 0.390（对照 0.894 / 0.895 / 0.892 → 降 0.11 / 0.43 / 0.50）",
  M_RECOMP, "ok", ""),
 ("C23", "对照", "离线筛选没有候选达标，但在线精度代价低于离线预测。",
  "No offline candidate met the goal, but the online accuracy cost was lower than the offline prediction.",
  "`FINDINGS.md` F-100、F-103；`experiments/defense/edge-native/analysis/p0_s42_screen_tables.md`；`DECISIONS.md` D-108",
  "F-100：36 个候选里 R_H ≥ 0.5 的都过不了精度过滤，`sau-e8-train-high` 离门槛最近（R_H 0.58 / 0.44，精度降 0.032 / 0.023）；F-103：在线 ΔMTA 0.0086（种子 42）。F-103 还指出两者不是同一个量，不能据此说在线代价更小已被证实",
  M_REC, "note", "简报的说法是事实陈述，没有说「在线代价更小已被证实」，措辞已经谨慎。"),
 ("C24", "对照", "参照过滤：离线 AUROC 0.85–0.999，在线只降到 0.536；反馈回路只有单种子；更同质划分上冷启动死锁（无结论）。",
  "Reference filtering: offline AUROC 0.85–0.999 but only 0.536 online; the feedback loop rests on one seed; cold-start deadlock on the more homogeneous partition (no conclusion).",
  "`experiments/defense/edge-native/analysis/edge_ref_probe.json`、`edge_ref_filter_verdict.json`；`FINDINGS.md` F-126、F-128、F-129",
  "AUROC 0.999（集中）/ 0.847（分散）/ 0.998 / 0.904；更同质变体 ≥ 0.895；在线 0.536；相关 0.07（只打分）→ 0.57（过滤，种子 42）；分数早期约后期 2.5 倍、固定阈值、全扔则不更新 → 死锁",
  M_REC, "ok", ""),
 ("C25", "对照", "统计量聚类与对抗训练只在不分层设定做，与主设定不可比；CCS 官方代码跑不起来，我们按其意图复现。",
  "Statistics clustering and adversarial training were run in a flat setting only and are not comparable; the official CCS code does not run, so we followed its intent.",
  "`FINDINGS.md` F-101；论文 4.4 节 `tab:two-settings`",
  "F-101 ①：官方代码本身跑不起来；设定差别（拓扑、BN 统计量、模型、划分）见表",
  M_REC, "note", "**论文里还没有写「官方代码跑不起来」**：简报写了，论文 4.3.4 / 5.3.3 要补一句（见全文评估第二节第 4 条）。"),
 ("C26", "假设", "假设 2「晚开始更难植入」：每个种子只有 5 个起点，攻击者边缘饱和；只能说没有发现依赖（秩相关均值 −0.07）。",
  "Hypothesis 2: only five start points per seed, attacker edge saturated; we can only say that no dependence was found (mean rank correlation −0.07).",
  "`g5_verdict.json`（`overall` = `not_gated`，`rho_peak_mean` −0.0667，`rho_peak_ci` [−0.3, 0.1]，每种子 5 个点）",
  "重算：标签 `not_gated`，摘要「秩相关的 CI 含 0 → 没有证据表明植入受收敛门控」；逐种子 0.1 / 0.0 / −0.3",
  M_RECOMP, "ok", "仓库的标签本身就是「没有证据」，比论文第 6 章草稿的「not supported」更谨慎，二者一致。"),
 ("C27", "假设", "假设 1 的前提：同一边缘内的距离是边缘间的 0.79（机构式划分），更同质变体 0.54，随机分配 1.00。",
  "Premise of Hypothesis 1: the distance within an edge is 0.79 of the distance between edges (institution-style), 0.54 for the more homogeneous variant, 1.00 for random assignment.",
  "`FACTCHECK.md` 4-P3；`experiments/defense/edge-native/REPORT.md:218-220`；论文 4.6 节",
  "同边缘 vs 跨边缘 TV：0.549 vs 0.696（0.79）、0.296 vs 0.547（0.54）、0.610 vs 0.608（1.00）；只看标签分布",
  M_REC, "ok", ""),
 ("C28", "未做", "自适应攻击者、静态基线攻击（BadNets、Blended、DBA）、公平的边缘中位数：没有任何结果；阶段一复现数字未写入论文。",
  "Adaptive attacker, static baseline attacks (BadNets, Blended, DBA) and the fair edge median: no results; the phase-1 reproduction numbers are not yet in the thesis.",
  "`experiments/defense/edge-native/registry.yaml`；`results/P2/` 目录列表；论文 4.5 与 5.4 的红框",
  "登记表：ATKP（4 云轮探路）、ATK（挂 `atkp-ok`）、MEDF（参与率 0.2 × 分散 × B = 1，现 60 云轮）都已登记；**没有任何一组的结果在 `results/P2/` 里**；登记表里没有自适应攻击者；阶段一数字在论文里是红框",
  M_STRUCT, "ok", "结果目录截至 2026-12-05 合并后的分支；实验会话在集群上若已跑完、尚未回传，以集群为准。"),
 ("C29", "未做", "更强 / 更频繁的加固没有做；B = 2 的威胁边界与分散布点没有做；更同质划分上的检测检验没有做。",
  "Stronger or more frequent hardening, B = 2 on the threat boundary and under dispersed placement, and the detection test on the more homogeneous partition have not been done.",
  "`registry.yaml`（`defense.edge_harden` 只出现 `sau-e8-train-high`；TBH 只有 k0、k1；ERPB / ERP 没有范数与余弦分数）；`PLAN.md` §3（`A-every`、`A-cloud`、DATA 未实现）",
  "登记表 94、107 行两处 `edge_harden` 都是 `sau-e8-train-high`；`PLAN.md`：`A-every` / `A-cloud` 未实现；`D-112`：分散布点的加固判 `marginal`，只记录",
  M_STRUCT, "ok", ""),
 ("C30", "时间", "①–③ 按原计划应在 12-06 前接通（计划里自己定的内部时间盒，可调整）。",
  "(1)–(3) were planned to be wired by 6 December (an internal time box set in the plan, adjustable).",
  "`experiments/thesis/PREREG-v2.md` 第七节；`DECISIONS.md` D-135 ④（用户 2026-11-22 拍板）",
  "「攻击基线接线时间盒 2026-12-06，到期没接通的攻击写进局限，不再追」；这是计划里的内部规则，不是学校或导师给的截止日期",
  M_REC, "ok", "论文真正的提交日期不在仓库里，简报没有写。"),
 ("C31", "进度", "论文进度：第 1–5 章已写，第 2 章定稿；第 6 章英文稿在审；摘要（中 / 瑞典语）与附录 A 已有草稿；符号表、致谢、个人信息待填。",
  "Thesis status: Chapters 1–5 written (Chapter 2 approved); Chapter 6 draft under review; abstracts (English / Swedish) and Appendix A drafted; nomenclature, acknowledgments and personal details outstanding.",
  "`experiments/thesis/current-focus.md`；`latex/main.tex`；`latex/Sections/07_appendix.tex`；`FRONTMATTER-GUIDE.md`",
  "第 2 章 `s210f1` 全 ✔（current-focus）；摘要在 main.tex 第 20–75 行；附录 A 在 07_appendix.tex；`\\nomenclature` 仍为空；`00_preamble.tex` 里作者 / 导师 / 考官仍是模板占位",
  M_STRUCT, "ok", "第 1、3 章也已写进 tex（作者点过 ✔），不只第 2 章；简报只写了最关键的一章。"),
]

CHANGES = [c for c in CLAIMS if c[7] == "note"]


def build_cards():
    cards = []
    n_ok = sum(1 for c in CLAIMS if c[7] == "ok")
    n_note = len(CLAIMS) - n_ok
    cards.append(card("A", "怎么看这一页（先看这一条）",
        "块号 br1：简报的出处与核对",
        "这一页把简报（给导师的那份）里的每一条信息拆开，逐条给出<b>出处</b>（仓库文件）、<b>仓库里的记录值</b>和<b>核对结果</b>。"
        "共 %d 条：<b>%d 条一致</b>，<b>%d 条一致但有需要你知道的细节</b>（标「注」）。核对中我改了简报和群消息里的 5 处（涉及 C02、C09、C16、C17、C19，其中 C19 本身一致，只是补写了一句）。没有发现数字不符。"
        "<br><br><b>核对方式有三种</b>：<b>重算</b> = 本会话直接读 json / metrics 文件重新算（大部分防御表、衰减、灌入洗掉、AUROC、块数、边界、聚类都是）；"
        "<b>记录</b> = 对照 FACTCHECK / FINDINGS / DECISIONS 里已核过的条目，本会话没有重算（底线、锯齿首尾、过滤的离线 AUROC 等）；<b>结构</b> = 检查文件、登记表、目录是否存在。"
        "<br><br><b>你要做的</b>：每张卡点 ✔（同意这条按此发给导师）或 ✎（写一句要改什么）。点完以后，我把群消息的中英文定稿。"
        "<br><br><b>同时提醒两件事</b>：① 这份核对只证明「简报的数 = 仓库的记录」，不证明记录本身没有错；记录来自判定脚本，脚本先于数据写好的部分在 FINDINGS 里有标注。"
        "② 「核对」是我做的，不是独立复核，你可以抽查任何一条（每条都给了文件路径）。" % (len(CLAIMS), n_ok, n_note),
        "", [("M", "没有重算的几条", "C04、C05、C07、C10、C23–C25、C27 是对照已核记录，不是我这次重算的；要我重算哪条，告诉我。", "")]))
    for (cid, grp, zh, en, src, val, meth, st, note) in CLAIMS:
        rv = [("ok" if st == "ok" else "M", ("核对：一致" if st == "ok" else "核对：一致，但有细节"),
               "【%s】%s" % (meth, val), "")]
        if note:
            rv.append(("C" if st == "ok" else "M", "说明", note, ""))
        cards.append(card(cid, "%s　%s" % (cid, grp), src, zh, en, rv))
    return cards


# --------------------------------------------------------------- 出处对照表（md）
def write_sources_md(path):
    L = ["# 简报出处与核对（2026-12-05）", "",
         "> 配合 `SUPERVISOR-BRIEF.md` 与群消息（`brief-chat/`）。每条信息：出处、仓库里的记录值、核对方式。",
         "> 核对方式：**重算** = 本会话读 json / metrics 重新算；**记录** = 对照 FACTCHECK / FINDINGS / DECISIONS 已核条目（未重算）；**结构** = 检查文件 / 登记表 / 目录。",
         "> 结论：%d 条一致；其中标「注」的 %d 条有需要知道的细节。核对中改了简报与群消息的 5 处（C02、C09、C16、C17、C19；C19 本身一致，只是补写了一句）。没有数字不符。" % (len(CLAIMS), len(CHANGES)), "",
         "| # | 说法 | 出处 | 仓库里的记录值 | 方式 | 结论 / 说明 |", "|---|---|---|---|---|---|"]
    for (cid, grp, zh, en, src, val, meth, st, note) in CLAIMS:
        L.append("| %s | %s | %s | %s | %s | %s |" % (cid, zh.replace("|", "／"), src.replace("|", "／"), val.replace("|", "／"), meth,
                 ("一致" if st == "ok" else "注") + ("：" + note.replace("|", "／") if note else "")))
    open(path, "w", encoding="utf-8").write("\n".join(L) + "\n")


# --------------------------------------------------------------- 群消息
ZH = """【消息 1/4】项目实验简报（2026-12-05）：分层个性化联邦学习里的后门
设定：CIFAR-10、ResNet-10、FedRep；1 个云服务器 + 4 个边缘服务器（每个 25 个客户端）；10 个恶意客户端（Bad-PFL）；300 个有效轮；3 个种子；每个运行固定 4 核，结果逐位可复现。TensorFlow 重实现，对照官方代码找出 24 处差异：修正 14 处，有意保留 10 处。
主要发现：
1）植入：一开始投毒，攻击者所在边缘的良性客户端立刻饱和，与训练阶段无关（起点第 20–180 个有效轮都一样）。
2）扩散呈锯齿：后门只经云聚合进入干净边缘。每次聚合灌入 0.13–0.27 的攻击成功率，边缘内训练在下一次聚合前洗掉 0.11–0.22，净值为正；受害边缘从 0.03–0.08 升到 0.85–0.98。
3）衰减：攻击者停止后，平均 32 个有效轮降到 0.5 以下（不分层 40）；105–150 轮后仍剩约 15–17%。分层并不比不分层更持久。
4）边缘没有检测优势：分散布点下边缘与全局视角相同（AUROC 0.78 对 0.77）；集中布点下边缘更差（0.65 对 0.79）。最好的信号是上传的批归一化统计量（0.90），但攻击者原则上可以免费伪造它（推断，未测）。

【消息 2/4】防御结果
指标：受害边缘的攻击成功率（不设防 0.996）。目标：降低 ≥ 0.5 且精度代价 ≤ 0.02。
· 边缘共享块 B=1（最后一个残差块不上云）：0.281，精度代价 0.002，不需额外计算，上云量约 25%；三个种子 0.331 / 0.197 / 0.315。达标。
· 留两个块 B=2：0.046（代价 0.010，达标）；B=4：0.027（代价 0.022，超限）。
· 上传前加固（SAU）：0.587（三个种子降 0.48 / 0.52 / 0.23，平均 0.41，未达标）；精度代价 0.012；每个运行 3.7 GPU 小时，训练时间约 +116%（三个种子 113–122%）。
· 参照过滤（边缘干净集）：0.536（降 0.46），精度代价 0.021，两项都略未达标；与 B=1 合用 0.184。
· 坐标中位数：边缘层 0.976、云层 0.935，几乎无效（但每次只有 2–3 个上传，检验不公平）。
边界：只有攻击者集中在一个机构时有效。攻击者所在边缘得不到保护（0.99）；一个攻击者就足以破坏所在边缘的保护（0.93–1.00）；分散布点下 B=1 只从 0.986 降到 0.956。
一句话：边缘服务器的杠杆在机构边界，不在检查单个更新。

【消息 3/4】结论可信度与局限
强：锯齿（3 个种子、5 个格子一致）；B=1 在集中布点下有效（白盒探针排除了「触发器没传过去」）。
中：衰减（用的是旧划分，预注册规则把这一格留给我们判断）；边缘无检测优势（只在轻度同质的划分上测，TV 比 0.79）。
弱：假设 2「晚开始更难植入」（每个种子只有 5 个起点，攻击者边缘饱和，只能说没有发现依赖）；加固（线上只跑了一个配置；分散布点 1 个种子，精度代价 0.030）；参照过滤（离线 AUROC 0.85–0.999，线上只降到 0.536）。
对照方法：统计量聚类、对抗训练只在不分层设定做，与主设定不可比；CCS 官方代码跑不起来，我们按其意图复现。
范围：一个数据集、一个网络、一种个性化方法、一种主攻击、一个拓扑。
尚未做：自适应攻击者；较弱攻击（BadNets / Blended / DBA）；公平的边缘中位数（参与率 0.2）；阶段一复现数字尚未写入论文；更强或更频繁的加固；B=2 的威胁边界与分散布点；更同质划分上的检测检验；第二个数据集或网络。

【消息 4/4】需要导师定的 4 件事
1）加固怎么定位：作为「提出的防御」，还是「部分有效 / 未达标的结果」？
2）B=1 还是 B=2 做主推：B=2 同样达标、效果更强（0.046），但只有 B=1 做过威胁边界、分散布点和白盒探针。
3）补哪些实验：自适应攻击者、BadNets / Blended / DBA、公平中位数，按原计划应在 12-06 前接通（这是计划里自己定的内部时间盒，可以调整）；更强加固、B=2 补测、第二个数据集是否做。
4）论文结构：现在是 6 章，讨论并入第 6 章；是否需要单独的讨论章。
论文进度：第 1–5 章已写，第 6 章英文稿在审，摘要（中 / 瑞典语）与附录 A 已有草稿。
"""

EN = """[Message 1/4] Experiment brief (5 Dec 2026): backdoors in hierarchical personalized federated learning
Setting: CIFAR-10, ResNet-10, FedRep; one cloud server + 4 edge servers (25 clients each); 10 malicious clients (Bad-PFL); 300 effective rounds; 3 seeds; each run on exactly 4 CPU cores, so results are bit-reproducible. TensorFlow reimplementation checked against the official code: 24 differences, 14 resolved, 10 kept deliberately.
Main findings:
1) Implantation: as soon as poisoning starts, the benign clients of the attacker edge saturate, at every stage of training (start points 20 to 180 effective rounds).
2) Spread is a sawtooth: the backdoor enters clean edges only through cloud aggregation. Each aggregation injects 0.13-0.27 of attack success rate (ASR), training inside an edge washes out 0.11-0.22 before the next one, the net is positive, and the victim edges rise from 0.03-0.08 to 0.85-0.98.
3) Decay: after the attackers stop, ASR takes 32 effective rounds on average to fall below 0.5 (flat: 40); about 15-17% of the excess over the floor remains after 105-150 rounds. The hierarchy does not prolong it.
4) No detection advantage at the edge: with dispersed attackers the edge and global views are equal (AUROC 0.78 vs 0.77); with concentrated attackers the edge view is worse (0.65 vs 0.79). The best signal is the change in uploaded batch-normalization statistics (0.90), which an attacker could in principle forge at no cost (inferred, not tested).

[Message 2/4] Defense results
Metric: ASR in the victim edges (no defense: 0.996). Goal: reduction >= 0.5 and accuracy cost <= 0.02.
- Edge-shared block B=1 (last residual block stays at the edge): 0.281, accuracy cost 0.002, no extra compute, about 25% of the body uploaded; seeds 0.331 / 0.197 / 0.315. Meets the goal.
- Two blocks, B=2: 0.046 (cost 0.010, meets the goal); B=4: 0.027 (cost 0.022, above the limit).
- Pre-upload hardening (SAU): 0.587 (reductions 0.48 / 0.52 / 0.23 over the three seeds, mean 0.41, below the goal); accuracy cost 0.012; 3.7 GPU hours per run, training time about +116% (113-122% over the seeds).
- Reference filtering (edge clean set): 0.536 (reduction 0.46), accuracy cost 0.021, slightly below both goals; 0.184 together with B=1.
- Coordinate-wise median: 0.976 at the edge layer, 0.935 at the cloud layer, almost no effect (but only 2-3 uploads per aggregation, so the test is not fair).
Boundary: they work only when the attackers sit in one institution. The attacker edge is not protected (0.99); a single attacker breaks the protection of its own edge (0.93-1.00); under dispersed placement B=1 only lowers 0.986 to 0.956.
In one sentence: the leverage of an edge server lies at the institutional boundary, not in inspecting individual updates.

[Message 3/4] How far the conclusions can be trusted, and limits
Strong: the sawtooth (consistent over 3 seeds and 5 cells); B=1 under concentrated placement (a white-box probe rules out a non-transferring trigger).
Medium: decay (older partition; the pre-registered rule left this cell to our judgment); no edge detection advantage (tested only on mildly homogeneous partitions, TV ratio 0.79).
Weak: Hypothesis 2 "an attack that begins late is harder to implant" (only 5 start points per seed, attacker edge saturated, so we can only say no dependence was found); hardening (one configuration run online; dispersed placement has one seed and an accuracy cost of 0.030); reference filtering (offline AUROC 0.85-0.999 but only 0.536 online).
Comparators: statistics clustering and adversarial training were run in a flat setting only and are not comparable with the main setting; the official CCS code does not run, so we followed its intent.
Scope: one dataset, one network, one personalization method, one main attack, one topology.
Not yet done: adaptive attacker; weaker attacks (BadNets / Blended / DBA); fair edge median (participation 0.2); phase-1 reproduction numbers are not yet in the thesis; stronger or more frequent hardening; B=2 on the threat boundary and under dispersed placement; detection test on the more homogeneous partition; a second dataset or network.

[Message 4/4] Four decisions needed from the supervisor
1) How to position pre-upload hardening: a proposed defense, or a partial / below-goal result?
2) B=1 or B=2 as the headline: B=2 also meets the goal with a stronger effect (0.046), but only B=1 has the threat-boundary, dispersed and white-box tests.
3) Which experiments to add: adaptive attacker, BadNets / Blended / DBA and the fair median were planned to be wired by 6 Dec (an internal time box set in the plan, adjustable); whether to do stronger hardening, B=2 follow-ups and a second dataset.
4) Thesis structure: six chapters now, with the discussion folded into Chapter 6; is a separate discussion chapter wanted?
Thesis status: Chapters 1-5 written, Chapter 6 draft under review, abstracts (English / Swedish) and Appendix A drafted.
"""

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "data.js"
    write(out, build_cards(), [])
    write_sources_md(os.path.join(ROOT, "SUPERVISOR-BRIEF-SOURCES.md"))
    d = os.path.join(ROOT, "brief-chat")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "brief-zh.txt"), "w", encoding="utf-8").write(ZH)
    open(os.path.join(d, "brief-en.txt"), "w", encoding="utf-8").write(EN)
    print(len(CLAIMS), "claims;", len(CHANGES), "with notes;", "zh chars", len(ZH), "en chars", len(EN))
