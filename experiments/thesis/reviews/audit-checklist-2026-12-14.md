# 论文彻底审查清单（2026-12-14，按 Ahmed 的要求）

> 对象：分支 `claude/project-thread-xzx605` 上的 `experiments/thesis/latex/`（= 12-14 FLTrust 版，见第 0 节）。
> 页码 = 今天这一版编译出来的**印刷页码**（145 页 PDF）。图表号 = 现在 PDF 里的编号。
> 路径缩写：`M/` = `experiments/attack/hfl-mechanism/`，`E/` = `experiments/defense/edge-native/`，`T/` = `experiments/thesis/`，`h/` = `harness/`。
> 每一项打勾的标准：**论文里的字 = 来源里的数 / 原文里的话**，而且措辞的强度（「证明」「表明」「可能」）配得上来源的强度（预注册判定 / 探索性 / 单种子）。

---

## 0. 今天已经用机器核过的（你不用重做，只需知道）

| 核对 | 结果 |
|---|---|
| 最新版是哪一份 | 共享文件夹里 12-12 → 12-13 格式 → 12-13 种子 44 → 12-14 FLTrust 四次增量，**最后一次的 `05` / `06` / 图 5.18 与分支逐字节相同**；`main.tex` 与 12-13 种子 44 版相同；`00_preamble.tex` 比 12-13 格式版只多了学院名 EECS（12-13 后来的提交）。分支 = 最新。 |
| 编译 | XeLaTeX 0 错误、0 未定义引用、**1 个未定义文献**（`TODO-RoHFL2023`，见 P0-1）；145 页。 |
| 22 张数据图能否从仓库里的结果重画 | `h/thesis_figures.py` 全部重画，与 `T/figures/` 里的 PNG 逐像素比：20 张完全相同；图 5.3 有 427 个像素、图 5.14 有 1 个像素的抗锯齿差别（数据相同）。**图上的每个点都能追到仓库里的结果文件。** |
| 表 5.7 / 图 5.18 / 图 5.19 的汇总表 | `h/defense_balance.py` 重跑，与已入库的 `T/analysis/defense_balance.json` 完全相同。 |
| 6 张结果表逐格对判定文件 | 表 5.2（`M/analysis/g1_verdict.json`）、表 5.3（`E/analysis/mt_*_verdict.json`）、表 5.4（`g1_verdict.json` 的 `cells`）、表 5.5（重跑 `h/g6_verdict.py`）、表 5.7（`defense_balance.json`）、表 A.1（`E/analysis/d3pa2_frozen.json`）——**全部对上**，例外见 P0-5、P1-6。 |
| 正文里的小数有没有进 FACTCHECK | 第 1–7 章共 830 个小数，FACTCHECK 里找不到的只有 TikZ 坐标和上面这几张表的格子（今天已对判定文件核过）。 |
| 有效数字 | `h/thesis_numfmt.py` 只剩 11 处待你拍板（P0-4）。 |
| 文献 | `T/reviews/bib-check-2026-12-12.md`：正文引用的 69 条里 64 条标题 / 作者 / 年份对上，0 条不匹配，5 条没核成（P0-2）。 |

**所以剩下要人做的，主要不是「数字抄错没有」，而是三件机器做不了的事：**
① 论述的强度配不配得上证据；② 第 2 章文献表述是否忠于原文；③ 实验设置的描述是否与配置一致。

---

## 1. 已发现、必须处理的问题（P0，先做）

