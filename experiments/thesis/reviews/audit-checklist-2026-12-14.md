# 论文彻底审查清单（2026-12-14 v2，按 Ahmed 的要求）

> 审查对象：分支 `claude/project-thread-xzx605` 上的 `experiments/thesis/latex/`（= 12-14 FLTrust 版，见第 0 节）。
> 页码 = 今天这一版编译出来的**印刷页码**（`thesis-2026-12-14.pdf`，145 页）。图表号 = 现在 PDF 里的编号。
> 路径缩写（与 `repo-map-2026-12-14.md` 相同）：`M/` = `experiments/attack/hfl-mechanism/`，`E/` = `experiments/defense/edge-native/`，`T/` = `experiments/thesis/`，`h/` = `harness/`，`05:224` = `T/latex/Sections/05_evaluation.tex` 第 224 行（其他章同理）。
> 每项打勾的标准：**论文里的字 = 来源里的数或原文里的话**，而且措辞强度（「证明」「表明」「可能」）配得上来源的强度（预注册判定 / 写于数据之后 / 探索性 / 单种子）。
>
> **v2 改动**：每一项都加了「核对时打开 / 运行」一栏：要对照的 tex 行、仓库文件及其中的 JSON 键、重算命令；文献项写 bib key 和原文的表 / 节 / 页。另外更正 v1 的一处：Bad-PFL 原文数字（FACTCHECK 第 310–314 行）其实已在 2.8 节对原文 PDF 核过（FACTCHECK 2.8-11、2.8-14、2.8-15），不再算待核。

> **12-16 更新（第 3、4、5、6、7 章与导言区已提交 `4db4705e`）**
> - **行号**：第 3–7 章的行号已全部换算到 `4db4705e`（逐行对齐旧版自动换算，106 处）。第 1、2 章与 `main.tex` 的行号仍指 12-14 版 —— 这三处由你在 Overleaf 上改，回传后我再换算。
> - **页码**：表格里的「页」栏仍是 12-14 版，第 3–7 章新版页码见 `audit-schedule-week-2026-12-15.md` 的对照表（大致 +2 到 +3 页）。
> - **节号**：原 5.3.4（自适应攻击者）并进 5.3.3「Detection Based on Batch-Normalization Statistics」的末段，原 5.3.5 → 5.3.4。图号、表号在第 3–7 章没有变（第 2 章若采纳新图 2.4，其后的第 2 章图号 +1）。
> - **已结**：P0-1（RoHFL）、P0-4（有效数字，改在 Overleaf 上，仓库待同步）。第 1 章、第 2 章、摘要由你自己改写（12-16），本清单里对应各行改为「你改完后我对一遍：\gls、引用、标签」。
> - **新增待核**（都是 12-15 / 16 新写的文字，需要你过一遍措辞和依据）：
>   - N1 4.7「Detection metrics」段（`04:897`）：删掉 TPR@FPR 5%，改为「过滤类防御报攻击者上传的通过率 + 每个良性端被误剔比例的分布（图 5.16）」。
>   - N2 5.3.3 开头段与末段（`05:611` 起；末段 `05:809`）：「BN 统计量检测的三种失效」那段总结；「没有拿伪造攻击者去打聚类」一句要与 6.4 局限一致。
>   - N3 图注缩短（第 3–7 章 34 条）：删掉的设定（种子、轮次、布点）要在正文里能找到 —— 只抽查过，没有逐图核。
>   - N4 3.1.1 Formalization、3.2 各小节标题、各章 `\paragraph` 小标题：只改了结构，正文没动。
>   - N5 FACTCHECK：图注里删掉的数字（阈值 0.02 / 0.7 / 0.75 等）对应的条目要标「已不在正文」。
>   - N6 缩写表：方法名说明是否改成论文标题（还在等你选）。

---

## 0. 今天已经用机器核过的（你不用重做，只需知道）

| 核对 | 结果 | 怎么复现 |
|---|---|---|
| 最新版是哪一份 | 共享文件夹里 12-12 → 12-13 格式 → 12-13 种子 44 → 12-14 FLTrust 四次增量，最后一次的 `05` / `06` / 图 5.18 与分支逐字节相同；`main.tex` 与 12-13 种子 44 版相同；`00_preamble.tex` 只多了学院名 EECS（提交 `8b0be320`） | 用 `cmp` 比较共享文件夹的文件与 `T/latex/` 的对应文件 |
| 编译 | XeLaTeX 0 错误、0 未定义引用、1 个未定义文献（P0-1）；145 页 | `python3 harness/thesis_pdf.py build --out scratch/thesis.pdf` |
| 22 张数据图能否从仓库结果重画 | 20 张逐像素相同；图 5.3 有 427 个、图 5.14 有 1 个像素的抗锯齿差别（数据相同） | `python3 harness/thesis_figures.py --out scratch/figs`，再与 `T/figures/*.png` 逐像素比 |
| 表 5.7 等用的汇总表 | 重跑结果与 `T/analysis/defense_balance.json` 完全相同 | `python3 harness/defense_balance.py --json scratch/db.json --md scratch/db.md` |
| 6 张结果表逐格对判定文件 | 表 5.2、5.3、5.4、5.5、5.7、A.1 全部对上（例外 P0-5、P1-6） | 见各表的「核对时打开」栏 |
| 正文小数有没有进 FACTCHECK | 第 1–7 章共 830 个小数；不在 `T/FACTCHECK.md` 的只有 TikZ 坐标和上面这几张表（已对判定文件） | — |
| 有效数字 | 只剩 11 处待拍板（P0-4） | `python3 harness/thesis_numfmt.py` |
| 文献 | 正文引用 69 条：64 条标题 / 作者 / 年份对上，0 条不匹配，5 条没核成（P0-2） | `T/reviews/bib-check-2026-12-12.md` |

**剩下要人做的，是机器做不了的三件事**：① 论述强度配不配得上证据；② 第 2 章的文献表述是否忠于原文；③ 实验设置的描述是否与配置一致。