| # | 位置 | 问题 | 怎么处理 |
|---|---|---|---|
| P0-1 | 第 2 章 2.9 相关工作，`02_preliminaries_and_rw.tex:571`，PDF 上显示为 **[?]** | `\cite{TODO-RoHFL2023}`：RoHFL 没有 bib 条目 | 找到 RoHFL 原文补进 `main.bib`；FACTCHECK 2.9-2 也是「待核」（只看过摘要） |
| P0-2 | 参考文献 | 5 条未核：`kerckhoffs1883cryptographie`、`LP2024`、`hsieh2020non`、`GDPR2016`、`CCPA2018` | 手动打开每条的 DOI / 官方页对一下标题、年份、作者 |
| P0-3 | 4.5 Alignment（第 61 页），`04_methodology.tex:708`，PDF 上是**红框** | `\needsinput`：官方 Bad-PFL 代码在不分层设置下复现出的精度 / ASR、哪两个结果没复现；并确认 80.29% / 97.95% 是论文里 CIFAR-10 FedRep 的值 | 只有你有这两个数；补上或删掉红框连同那句话 |
| P0-4 | 第 5 章 11 处有效数字 | 洗掉速率 4 位（05:170 ×2、表 5.2 ×5）、0.0985（05:791，离门槛 0.1 只差 0.0015，写 3 位会变成 0.099 / 0.098 的歧义）、GPU 小时 0.27 / 0.24 / 0.24（表 5.7） | 决定保留（加 `% numfmt-ok` 标记）还是改；之前的建议：都保留，表 5.7 加表注 |
| P0-5 | 表 5.4（可观测性 AUROC） | 仓库里有两份算 AUROC 的文件，第 4 位小数不同：表按 `g1_verdict.json` 写，若按 `g1_scores.json`，「随机分配·集中·统计量范数·全局」0.817 → 0.816，「随机分配·分散·权重范数·边缘」0.806 → 0.805 | 定一个来源写进 FACTCHECK（建议维持 `g1_verdict.json`，它是判定文件）；考官不太可能问，但被问到要答得出 |
| P0-6 | 致谢，`main.tex:76` | 还是 Claude 起草的稿子（`TODO(author)`） | 你自己改写 |
| P0-7 | Overleaf | 仓库里的版本 = 发给你的 12-14 文件。**如果你在 Overleaf 上在这之后又改过任何东西，仓库里没有** | 从 Overleaf 下载 zip 发我，我对一遍再并进来 |

---

## 2. 分天安排（每天约 2–3 小时）

> 先做「结论站不站得住」，再做「设置写得对不对」，最后做「文献」。因为第 5 章错了会牵动摘要、第 1 章、第 6 章；文献错了只影响一句话。

| 天 | 内容 | 量 |
|---|---|---|
| **第 1 天（12-15）** | P0-1 … P0-7 先过一遍（能当场定的就定）；第 5 章 5.1 Backdoor Dynamics：图 5.1–5.5、表 5.1–5.3 | 7 个问题 + 5 图 3 表 |
| **第 2 天** | 第 5 章 5.2 Observability + 5.3 Edge-Side Defenses：图 5.6–5.17、表 5.4–5.6 | 12 图 3 表（大多数数已核，重点看措辞） |
| **第 3 天** | 第 5 章 5.4 Baselines、5.5 Comparison（表 5.7、图 5.18–5.19）+ **第 6 章全部 + 两份摘要 + 第 1 章**：跨章一致性（同一个数在摘要、第 1 章、第 5 章、第 6 章写得一样，同一个结论强度一样） | 1 表 2 图 + 3 个「结论段」 |
| **第 4 天** | 第 4 章 Methodology（表 4.1–4.9、图 4.1–4.3）对配置文件；第 3 章（表 3.1、图 3.1）；附录 A（表 A.1） | 11 表 4 图 |
| **第 5 天** | 第 2 章：13 处「待核」文献表述 + 表 2.1–2.7 + 图 2.1–2.3；收尾：重新编译、发 PDF 给导师 | 13 句 + 7 表 |

每一天做完，把改动告诉我（或直接在 Overleaf 改完发 zip），我同步进仓库、更新 FACTCHECK、重编译。

---

## 3. 逐章清单

记号：**✔ 机核** = 今天已对来源核过数字，你只看措辞；**看措辞** = 数字有出处，要你判断论述强度；**要你核** = 机器核不了。
「证据强度」写的是来源本身的强度：预注册判定 > 判定写于数据之后 > 探索性；种子数也写上。

### 第 5 章 Performance Evaluation（第 1–3 天）

#### 5.1 Backdoor Dynamics

| 项 | 页 | 论文里的内容 | 来源 | 证据强度 | 状态 |
|---|---|---|---|---|---|
| 表 5.1 实验总览 | 70 | 各组的划分、布点、轮数、种子 | `M/registry.yaml`、`E/registry.yaml`；FACTCHECK 5.2-S1…S5 | 设计 | 要你核：每行与登记表一致 |
| 图 5.1 底线 | 71 | 不投毒时同一触发器 0.043–0.096；单边缘底线随目标类占比 | `data_floor_thesis` ← `M/results/P2/G0`、`G1R5`；`M/analysis/flr_verdict.json`；FACTCHECK 5.2-01…03、NF-01/02 | 预注册（FLR），3 种子 | ✔ 机核；看措辞：「与目标类先验有关」是推理 |
| 图 5.2 植入 | 73 | 峰值超出底线 0.615–0.961 / 0.018–0.198；秩相关 −0.067 → 不受收敛门控 | `data_gating` ← `M/results/P2/G5`；`M/analysis/g5_verdict.json`；FACTCHECK 5.2-04…08 | 预注册，3 种子；**用随机分配划分** | ✔ 机核；看措辞：5.2-08「判不出攻击者边缘那一侧」正文有没有照实说 |
| 表 5.2 灌入 / 洗掉 | 74 | 5 格灌入、洗掉、速率、净增量、是否自清洁 | `M/analysis/g1_verdict.json` 的 `3C`；FACTCHECK 5.2-10…14 | 预注册规则，判定脚本写于前两个种子之后 | ✔ 机核；**P1-1**：最后一行「just short」而均值 0.0055 > 0.005，读者会疑惑 → 表注写「每个种子都要 ≥ 0.005」 |
| 图 5.3 锯齿 | 75 | R = 10 受害边缘 0.032–0.082 → 0.853–0.976 | `data_sawtooth` ← `M/results/P2/G1`、`G1R5`；FACTCHECK 5.2-09、NF-06/07 | 同上 | ✔ 机核 |
| 正文：冻结触发器旁证、margin 读数 | 74–75 | 「洗掉量里也有触发器自身变化」、margin 1.7–2.5 | FACTCHECK 5.2-15…17 | **探索性**、单种子 | 看措辞：必须是描述，不能写成结论 |
| 图 5.4 衰减 | 76 | 停手后超出底线 0.092 / 0.037 / 0.140，= 停手时的 15–17%；不分层对照 | `data_decay_thesis` ← `M/results/P2/G8`、`G8F`、`FLR`；`M/analysis/decay_verdict.json`、`flat_verdict.json`；FACTCHECK 5.2-18…24、NF-08/09 | 预注册，3 种子；**旧 Dirichlet 划分** | ✔ 机核；**P1-2**（见下） |
| 表 5.3 + 图 5.5 拓扑 | 77–78 | 主设置 / R = 1 / 匹配平铺，三种子逐格；`topology_neutral` | `E/analysis/mt_collocated_verdict.json`、`mt_distributed_verdict.json`（`report.levels`、`T50`）；`data_topology`；F-152 | 预注册 N-023，3 种子 | ✔ 机核（逐格对上）；P1-6：0.9965 印成 0.996 |

#### 5.2 Observability

| 项 | 页 | 论文里的内容 | 来源 | 证据强度 | 状态 |
|---|---|---|---|---|---|
| 图 5.6 边缘视角 vs 全局视角 | 80 | 分散时两视角一样，集中时边缘视角更差 | `data_views` ← `M/analysis/g1_verdict.json`；FACTCHECK 5.2o-* | 预注册 N-007，3 种子 | ✔ 机核 |
| 表 5.4 AUROC 16 格 | 81 | 边缘 / 全局，4 个检测量 | `g1_verdict.json` `cells.*.scores.*.{edge,global_matched}` 三种子均值；FACTCHECK 5.2o-4、NF-12 | 同上 | ✔ 机核；P0-5 |
| 正文：「集中时边缘视角差是因为攻击者污染了本边缘的参照池」 | 80–81 | 机制解释 | F-085（N-007 / F-083 的更正） | 写于数据之后 | 看措辞：是解释，不是检验过的结论 |

#### 5.3 Edge-Side Defenses