### 0.1 核对工具箱（所有命令在仓库根目录跑，不需要 GPU）

| 要做的事 | 命令 / 方法 |
|---|---|
| 读判定文件里的某个键 | `python3 -c "import json;d=json.load(open('experiments/defense/edge-native/analysis/flt_collocated_verdict.json'));print(d['levels'])"` |
| 查某个数在 FACTCHECK 里的出处 | `grep -n '0.284' experiments/thesis/FACTCHECK.md` |
| 某张图的数据、面板含义、注意事项 | `T/FIGURE-NOTES.md` 里对应的一节（图号对照见第 4 节） |
| 只重画一张图 | `python3 harness/thesis_figures.py --only fig5_3 --out scratch/figs` |
| 重跑某个判定 | 各脚本头注释的第一段写了用法（第 3 节每项都写了脚本名）。不带参数就能跑的：`flr_verdict`、`g5_verdict`、`g1_verdict`、`decay_verdict`、`g6_verdict`、`supp_verdict`、`d3_verdict`、`defense_balance` |
| 某个组的原始结果 | `M/results/P2/<组>/` 或 `E/results/P2/<组>/` 下的 `<组>__<格>__s<种子>.metrics.json` |
| 某个组的配置 | `M/configs/` 或 `E/configs/`（`INDEX.tsv` 列出 run → 配置 → sha） |
| 预注册规则原文 | 阶段二：`M/PLAN.md` §3；阶段三：在 `E/FINDINGS.md` 里搜 `N-0xx`；补充实验：`T/PREREG-v2.md` |
| 修订对照 PDF | `python3 harness/thesis_pdf.py diff --since <提交号> --out scratch/diff.pdf` |

---

## 1. 必须先处理的问题（P0）

| # | 位置 | 问题 | 核对时打开 / 运行 | 怎么处理 |
|---|---|---|---|---|
| P0-1 ✔ 已完成 | 2.9 相关工作（p. 35），`02:571`，原先 PDF 上显示为 **[?]** | `\cite{TODO-RoHFL2023}`：RoHFL 没有 bib 条目 | `T/latex/main.bib`；`E/LITERATURE.md` 第 77 行附近（旧记录）；FACTCHECK 2.9-2 | 找到 RoHFL 原文补进 bib，并核「车联网、范数 / 相似度检查加信誉分、非定向攻击」这句 |
| P0-2 | 参考文献 | 5 条未核：`kerckhoffs1883cryptographie`、`LP2024`、`hsieh2020non`、`GDPR2016`、`CCPA2018` | `main.bib` 里这 5 条；`T/reviews/bib-check-2026-12-12.md` | 逐条打开 DOI / 官方页，对标题、年份、作者 |
| P0-3 | 4.5 Alignment（p. 61），`04:702–706`，PDF 上是**红框** | `\needsinput`：官方 Bad-PFL 代码在不分层设置下复现出的精度 / ASR，以及哪两个结果没复现；确认 80.29% / 97.95% 是原文 CIFAR-10 FedRep 的值 | 原文 `fan2025bad` 表 1（第 7 页，FedRep 列）；FACTCHECK 2.8-13；你自己 Phase 1 的复现记录（`experiments/attack/bad-pfl/exp00*.notes.md` 是早期移植记录，可能有线索） | 补上数字，或者删掉红框连同那句话 |
| P0-4 ✔ 已完成（你在 Overleaf 上改的，仓库待同步） | 第 5 章 11 处有效数字 | 洗掉速率 4 位（`05:164` ×2、表 5.2 ×5）；`05:752` 的 0.0985（离门槛 0.1 只差 0.0015）；表 5.7 的 GPU 小时 0.27 / 0.24 / 0.24 | `python3 harness/thesis_numfmt.py`；`T/analysis/numfmt_triage.md`；`T/STYLE.md` §四 | 定下来是保留（在 tex 同一行加 `% numfmt-ok: 数 -- 理由`）还是改。之前的建议：全部保留，表 5.7 加表注 |
| P0-5 | 表 5.4（p. 81） | 两份文件算出的 AUROC 第 4 位小数不同。表是按 `g1_verdict.json` 写的；若按 `g1_scores.json`，「随机分配·集中·统计量范数·全局」0.817 → 0.816，「随机分配·分散·权重范数·边缘」0.806 → 0.805 | `M/analysis/g1_verdict.json` 的 `cells.<格>.<种子>.scores.<分数>.{edge,global_matched}` 与 `M/analysis/g1_scores.json`；FACTCHECK 5.2o-4、NF-12、R6 | 选定一个来源写进 FACTCHECK（建议维持 `g1_verdict.json`，它是判定文件） |
| P0-6 | 致谢，`T/latex/main.tex:76` | 还是 Claude 起草的稿（`TODO(author)`） | — | 你自己改写 |
| P0-7 | Overleaf | 仓库 = 发给你的 12-14 文件。如果之后你在 Overleaf 上还改过，仓库里没有 | — | 从 Overleaf 下载 zip 发我，我对一遍再合进来 |

---

## 2. 分天安排

> 已被 `audit-schedule-week-2026-12-15.md`（12-16 版，周四、周五四个半日）取代。

---

## 3. 逐章清单

记号：**✔ 机核** = 今天已对来源核过数字，你只看措辞；**看措辞** = 数字有出处，要你判断论述的强度；**要你核** = 机器核不了。

### 第 5 章 Performance Evaluation（周四）

#### 5.1 Backdoor Dynamics（`05:29–337`）