| 项 | 页 | 论文里的内容 | 来源 | 证据强度 | 状态 |
|---|---|---|---|---|---|
| 图 5.7 共享块轨迹 | 83 | B = 1 受害边缘 0.996 → 0.281，最后一点 0.362 | `data_tier` ← SNAP / ERP / ERC；`defense_balance.json`；FACTCHECK 5.3-*、NF-13 | 3 种子 | ✔ 机核 |
| 表 5.5 旧划分 B = 0 / 1 / 2 | 83 | 逐种子；降幅 0.524 / 0.730；精度代价 ≤ 0.007 / ≤ 0.020 | `h/g6_verdict.py`（今天重跑）← `M/results/P2/G6`；F-077 | 预注册 D-059 / D-071，**脚本写于数据之后** | ✔ 机核（FACTCHECK 5.3-d 原写「没有对着判定文件复核」——今天已核，全对） |
| 图 5.8 共享深度 | 84 | B = 1 / 2 / 4 的权衡；上云 25.0% / 6.3% / 0.04% | `data_sharing_depth` ← `E/analysis/supp_verdict.json` `d1`；F-140 | 预注册 N-015 | ✔ 机核 |
| 图 5.9 威胁边界 | 84 | 一个内鬼 0.931–0.999，高出 0.566–0.725 | `data_threat_boundary` ← `supp_verdict.json` `d2`；NF-14 | 预注册 N-015 | ✔ 机核；看措辞：「两个干净边缘取平均」的口径正文写了没有 |
| 图 5.10 白盒触发器 | 85 | 0.272–0.410 vs 0.997–1.000 | `data_whitebox` ← `E/analysis/d3_verdict.json` `pb`；NF-15 | 预注册（D3 P-b） | ✔ 机核 |
| 图 5.11 上传前加固 | 87 | 离线削减 0.577 / 0.436；在线峰 0.812；分散 0.713 对 0.998（**只有种子 42**） | `data_hardening` ← `E/analysis/p0/…screen.json`、`p1_verdict.json`、`h1_pre_verdict.json`；NF-16 | 离线单种子；在线 3 种子 | ✔ 机核；看措辞：单种子的地方都标了吗 |
| 图 5.12 不分层统计量聚类 | 88 | 只开聚类降 0.523（5 种子里 2 个失守）；缓存池 0.779 / 0.794 | `data_flat_clustering` ← `ccsd5_verdict.json`、`ccsdp_verdict.json`、`bns_verdict.json`；FACTCHECK 5.3-i、NF-17/19 | 预注册 N-011 / N-012；**不分层设置** | ✔ 机核；05:656 的 0.130 / 0.109 / 0.017 今天对过 `bns_verdict.json`，对上 |
| 图 5.13 参照打分 | 89 | 各分数四格 AUROC | `data_scoring` ← `E/analysis/edge_ref_probe.json` | 预注册 N-013，**单种子 42** | ✔ 机核；看措辞：单种子 |
| 图 5.14 在线过滤 + 图 5.15 偏移随强度 | 90–91 | Pearson 0.071 / 0.566；Spearman 0.911 | `data_filtering` ← ERF 结果；`edge_ref_filter_verdict.json`；`d3_verdict.json` `pc`；NF-18 | 过滤预注册 N-014；**反馈循环是 provisional**（F-129） | ✔ 机核；看措辞：「反馈循环」是解释，强度要弱 |
| 图 5.16 良性误判 | 91 | 从未被丢 54.7 / 60.0 / 36.3% … | `data_misjudgement`；NF-18 | 3 种子 | ✔ 机核 |
| 表 5.6 + 图 5.17 自适应攻击者 | 93 | 参照分数 0.907 → 0.540；通过率 0.196 → 0.821；统计量范数降 0.0985（离门槛 0.0015） | `E/analysis/bnfd_verdict.json`、`bnfc_*`、`bnfs_verdict.json`；FACTCHECK 5.3.4-a…m | 预注册 N-018 / N-019 / N-020；问题 1 判 `inconclusive` | ✔ 机核；**看措辞**：`inconclusive` 那一半不能写成「削弱了」以上的强度；P0-4 的 0.0985 |
| 5.3.5 客户端对抗训练 | 94 | ASR 0.092–0.133、精度 0.419 / 0.623 / 0.836 | `ccsd5_verdict.json` `runs.at/off/both`；NF-19 | 不分层，3 种子 | ✔ 机核 |

#### 5.4 Baselines / 5.5 Comparison

| 项 | 页 | 论文里的内容 | 来源 | 证据强度 | 状态 |
|---|---|---|---|---|---|
| 5.4.1 中位数（参与率 0.1 与 0.2） | 94–95 | 几乎无效 | `supp_verdict.json` `d4`（MED）、`medh_verdict.json`（MEDH，`inconclusive`）；FACTCHECK 5.4.1-a…d | 预注册 N-015 / N-021 | ✔ 机核 |
| 5.4.2 FLTrust | 95–96 | 集中降 0.074 / 0.552 / 0.226（均值 0.284）、分散均值 0.134；精度降 0.043–0.054；墙钟 941–992 s | `E/analysis/flt_collocated_verdict.json`、`flt_distributed_verdict.json`、`fltp_verdict.json`；F-151 / F-153（墙钟来自集群日志，**不在 metrics.json 里**）；FACTCHECK 5.4.2-a…d | 预注册 N-022，两种布点都 `partial` | ✔ 机核；看措辞：「uneven across seeds」 |
| 表 5.7 全部防御 | 96 | 10 行 × 5 列 | `T/analysis/defense_balance.json`（今天重跑一致）；FLTrust GPU 小时 = 964.5 s | **描述性，不是判定** | ✔ 机核；P0-4（GPU 小时）；加固分散列只有种子 42（表注已写） |
| 图 5.18 比较 + 图 5.19 灌入—洗掉 | 97–98 | 同表 5.7；05:1022 的 0.059 / 0.073 对 0.220 / 0.148 | `data_comparison` / `data_balance` ← `defense_balance.json` | 描述性 | ✔ 机核 |

**P1-2（衰减，要你判断）**：5.1.4（05:233–235）、5.1 小结（05:345）、6.1 RQ1（06:22）都写「fades back to the (trigger) floor」。数据是：停手后 105–150 有效轮，受害边缘仍高出底线 0.037–0.140（= 停手时的 15–17%），margin 仍在下降，ASR > 0.5 的良性端占 1.7–6.3%。正文第 233 行已写「We judge that…」并给了理由，但第 6 章那句没有限定。建议第 6 章改成「falls to near the floor, with a small tail that is still decaying」一类的说法，与第 5 章一致。

### 第 6 章 Discussion and Conclusions + 摘要 + 第 1 章（第 3 天）

这里没有新数字，**要核的是「和第 5 章说的是不是同一件事、同样强」**。逐句对：

| 项 | 位置 | 对照什么 |
|---|---|---|
| RQ1 答案 | 06:16–25 | 5.1.2 植入（`not_gated`）、5.1.3（4 / 5 格自清洁）、5.1.4（P1-2）、5.1.5（`topology_neutral`，速度没分辨出来） |
| RQ2 答案 | 06:27–38 | 5.2（边缘无优势；集中更差）、5.3.4（`inconclusive` 那一半） |
| RQ3 答案 | 06:40–53 | 表 5.7 的 0.996 → 0.281、0.002；FLTrust 0.284 / 0.049；中位数；「没有一个防御保护每一组」 |
| 6.2 Discussion、6.4 Limitations | 06:56–163 | 每个「因为 / 说明」是否有第 5 章的出处；局限里种子数、单种子的项、旧划分、不分层设置是否都列了 |
| 6.5 Contributions | 06:164–177 | 每条贡献在第 5 章有对应结果；BNGuard / CCS 已用统计量检测（F-121）→ 「统计量聚类本身不是贡献」有没有说清 |
| 英文 / 瑞典文摘要 | `main.tex:22–65` | 每个数、每个结论与第 5、6 章一致（摘要 12-12 重写过，之后加了种子 44 拓扑与 FLTrust —— **要特别核这两处**） |
| 第 1 章 1.2–1.5 | `01_introduction.tex` | 问题陈述、目标、RQ 的措辞与第 6 章的回答一一对应；1.6 生成式 AI 使用声明与实际一致 |
| 图 1.1（TikZ） | 2 | 示意图，看是否与第 3 章系统模型一致 |

### 第 4 章 Methodology（第 4 天）

设置类内容的来源是**配置文件**，不是结果文件。FACTCHECK 第 4 章 70 行「已核」、1 行探索性（04:731「约 0.10」）。