| 项 | 页 | 论文里的内容 | 核对时打开 / 运行 | 证据强度 | 状态 |
|---|---|---|---|---|---|
| 表 5.1 实验总览（`05:42`） | 70 | 各组的划分、布点、轮数、种子 | `M/registry.yaml`（G0 `:55`、G1 `:73` / `:97`、G5 `:197`、G8 `:253`、G8F `:303`）；`E/registry.yaml`（SNAP、MTH1、MTF 等组的 `set:`）；FACTCHECK 5.2-S1…S5 | 设计 | 要你核：每行与登记表一致 |
| 图 5.1 底线（`05:96`） | 71 | 不投毒时同一触发器的 ASR 0.043–0.096；单台边缘的底线随目标类占比变化 | 数据：`M/results/P2/G0/`、`G1R5/`；判定 `M/analysis/flr_verdict.json`（`python3 harness/flr_verdict.py`）；图 `--only fig5_1`；FACTCHECK 5.2-01…03、NF-01 / 02；`M/FINDINGS.md:1045–1053` | 预注册（FLR，见 `harness/flr_verdict.py` 头注释），3 种子 | ✔ 机核；看措辞：「与目标类先验有关」是推理 |
| 图 5.2 植入（`05:132`） | 73 | 峰值超出底线 0.615–0.961 / 0.018–0.198；秩相关 −0.067 → 不受收敛门控 | 数据：`M/results/P2/G5/`；判定 `M/analysis/g5_verdict.json`（`rho_peak_mean`；`python3 harness/g5_verdict.py`）；图 `--only fig5_2`；FACTCHECK 5.2-04…08、NF-03…05；`M/FINDINGS.md:1105–1123` | 预注册（D-081），3 种子；**用的是随机分配划分** | ✔ 机核；看措辞：5.2-08「攻击者边缘那一侧判不出门控」正文有没有照实写 |
| 表 5.2 灌入 / 洗掉（`05:168`） | 74 | 5 个格子的灌入、洗掉、速率、净增量、是否自清洁 | `M/analysis/g1_verdict.json` 的 `3C.<格>.per_seed.<种子>.{d_jump,wash_per_cycle,r_down}` 与 `verdict`，阈值在 `params.self_clean`（0.005）；`python3 harness/g1_verdict.py`；FACTCHECK 5.2-10…14、NF-06 | 预注册规则（N-007），判定脚本写于前两个种子之后、第三个之前 | ✔ 机核；**P1-1**：末行「just short」，但均值 0.0055 > 0.005，表注应写明「每个种子都要 ≥ 0.005」 |
| 图 5.3 锯齿（`05:187`） | 75 | R = 10 时受害边缘从 0.032–0.082 升到 0.853–0.976 | 数据：`M/results/P2/G1/`、`G1R5/`；图 `--only fig5_3`（数据函数 `data_sawtooth`）；FACTCHECK 5.2-09、NF-07、R3 | 同上 | ✔ 机核 |
| 正文：冻结触发器旁证、margin（`05:139–200`） | 74–75 | 「洗掉量里也有触发器自身的变化」；margin 1.7–2.5 | FACTCHECK 5.2-15…17；`M/FINDINGS.md:1424–1436`；`harness/g1_explore.py`（探索性读数） | **探索性**，单种子 | 看措辞：只能是描述，不能写成结论 |
| 图 5.4 衰减（`05:227`） | 76 | 停手后超出底线 0.092 / 0.037 / 0.140，是停手时的 15–17%；不分层对照 | 数据：`M/results/P2/G8/`、`G8F/`、`FLR/`；判定 `M/analysis/decay_verdict.json`（`per_seed[i].victims.{A_main,floor,excess,retention}`，攻击者边缘在 `e0`；`python3 harness/decay_verdict.py`，不分层加 `--flat` → `flat_verdict.json`）；FACTCHECK 5.2-18…24、NF-08 / 09 | 预注册，3 种子；**旧 Dirichlet 划分** | ✔ 机核；**P1-2**（见本节末） |
| 表 5.3 + 图 5.5 拓扑（`05:287`、`05:310`） | 77–78 | 主设置 / R = 1 / 匹配平铺，三个种子逐格；判 `topology_neutral` | `E/analysis/mt_collocated_verdict.json`、`mt_distributed_verdict.json` 的 `report.levels.{H5,H1,F}.<种子>.{V,B0,P,MTA}` 与 `report.T50`；`harness/matched_topology.py`（头注释有用法）；图 `--only fig5_6`；预注册 `E/FINDINGS.md` N-023；F-152 | 预注册 N-023，3 种子 | ✔ 机核（逐格对上）；P1-6：0.9965 印成了 0.996 |

#### 5.2 Observability（`05:338–441`）

| 项 | 页 | 论文里的内容 | 核对时打开 / 运行 | 证据强度 | 状态 |
|---|---|---|---|---|---|
| 图 5.6 边缘视角 vs 全局视角（`05:384`） | 80 | 分散布点时两个视角一样；集中布点时边缘视角更差 | `M/analysis/g1_verdict.json` 的 `3D` 与 `cells`；图 `--only fig5_5`（数据函数 `data_views`）；FACTCHECK 5.2o-1…4、NF-11 | 预注册 N-007，3 种子 | ✔ 机核 |
| 表 5.4 AUROC 16 格（`05:403`） | 81 | 边缘 / 全局 × 4 个检测量 | 同上 `cells.<格>_R10.<种子>.scores.{norm_w,norm_s,neg_cos_edge_w,s_ck}.{edge,global_matched}`，取三个种子的均值；FACTCHECK R6 | 同上 | ✔ 机核；P0-5 |
| 正文：「集中时边缘视角差，是因为攻击者污染了本边缘的参照池」 | 80–81 | 机制解释 | `M/FINDINGS.md` F-085（更正了 N-007 / F-083 里「E0 全是攻击者」的错误） | 写于看到数据之后 | 看措辞：这是解释，不是检验过的结论 |

#### 5.3 Edge-Side Defenses（`05:442–832`）