| 项 | 页 | 来源 | 要核什么 |
|---|---|---|---|
| 图 4.1 研究流程（TikZ） | 47 | — | 与 4.1 正文的阶段一致 |
| 图 4.2 灌入—洗掉示意 | 49 | `data_decomposition`（SNAP 种子 42）；定义同 `h/defense_balance.py` | 式子与 4.2 的定义一致 |
| 表 4.1 防御总览 | 50 | `fedavg/defense/*`、`fedavg/hardening/*` | 每个防御的层、需要什么数据 |
| 表 4.2 共享块大小 | 51 | `fedavg/utils/tier_split.py`；F-140（25.0 / 6.3 / 0.04%，75.0% 由此相减） | ✔ 已更正过 |
| 表 4.3 / 4.4 加固超参数与候选 | 53–55 | `E/p0_configs.yaml`（内容 sha 被 `tests/test_hardening_spec.py` 钉住） | 表里的值 = 清单里的值 |
| 表 4.5 实验设置 | 59 | `M/base.yaml`、`fedavg/config/alignment_p2.yaml`、各组 `registry.yaml` 的 `set:` | 学习率 0.1·0.992^t、0.005、批大小、轮数、参与率、ε 等逐项 |
| 表 4.6 两种平铺设置 | 60 | `E/registry.yaml`（MTF：`virtual_groups: 4`；对照平铺） | — |
| 4.5 与官方实现的差异：表 4.7 | 61–63 | `M/AUDIT.md`（16 条，A1–A3 拍板）；陷阱 #22 | 每一行在 AUDIT 里有对应编号；P0-3 红框在这一节 |
| 4.6 数据划分：表 4.8 / 4.9 + 图 4.3 | 62–65 | `fedavg/data/designed_partition.py`；`h/partition_preview.py`；NF-21（0.788 / 0.541 / 1.003） | 类比例表逐格；图 4.3 刻度仍是 2 位小数（与正文 3 位不一致，可接受或改图） |
| 4.7 评估口径 | 66–67 | `fedavg/attack/eval_detail.py`、`fedavg/server/eval_grid.py`；D-033（fresh-PM） | ASR 只数非目标类、末 10 点均值、margin 定义 |
| 4.8 离线探针 | 68 | `E/d3_configs.yaml`、`d3pa2_configs.yaml` | — |

### 第 3 章 System and Threat Model（第 4 天）

| 项 | 页 | 来源 | 要核什么 |
|---|---|---|---|
| 3.1 指标定义（ASR、精度） | 39–40 | 与 4.7 / `fedavg/attack/backdoor_eval.py` 一致 | 公式与代码同口径（非目标类过滤、fresh-PM） |
| 表 3.1 参数划分 | 42 | `fedavg/utils/tier_split.py`、`models/cnn.py`（`PRIVATE_HEAD_PREFIXES`）；陷阱 #22 / D-032（BN γ/β 共享、统计量私有） | 哪些参数私有 / 边缘 / 上云 |
| 图 3.1 系统模型（TikZ） | 44 | — | 与表 3.1、图 2.2 一致；03:223–237 的坐标不是数据 |
| 3.3 威胁模型 | 43–45 | 攻击者知识与能力 vs 实验里实际给的（Bad-PFL 固定攻击者、共享生成器） | 是否承诺了没做的攻击能力 |

### 附录 A Retraining Probe（第 4 天）

| 项 | 页 | 来源 | 状态 |
|---|---|---|---|
| 第一次探针 | 115 | `E/analysis/d3_verdict.json` `pa`；F-134…136 | 「阳性对照也是 0 → 不能照字面读」写清了没有 |
| 表 A.1 第二次探针 | 116 | `E/analysis/d3pa2_frozen.json` 12 档 × 两轮 | ✔ 机核（逐格对上；0.843 / 0.899 也对） |
| 结论「not removable」 | 116 | `d3pa2_verdict.json` 预注册 N-016 | 看措辞：第 6 章引用它时是否写成「未验证」而不是「后门在最后一块」 |

### 第 2 章 Preliminaries and Related Work（第 5 天）

这一章的来源是**文献原文**，机器核不了。FACTCHECK 里还有 13 项「待核」：

| FACTCHECK 行 | 内容 | 现状 |
|---|---|---|
| 307 | Qin 等 Simple-Tuning 的描述 | 旧稿，无出处 |
| 310–313 | Bad-PFL 原文数字：FedRep 80.29 / 97.95；消融 12.82 / 79.32；微调 97.31 / 97.76 / 97.01；Simple-Tuning 88.82 / 49.31 / 42.36 | 来自早先摘录，没对原文 PDF —— 对 Bad-PFL 论文表 3 / 4 / 18 / 21（与 P0-3 一起做） |
| 314 | 「Bad-PFL 的 ASR 不过滤目标类」 | 旧草稿；`M/AUDIT.md` 有官方代码行号可对 |
| 315 | IBA / PFedBA 的描述 | 记忆 / 旧稿 |
| 347–359（2.9-1、2、6–10） | SHIELD、RoHFL、FLVaccin、FeatShield、Hier-pFedMe / PHE-FL、RaSA、SHFL 的描述 | 只看过摘要（RaSA 只看过题名） |
| 365（2.10-1） | 表 2.6 每个单元格 | 依赖上面几项 |