| 项 | 页 | 论文里的内容 | 核对时打开 / 运行 | 证据强度 | 状态 |
|---|---|---|---|---|---|
| 图 5.7 共享块的轨迹（`05:474`） | 83 | B = 1 时受害边缘 0.996 → 0.281，最后一个点 0.362 | 数据：`E/results/P2/SNAP/`、`ERP/`、`ERC/`；`T/analysis/defense_balance.json`；图 `--only fig6_1`；FACTCHECK 5.3-a…c、NF-13 | 3 种子 | ✔ 机核 |
| 表 5.5 旧划分下 B = 0 / 1 / 2（`05:504`） | 83 | 逐种子；降幅 0.524 / 0.730；精度代价 ≤ 0.007 / ≤ 0.020 | `python3 harness/g6_verdict.py`（打印每个 run 的受害 ASR / E0 良性端 / pm_acc；数据 `M/results/P2/G6/`）；`M/FINDINGS.md` F-077；FACTCHECK 5.3-d | 预注册 D-059 / D-071，**判定脚本写于数据之后** | ✔ 机核（九格逐种子全对） |
| 图 5.8 共享深度（`05:491`） | 84 | B = 1 / 2 / 4 的权衡；上云比例 25.0% / 6.3% / 0.04% | `E/analysis/supp_verdict.json` 的 `d1.report`（`python3 harness/supp_verdict.py`），上云比例在 `cloud_fraction`；`fedavg/utils/tier_split.py`；F-140；图 `--only fig6_2` | 预注册 N-015（`T/PREREG-v2.md`） | ✔ 机核 |
| 图 5.9 威胁边界（`05:536`） | 84 | 只有一个内鬼时 0.931–0.999，高出 0.566–0.725 | `supp_verdict.json` 的 `d2`；图 `--only fig6_3`；NF-14 | 预注册 N-015 | ✔ 机核；看措辞：「两个干净边缘取平均」这个口径写了没有 |
| 图 5.10 白盒触发器（`05:562`） | 85 | 0.272–0.410 vs 0.997–1.000 | `E/analysis/d3_verdict.json` 的 `pb.rows` / `pb.reference`；`E/analysis/d3/*.json`；`python3 harness/d3_verdict.py`；图 `--only fig6_1b`；NF-15 | 预注册（D3 P-b，N-015） | ✔ 机核 |
| 图 5.11 上传前加固（`05:604`） | 87 | 离线削减 0.577 / 0.436；在线峰值 0.812；分散布点 0.713 对 0.998（**只有种子 42**） | 离线：`E/analysis/p0/SNAP__collocated__s42.screen.json`、`E/analysis/p0_frozen.json`（`harness/p0_verdict.py`；清单 `E/p0_configs.yaml`）；在线：`E/results/P2/P1/`、`H1/`，`E/analysis/p1_verdict.json`、`h1_pre_verdict.json`；图 `--only fig6_4`；NF-16；F-100 | 离线单种子；在线 3 种子；预注册 N-008 | ✔ 机核；看措辞：单种子的地方都标了吗 |
| 图 5.12 不分层的统计量聚类（`05:643`） | 88 | 只开聚类降 0.523（5 个种子里 2 个失守）；缓存池 0.779 / 0.794；`05:629` 共享统计量降 0.130 / 0.109 / 0.017 | `E/analysis/ccsd5_verdict.json`、`ccsdp_verdict.json`、`bns_verdict.json`（`delta_P`）；数据 `E/results/P2/CCSD*`、`CCSB3`、`CCSOFF5`、`BNS`；图 `--only fig6_5`；FACTCHECK 5.3-i、NF-17 / 19；F-115…F-120 | 预注册 N-009 / N-011 / N-012；**不分层设置** | ✔ 机核 |
| 图 5.13 参照打分（`05:663`） | 89 | 各候选分数在四个格子里的 AUROC | `E/analysis/edge_ref_probe.json`（数据 `E/results/P2/ERP/`、`ERPB/`）；图 `--only fig6_6`；F-126 | 预注册 N-013，**只有种子 42** | ✔ 机核；看措辞：单种子 |
| 图 5.14 在线过滤 + 图 5.15 偏移随后门强度（`05:703`、`05:710`） | 90–91 | Pearson 0.071 / 0.566；Spearman 0.911 | `E/analysis/edge_ref_filter_verdict.json`（数据 `E/results/P2/ERF/`）；`d3_verdict.json` 的 `pc`；图 `--only fig6_7 fig6_7b`；NF-18；F-128 / F-129 | 过滤是预注册 N-014；**反馈循环是 provisional**（F-129） | ✔ 机核；看措辞：「反馈循环」是解释，语气要弱 |
| 图 5.16 良性端误判（`05:729`） | 91 | 从未被丢弃的比例 54.7 / 60.0 / 36.3% … | 数据 `E/results/P2/ERF/` 的 `edge_ref_scores`（`admitted` 列）；图 `--only fig6_8`；NF-18 | 3 种子 | ✔ 机核 |
| 表 5.6 + 图 5.17 自适应攻击者（`05:765`、`05:784`） | 93 | 参照分数 0.907 → 0.540；通过率 0.196 → 0.821；统计量范数下降的均值 0.0985 | `E/analysis/bnfd_verdict.json` 的 `report.levels_all.{norm_s,norm_w,mix_res}`、`report.leak_rate_t0`、`report.P`；`bnfs_verdict.json`；`bnfc_mechanism.json`；`harness/bnf_verdict.py`（头注释）；图 `--only fig6_11`；FACTCHECK 5.3.4-a…m；预注册 N-018…N-020 | 问题 1 判 `inconclusive` | ✔ 机核；**看措辞**：`inconclusive` 的那一半不能写得比「方向一致但幅度不稳」更强；P0-4 |
| 5.3.4 客户端对抗训练（`05:819`） | 94 | ASR 0.092–0.133；精度 0.419 / 0.623 / 0.836 | `ccsd5_verdict.json` 的 `runs.at` / `runs.off` / `runs.both`；NF-19；F-118 | 不分层，3 种子 | ✔ 机核 |

#### 5.4 Baselines、5.5 Comparison（`05:833–987`）

| 项 | 页 | 论文里的内容 | 核对时打开 / 运行 | 证据强度 | 状态 |
|---|---|---|---|---|---|
| 5.4.1 中位数（`05:841`） | 94–95 | 参与率 0.1 与 0.2 下几乎无效 | `supp_verdict.json` 的 `d4`（数据 `E/results/P2/MED/`）；`E/analysis/medh_verdict.json`（`harness/baseline_verdict.py medh`，数据 `MEDH/`）；FACTCHECK 5.4.1-a…d | 预注册 N-015 / N-021（判 `inconclusive`） | ✔ 机核 |
| 5.4.2 FLTrust（`05:868`） | 95–96 | 集中布点降 0.074 / 0.552 / 0.226（均值 0.284），分散布点均值 0.134；精度降 0.043–0.054；墙钟 941–992 s | `E/analysis/flt_collocated_verdict.json`、`flt_distributed_verdict.json` 的 `levels`、`d_main`、`d_B0`、`cost`、`trust`；`fltp_verdict.json`；`harness/baseline_verdict.py flt`；墙钟见 `E/FINDINGS.md` F-153（来自集群日志，**不在 metrics.json 里**）；FACTCHECK 5.4.2-a…d；文献 `cao2020fltrust`（算法 1，信任分的定义） | 预注册 N-022，两种布点都判 `partial` | ✔ 机核；看措辞：「uneven across seeds」 |
| 表 5.7 全部防御（`05:906`） | 96 | 10 行 × 5 列 | `T/analysis/defense_balance.md` 第一张表（集中）与「分散布点」表；`python3 harness/defense_balance.py`；FLTrust 的 GPU 小时 = 964.5 s（`harness/thesis_figures.py` 的 `FLTRUST_DEFENSE_S`）；FACTCHECK 5.5-m2、NF-20 | **描述性，不是判定** | ✔ 机核；P0-4（GPU 小时）；加固的分散列只有种子 42（表注已写） |
| 图 5.18 比较 + 图 5.19 灌入—洗掉（`05:934`、`05:941`） | 97–98 | 同表 5.7；`05:978` 的 0.059 / 0.073 对 0.220 / 0.148 | `defense_balance.md` 第二张表（逐种子的灌入 / 洗掉）；图 `--only fig6_9 fig6_10` | 描述性 | ✔ 机核 |

**P1-2（衰减的措辞，要你判断）**：`05:224–226`、`05:331`、`06:22` 都写的是「fades back to the (trigger) floor」。`decay_verdict.json` 里的数据是：停手后 105–150 个有效轮，受害边缘仍高出底线 0.037–0.140（停手时的 15–17%），margin 还在降，ASR > 0.5 的良性端占 1.7–6.3%。第 5 章 `05:224` 写了「We judge that…」并给了理由，但第 6 章那句没有限定。建议把第 6 章改成「falls to near the floor, with a small tail that is still decaying」一类的说法，与第 5 章一致。

### 第 6 章、摘要、第 1 章（周五上午；摘要与第 1 章由你在 Overleaf 上改）

这里没有新数字。**要核的是：与第 5 章说的是不是同一件事、语气是否同样强。** 方法：把每句话和它在第 5 章的出处（下表第三栏）并排读。

| 项 | 位置 | 核对时打开（并排读） |
|---|---|---|
| RQ1 的回答 | `06:16–25` | 5.1.2 `05:107–138`（`g5_verdict.json`：`not_gated`）；5.1.3 `05:139–200`（`g1_verdict.json` 的 `3C`：5 格里 4 格自清洁）；5.1.4 `05:201–254`（P1-2）；5.1.5 `05:255–337`（`mt_*_verdict.json`：`topology_neutral`，扩散速度没分辨出来） |
| RQ2 的回答 | `06:27–38` | 5.2 `05:338–441`（边缘没有优势，集中布点时更差）；5.3.3 末段「An attacker that forges the statistics」`05:736–818`（`bnfd_verdict.json` 问题 1 判 `inconclusive`） |
| RQ3 的回答 | `06:40–53` | 表 5.7（0.996 → 0.281、0.002）；5.4.2（0.284 / 0.049）；5.4.1；「没有一个防御能保护每一组客户端」逐行对照表 5.7 |
| 6.2 Discussion、6.3 与已有工作的关系 | `06:56–133` | 每个「因为 / 说明」都要有第 5 章的出处。6.3 里的文献 `qin2023revisiting`、`cui2026ccs`、`xu2025bnguard`、`Siriwardhana2025SHIELD`、`AlMaslamani2023`、`Rassou2026FoggyTrust` 的说法对照 FACTCHECK 2.8 / 2.9 节；6.2 里的 `LP2024`（P0-2）和 `Zhang2023A3FL` 不在 FACTCHECK 里，要对原文摘要 |
| 6.4 Limitations | `06:134–163` | 检查这些是否都写了：3 个种子；只有单种子的项（图 5.11 分散布点、图 5.13、图 5.14(c)(d)）；旧 Dirichlet 划分（图 5.4、表 5.5）；不分层设置（图 5.12、5.3.5）；攻击基线没跑（`E/DECISIONS.md` D-149…D-153） |
| 6.5 Contributions | `06:164–177` | 每条贡献在第 5 章都有对应结果；「统计量聚类本身不是贡献」（BNGuard / CCS 已经这样做，`E/FINDINGS.md` F-121）有没有说清 |
| 6.6 Future Work | `06:178–202` | 文献 `Tan2025FeatShield`、`Jiang2025PFLALP`、`RaSA2025` 的一句话描述与原文摘要一致 |
| 英文 / 瑞典文摘要 | `T/latex/main.tex:22–65` | 每个数、每个结论都与第 5、6 章一致。摘要 12-12 重写过，之后才加了种子 44 的拓扑与 FLTrust —— **重点核这两处**（对照 `mt_*_verdict.json`、`flt_*_verdict.json`） |
| 1.1 背景（p. 1） | `01:6–58` | 文献 `GDPR2016`、`CCPA2018`（P0-2）、`mcmahan2017communication`、`kairouz2021advances`、`liu2020client`、`gupta2021hierarchical`、`gu2017badnets`、`qin2023revisiting`、`fan2025bad`：每句的说法与原文一致 |
| 1.2–1.5 问题、目标、研究问题、方法与界定 | `01:59–98` | 研究问题的措辞与 `06:16–53` 的回答一一对应；界定（只做 CIFAR-10、Bad-PFL、ResNet-10）与第 4 章一致 |
| 1.6 伦理、1.7 生成式 AI 使用声明 | `01:99–110` | 声明与实际使用情况一致 |
| 图 1.1（TikZ） | `01:17`，p. 2 | 与图 3.1、表 3.1 一致 |