其余要核的：

| 项 | 页 | 来源 |
|---|---|---|
| 表 2.1 数据异质性 | 10 | 引用文献 |
| 图 2.1 FedRep 划分、图 2.2 两层 vs 三层、图 2.3 Bad-PFL 触发器（TikZ） | 13 / 16 / 34 | 与 FedRep / Bad-PFL 原文、与第 3 章一致 |
| 表 2.2 FL 方法、表 2.3 攻击、表 2.4 防御、表 2.5 BN 防御 | 15 / 21 / 26 / 29 | 每格对原文（2.8 节 16 项已对原文 PDF 核过：FACTCHECK 319 起） |
| 表 2.6 定位、表 2.7 假设 | 38 | 表 2.6 见上；表 2.7 的每个假设在第 5 章有被检验的地方 |
| 引文本身 | — | P0-1、P0-2 |

---

## 4. 附：图号对照（FIGURE-NOTES 用的是旧编号）

`T/FIGURE-NOTES.md` 每张图都有「一句话、面板、关键数字、数据来源、注意事项」，审图时直接看它。它的标题用的是旧章号：

| PDF 图号 | 文件 | FIGURE-NOTES 标题 | 数据函数（`h/thesis_figures.py`） |
|---|---|---|---|
| 4.2 | fig4_2_decomposition | 图 4.2 | `data_decomposition` |
| 4.3 | fig4_1_partition | 图 4.1 | `data_partition` |
| 5.1 | fig5_1_floor | 图 5.1 | `data_floor_thesis` |
| 5.2 | fig5_2_gating | 图 5.2 | `data_gating` |
| 5.3 | fig5_3_sawtooth | 图 5.3 | `data_sawtooth` |
| 5.4 | fig5_4_decay | 图 5.4 | `data_decay_thesis` |
| 5.5 | fig5_6_topology | 图 5.6 | `data_topology` |
| 5.6 | fig5_5_observability | 图 5.5 | `data_views` |
| 5.7 | fig6_1_edge_shared_block | 图 6.1 | `data_tier` |
| 5.8 | fig6_2_sharing_depth | 图 6.2 | `data_sharing_depth` |
| 5.9 | fig6_3_threat_boundary | 图 6.3 | `data_threat_boundary` |
| 5.10 | fig6_1b_whitebox_transfer | 图 6.1b | `data_whitebox` |
| 5.11 | fig6_4_hardening | 图 6.4 | `data_hardening` |
| 5.12 | fig6_5_flat_clustering | 图 6.5 | `data_flat_clustering` |
| 5.13 | fig6_6_reference_scoring | 图 6.6 | `data_scoring` |
| 5.14 | fig6_7_filtering_feedback | 图 6.7 | `data_filtering` |
| 5.15 | fig6_7b_shift_vs_strength | 图 6.7b | `data_shift` |
| 5.16 | fig6_8_benign_misjudgement | 图 6.8 | `data_misjudgement` |
| 5.17 | fig6_11_adaptive_attacker | 图 6.11 | `data_adaptive` |
| 5.18 | fig6_9_comparison | 图 6.9 | `data_comparison` |
| 5.19 | fig6_10_injection_washing | 图 6.10 | `data_balance` |
| （未用） | figA_1_retraining_probe | 图 A.1 | `data_retraining`（附录现在只有表 A.1，图没放进正文） |

TikZ 图（1.1、2.1、2.2、2.3、3.1、4.1）是示意图，没有数据来源，只核与正文一致。

## 5. 附：今天的小问题（P1，不急）

- **P1-1** 表 5.2「just short」：加表注「自清洁要求三个种子都 ≥ 0.005；种子 44 为 0.0049」。
- **P1-2** 「fades back to the floor」的强度（见第 5 章后）。
- **P1-3** 第 5.2 节「参照池被污染」是数据之后的解释（F-085）。
- **P1-4** 第 5.3.3 节「反馈循环」是 provisional（F-129）。
- **P1-5** 图 4.3 横轴标签、图 5.14(d) 图例仍是 2 位小数（正文 3 位）。
- **P1-6** 舍入：表 5.3 种子 43 的 0.9965 印成 0.996（Python 浮点舍入），同表其他格是四舍五入；全书统一一种即可，不影响结论。
- **P1-7** 附录 A 的图 A.1 已生成但正文没用，决定删还是放进附录。