### 第 4 章 Methodology（周五下午）

设置类内容的来源是**配置文件和代码**，不是结果文件。FACTCHECK 第 4 章有 70 行已核、1 行探索性（`04:727` 的「约 0.10」）。

| 项 | 页 | 核对时打开 / 运行 | 要核什么 |
|---|---|---|---|
| 图 4.1 研究流程（TikZ，`04:27`） | 47 | `04:15–63` | 与 4.1 正文的各阶段一致 |
| 4.2 + 图 4.2 灌入—洗掉（`04:64–132`） | 46–49 | `harness/defense_balance.py` 头注释（灌入 / 洗掉 / 净增量的定义）；图 `--only fig4_2`（SNAP 种子 42） | 式子与代码里的定义一致 |
| 表 4.1 防御总览（`04:182`） | 50 | `fedavg/defense/`（`fltrust.py`、`ccs.py`、`edge_ref.py`，中位数在 `fedavg/server/robust_aggregation.py`）、`fedavg/hardening/` | 每个防御作用在哪一层、需要什么数据 |
| 表 4.2 共享块大小（`04:241`） | 51 | `fedavg/utils/tier_split.py`；`supp_verdict.json` 的 `cloud_fraction`；F-140；文献 `Tan2025FeatShield`、`FLVaccin2026`（表里引用的） | 25.0 / 6.3 / 0.04%；75.0% = 100 − 25.0 |
| 表 4.3 / 4.4 加固的超参数与候选（`04:329`、`04:389`） | 53–55 | `E/p0_configs.yaml`（内容 sha 由 `tests/test_hardening_spec.py` 锁住）；`fedavg/hardening/spec.py`；文献 `madry2018towards`（PGD-AT）、`zhang2019trades`（TRADES 的 β）、`wei2023sau`（SAU）、`wu2022backdoorbench` | 表里的值 = 清单里的值；方法描述与原文一致 |
| 4.3.4 / 4.3.5 检测类对照、CCS（`04:413–516`） | 54–57 | `fedavg/defense/ccs_spec.py`、`edge_ref_spec.py`；文献 `cui2026ccs`（`E/LITERATURE.md` 第 2.2 节有摘录）、`xu2025bnguard`、`campello2013hdbscan` | 描述与原文一致；「官方代码跑不起来」（F-101①）的措辞 |
| 4.3.6 基线（`04:517–557`） | 57 | `fedavg/defense/fltrust.py`、`fltrust_spec.py`；文献 `yin2018byzantine`（中位数）、`cao2020fltrust`（拿式 `eq:fltrust` 对原文算法 1） | 式子与原文、与代码都一致 |
| 表 4.5 实验设置（`04:579`） | 59 | `M/base.yaml`、`fedavg/config/alignment_p2.yaml`、`E/registry.yaml` 各组的 `set:`；文献 `zhang2025pfllib` | 学习率 0.1·0.992^t / 0.005、批大小、本地 epoch、轮数、参与率 0.1、ε = σ = 4/255 等逐项核 |
| 表 4.6 两种平铺设置（`04:627`） | 60 | `E/registry.yaml` 里的 MTF（`virtual_groups: 4`）与 MTH1；`fedavg/server/participation.py` | — |
| 4.5 + 表 4.7 与官方实现的差异（`04:675–742`） | 61–63 | `M/AUDIT.md`（A01…A27，带双方代码行号）；CLAUDE.md 陷阱 #22；文献 `fan2025bad` §4.1；P0-3 的红框也在这一节 | 表里每一行在 AUDIT 里都有对应编号；`04:727` 的「约 0.10」没有存档数字（探索性，来自 G7：`M/results/P2/G7/`、`harness/g7_posthoc.py`） |
| 4.6 + 表 4.8 / 4.9 + 图 4.3 数据划分（`04:743–868`） | 62–65 | `fedavg/data/designed_partition.py`；`python3 harness/partition_preview.py`；图 `--only fig4_1`；NF-21（0.788 / 0.541 / 1.003）；文献 `zhang2025pfllib`（旧的 Dirichlet 划分） | 类比例表逐格核；图 4.3 刻度仍是 2 位小数（P1-5） |
| 4.7 评估口径（`04:869–903`） | 66–67 | `fedavg/attack/backdoor_eval.py`、`eval_detail.py`；`fedavg/server/eval_grid.py`；`M/DECISIONS.md` D-033（fresh-PM） | ASR 只数非目标类、取末 10 个点的均值、margin 与底线的定义 |
| 4.8 离线探针（`04:904–937`） | 68 | `E/d3_configs.yaml`、`E/d3pa2_configs.yaml`（sha 由测试锁住）；`fedavg/analysis/d3_probes.py`、`d3_pa2.py` | — |

### 第 3 章 System and Threat Model（周五上午）

| 项 | 页 | 核对时打开 / 运行 | 要核什么 |
|---|---|---|---|
| 3.1 形式化与指标（`03:8–59`） | 39–40 | `fedavg/attack/backdoor_eval.py`；与 4.7 同一口径；文献 `bellachia2026sok`、`pmlr-v108-bagdasaryan20a`、`zhang2022neurotoxin`（指标定义的出处） | 公式与代码一致（过滤非目标类、fresh-PM） |
| 3.2 + 表 3.1 参数划分（`03:60–275`，表在 `03:140`） | 41–42 | `fedavg/utils/tier_split.py`；`fedavg/models/cnn.py`（`PRIVATE_HEAD_PREFIXES`）；`M/DECISIONS.md` D-032（γ / β 共享、统计量私有）；文献 `collins2021exploiting`（FedRep）、`liu2020client`、`He2016ResNet` | 哪些参数私有、哪些是边缘段、哪些上云；`03:176` 的 0.009 = 0.1 × 0.992^300 |
| 图 3.1 系统模型（TikZ，`03:220`） | 44 | 同上 | 与表 3.1、图 2.2 一致（`03:234–248` 是绘图坐标，不是数据） |
| 3.3 威胁模型（`03:276–357`） | 43–45 | `fedavg/client/client_badpfl.py`（攻击者实际能做什么）；`M/AUDIT.md`；文献 `fan2025bad`、`kerckhoffs1883cryptographie`（P0-2）、`RaSA2025` | 不能写出实验里没有给攻击者的能力（固定攻击者、共享生成器） |

### 附录 A Retraining Probe（周五下午）

| 项 | 页 | 核对时打开 / 运行 | 状态 |
|---|---|---|---|
| 第一次探针（`07:19–23`） | 115 | `E/analysis/d3_verdict.json` 的 `pa`；`E/analysis/d3/*.json`；F-134…F-136 | 看措辞：「阳性对照也是 0，所以不能照字面读」写清了没有 |
| 表 A.1 第二次探针（`07:29`） | 116 | `E/analysis/d3pa2_frozen.json` 的 `table[*].rounds.{15,60}.{f,acc_drop,acc_base}`；`python3 harness/d3pa2_verdict.py judge`；预注册 N-016 | ✔ 机核（逐格对上，0.843 / 0.899 也对） |
| 结论「not removable」（`07:49–51`） | 116 | `E/analysis/d3pa2_verdict.json`（`label`）；F-137 | 看措辞：第 5、6 章引用它时写的是「未验证」，而不是「后门就在最后一块」 |

### 第 2 章 Preliminaries and Related Work（你在 Overleaf 上改；行号指 12-14 版）

这一章的来源是**文献原文**，机器核不了。FACTCHECK 2.8 节（对着原文 PDF 核过，带页码）已经覆盖 Qin 与 Bad-PFL 的全部数字；**还剩 9 项只看过摘要或旧稿**：

| FACTCHECK 行 | 正文位置 | 要对照的原文（bib key） | 原文里看哪里 | 现状 |
|---|---|---|---|---|
| 315 | 2.5.2（`02:291–339`）对 IBA / PFedBA 的描述 | `nguyen2023iba`；`lyu2024lurking`（PFedBA） | 两篇的方法节与威胁模型 | 来自记忆 / 旧稿 |
| 2.9-1 | 2.9（`02:559–605`） | `Siriwardhana2025SHIELD` | 方法节（递归 HDBSCAN、上传簇均值）、实验节（攻击种类） | 只看过摘要 |
| 2.9-2 | 同上，`02:571` | RoHFL（**没有 bib**，P0-1） | — | 只有旧记录 |
| 2.9-6 | 同上，`02:584` | `FLVaccin2026` | 系统设置（100 客户端、25 个聚合节点）、触发器（3×3 白块）、无防御时的结果（约 21%） | 数字待核 |
| 2.9-7 | 同上 | `Tan2025FeatShield` | 方法节 | 待核 |
| 2.9-8 | 同上 | `liu2025hier`（Hier-pFedMe）、PHE-FL（看 2.9 正文里用的 key） | 「都没有参数划分」这一判断 | 作者原有文字 + 新加的判断，待核 |
| 2.9-9 | 同上 | `RaSA2025` | 只用过题名；bib 里的作者顺序与页码也没核 | 只有题名 |
| 2.9-10 | 同上 | `Tavallaie2024SHFL`（arXiv 2409.15067） | 方法节（边缘层选客户端 + 云端凸优化聚合） | 只有搜索摘要 |
| 2.10-1 | 表 2.6（`02:617`，p. 38） | 依赖上面几项 | 每个单元格 | 待核 |

可以先看已有的摘录：`E/LITERATURE.md` 第 2 部分（Bad-PFL、CCS 原文摘录）、第 3 部分（新颖性核查，注明「每条都未读全文」）；`T/reviews/ch2-s29-literature-todo.md`。

其余各节、各表：

| 项 | 页 | 要对照的原文（bib key） | 原文里看哪里 |
|---|---|---|---|
| 2.1 联邦学习、FedAvg（`02:9–53`） | 6–7 | `mcmahan2017communication`；`GDPR2016`、`CCPA2018`（P0-2） | FedAvg 的算法 1、目标函数 |
| 2.2 + 表 2.1 异质性（`02:54–105`，表在 `02:60`） | 8–10 | `kairouz2021advances`（表里引用）、`karimireddy2020scaffold` | Kairouz 等 §3.1 对非 IID 的分类 |
| 2.3 + 表 2.2 个性化方法 + 图 2.1（`02:106–192`） | 11–15 | `li2020federated`、`karimireddy2020scaffold`、`acar2021federated`、`wang2020tackling`、`t2020personalized`、`li2021ditto`、`arivazhagan2019federated`、`collins2021exploiting`、`li2021fedbn` | 每个方法的目标函数、哪部分共享哪部分私有（表 2.2 每行） |
| 2.4 分层联邦学习 + 图 2.2（`02:193–274`） | 15–17 | `konevcny2016federated`、`liu2020client` | HierFAVG 的算法与两级聚合周期 |
| 2.5 + 表 2.3 攻击（`02:275–339`） | 18–21 | `bellachia2026sok`、`pmlr-v108-bagdasaryan20a`、`gu2017badnets`、`chen2017targeted`、`wang2020attack`、`xie2019dba`、`lyu2023poisoning`、`zhang2022neurotoxin`、`nguyen2023iba`、`lyu2024lurking`、`fan2025bad` | 表 2.3 每行：触发器类型、是否优化、是否针对个性化 |
| 2.6 + 表 2.4 / 2.5 防御（`02:340–498`） | 21–29 | `sun2019can`、`blanchard2017machine`、`yin2018byzantine`、`pillutla2022robust`、`fung2020limitations`、`nguyen2022flame`、`rieger2022deepsight`、`cao2020fltrust`、`ozdayi2021defending`、`liu2018fine`、`ioffe2015batch`、`hsieh2020non`、`xu2025bnguard`、`cui2026ccs`、`campello2013hdbscan`、`szegedy2014intriguing`、`goodfellow2015explaining`、`madry2018towards`、`wang2019neural`、`wei2023sau`、`weng2020tradeoff` | 表 2.4 / 2.5 每行：防御的前提假设（良性占多数、需要参考数据、IID） |
| 2.7 异质与分层下的防御假设（`02:499–515`） | 31–33 | `cui2026ccs`、`zawad2021curse`、`kairouz2021advances` | 「异质性破坏防御假设」的论据 |
| 2.8 个性化作为隐式防御 + 图 2.3（`02:516–558`） | 33–35 | `qin2023revisiting`、`fan2025bad` | **已核**（FACTCHECK 2.8-1…17，带页码） |
| 2.10 + 表 2.6 / 2.7（`02:606–667`） | 37–38 | 依赖 2.9 | 表 2.7 的每个假设在第 5 章都有被检验的地方（例如 H2 → 5.1.2） |

---

## 4. 附：图号对照（`T/FIGURE-NOTES.md` 用的是旧编号）

审图时先看 `T/FIGURE-NOTES.md` 里对应的一节（一句话结论、各面板、关键数字、数据来源、注意事项、英文图注草稿）。

| PDF 图号 | tex 行 | 文件（`T/figures/`） | FIGURE-NOTES 里的标题 | 重画用的键 |
|---|---|---|---|---|
| 4.2 | `04:125` | fig4_2_decomposition | 图 4.2 | `fig4_2` |
| 4.3 | `04:861` | fig4_1_partition | 图 4.1 | `fig4_1` |
| 5.1 | `05:96` | fig5_1_floor | 图 5.1 | `fig5_1` |
| 5.2 | `05:132` | fig5_2_gating | 图 5.2 | `fig5_2` |
| 5.3 | `05:187` | fig5_3_sawtooth | 图 5.3 | `fig5_3` |
| 5.4 | `05:227` | fig5_4_decay | 图 5.4 | `fig5_4` |
| 5.5 | `05:310` | fig5_6_topology | 图 5.6 | `fig5_6` |
| 5.6 | `05:384` | fig5_5_observability | 图 5.5 | `fig5_5` |
| 5.7 | `05:474` | fig6_1_edge_shared_block | 图 6.1 | `fig6_1` |
| 5.8 | `05:491` | fig6_2_sharing_depth | 图 6.2 | `fig6_2` |
| 5.9 | `05:536` | fig6_3_threat_boundary | 图 6.3 | `fig6_3` |
| 5.10 | `05:562` | fig6_1b_whitebox_transfer | 图 6.1b | `fig6_1b` |
| 5.11 | `05:604` | fig6_4_hardening | 图 6.4 | `fig6_4` |
| 5.12 | `05:643` | fig6_5_flat_clustering | 图 6.5 | `fig6_5` |
| 5.13 | `05:663` | fig6_6_reference_scoring | 图 6.6 | `fig6_6` |
| 5.14 | `05:703` | fig6_7_filtering_feedback | 图 6.7 | `fig6_7` |
| 5.15 | `05:710` | fig6_7b_shift_vs_strength | 图 6.7b | `fig6_7b` |
| 5.16 | `05:729` | fig6_8_benign_misjudgement | 图 6.8 | `fig6_8` |
| 5.17 | `05:784` | fig6_11_adaptive_attacker | 图 6.11 | `fig6_11` |
| 5.18 | `05:934` | fig6_9_comparison | 图 6.9 | `fig6_9` |
| 5.19 | `05:941` | fig6_10_injection_washing | 图 6.10 | `fig6_10` |
| （未用） | — | figA_1_retraining_probe | 图 A.1 | `figA_1`（附录现在只有表 A.1） |

重画命令：`python3 harness/thesis_figures.py --only <键> --out scratch/figs`。TikZ 图（1.1、2.1、2.2、2.3、3.1、4.1）是示意图，没有数据来源，只核与正文一致。

## 5. 附：小问题（P1，不急）

- **P1-1** 表 5.2 的「just short」：加表注「自清洁要求三个种子都 ≥ 0.005；种子 44 为 0.0049」（`g1_verdict.json` 的 `3C.random_collocated_R20.per_seed.s44.r_down` = 0.00487）。
- **P1-2** 「fades back to the floor」的语气强度（见第 5 章之后那段）。
- **P1-3** 5.2 节「参照池被污染」是看到数据之后的解释（F-085）。
- **P1-4** 5.3.3 节「反馈循环」是 provisional（F-129）。
- **P1-5** 图 4.3 横轴标签和图 5.14(d) 的图例仍是 2 位小数（`harness/thesis_figures.py:111`、`:957`），正文是 3 位。
- **P1-6** 舍入：表 5.3 种子 43 的 0.9965 印成了 0.996（浮点舍入），同表其他格是四舍五入；全书统一一种即可，不影响结论。
- **P1-7** 图 A.1 已经生成但正文没用：删掉，或者放进附录。
