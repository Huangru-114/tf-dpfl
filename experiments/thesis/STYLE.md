# 论文写作规范（2026-11-30 起草；第五节第 1 条「自称」已由作者确认，其余待确认）

> 用途：改写和新写论文正文时的统一规则。来源是作者提供的 4 篇往届学位论文（同一课题组，考官都是 Panos Papadimitratos，2026 年 1 月），
> 下面每条规则后面括号里注明是从哪篇、哪一页归纳出来的，方便你自己翻原文核对。
> 这份文件只管**写法**；数字与结论的出处在 `FACTCHECK.md`，章节内容在 `OUTLINE.md` 与各节提纲（`outlines/`）。
>
> 4 篇参考论文（下文简称）：Zainab = *Fine-Tuning Large Language Models for Automating NEF API Calls*；
> LLM = *Domain Adapting LLMs for Cybersecurity Awareness*；Hexu = *Transformer-based Misbehavior Detection for CACC Platooning Systems*；
> Hugo = *A Model-Based Systems Engineering Approach for Assessing the Security of Cyber-Physical Systems*（版式与另外三篇不同，只参考结构）。
> **原文**：2026-12-01 作者重新上传，放在本地的 `reference-theses/`（PDF + 带页码标记的纯文字 + README）。**是否提交进 git 等作者确认**（推送被自动权限检查拦下：别人的论文、部分未公开发表）；没入库时新会话要请作者再传一次。下文页码凡写「PDF p.N」的是 PDF 页序，
> 其余沿用印刷页码（换算见 `reference-theses/README.md`）。第八节是量化画像与范例句库，`REVIEW-CHECKLIST.md` 以它为标尺。

---

## 一、全书结构（已定：6 章 + Discussion = 7 章）

| 章 | 标题（暂定） | 参考 |
|---|---|---|
| 1 | Introduction | 4 篇都有固定小节，见下 |
| 2 | Preliminaries and Related Work | Hexu、LLM、Hugo 同名 |
| 3 | Adversarial and System Model（现稿名 *Adversarial Model—Backdoor Attack in FL*，待定） | Hugo 第 3 章、Hexu 3.1 |
| 4 | Methodology | 4 篇都有 |
| 5 | Performance Evaluation | LLM 第 5 章同名 |
| 6 | Discussion | Zainab、LLM、Hexu 各有一章 |
| 7 | Conclusions and Future Work | Hexu 第 6 章、LLM 第 7 章 |

**第 1 章的小节**（2026-12-04 对着作者上传的 4 篇第 1 章逐篇核过，**更正了此前的说法**）：
Background and Motivation → Problem Statement → Purpose / Goals（短条目）→ Research Question(s) → Research Methodology（可与 Delimitations 合并，Hexu）→
Ethics and Sustainability（三到六句，可分成两节，Zainab）→ Scope → Thesis Outline（逐章一两句）。
- **只有 1 篇有**：Use of Generative AI（LLM-网络安全）、Publication（同一篇）、Stakeholders / Purpose of the thesis（Hugo）。此前写「生成式 AI 在 4 篇交集里」**是错的**。
- **没有一篇有**：独立的「贡献」一节（LLM-网络安全放在最后一章，Zainab 在 1.1 里一句带过）；可持续发展目标编号（SDG）。
- 整章 4–6 页；章内没有公式、没有实验数字；背景从大领域讲到具体痛点，常带一张「传统做法」的流程图（3 篇）；章首导读段 2 篇（LLM-网络安全、Hugo）。
- 伦理与可持续性在第 1 章（4 篇都是），多数放在「范围」之前；第 6 / 7 章可以回扣。
- 章数：LLM-网络安全 7、Zainab 7（都有单独讨论章）、Hexu 6、Hugo 6。

## 二、章、节、段

1. **章开头一段导读**（3–5 句）：先承接上一章（"The process described in Chapter 4 … "，Hugo p.73），再说本章回答什么、按什么顺序组织。
2. **节开头一到两句**说本节回答的问题与用到哪组实验；有小节时列出各小节做什么（"Section 4.2.1 reports … Section 4.2.2 evaluates …"，Hexu p.38）。
3. **结果段落的固定骨架**（Hexu p.38–41、LLM p.34 的共同写法）：
   ① 先指向图表（"Figure 5.3 shows …" / "Table 5.2 summarizes …"）→ ② 最重要的观察 + 数字 → ③ 对比（"In contrast, …"）→
   ④ 一句解释含义（"This indicates / suggests …"）。一段 4–8 句，一个段落只讲一个观察。
4. **每张图、每张表正文里都要先引用、再出现**，而且至少有一段在讨论它。现稿第 5 章 16 张图配约 1200 词，是最需要改的地方。
5. **结果与解释的分工**：第 5 章每节只做「报告 + 就地解释」；跨实验的综合、与文献的比较、对设计的含义放进第 6 章 Discussion
   （LLM 第 5.4 / 6 章的分法）。原因只有间接证据时用 "One plausible explanation is …"（LLM p.35），不要写成定论。
6. 每章末尾可以有一个很短的小结段（不是必需：4 篇都没有单独的 "Summary" 小节）。

## 三、图与表

1. **图注短**：一句标题 + 各面板是什么（Hexu p.39："Confusion Matrix of Global Model: (a) Step = 1, …"）。
   最多加一句结论（LLM p.34 的写法）。**逐种子的数字、判据阈值、「预注册」字样都放正文，不放图注。**
2. 面板用 (a)(b)(c)，正文引用写 "Figure 5.3(b)"。
3. 交叉引用一律用 `\cref{}`（已设成 "Section 3.1" / "Figure 5.2" / "Table 5.1" / "Equation (2.3)" 全拼，与 4 篇一致）。
4. 表头用文字不用内部变量名；表注（`\caption`）放在表的**上方**（Hexu p.39 / p.41）。

## 四、数字

> 2026-12-07 改（导师意见「全书有效数字统一」，用户确认；检查工具 `harness/thesis_numfmt.py`，只报告不改文件）。
1. [0, 1] 内的比率（攻击成功率、精度、AUROC、精度降、漏网率、灌入 / 洗掉量 …）一律 **3 位小数**（0.996、0.002、0.780），正文与表格相同。
   **2 位改 3 位必须回判定 JSON / FACTCHECK 取数，不能补 0。**
2. 事先定义的阈值 / 目标与超参数按定义写，不补零（目标 0.5、精度上限 0.02、学习率 0.01）。
3. 范围用 en dash，两端同精度：0.510–0.620（LaTeX 里写 `0.510--0.620`）。
4. 百分比 1 位小数（75.0%）；小于 0.1% 的可以多位（0.04%）；整数百分比是配置（10% 恶意端），照写。
5. margin 2 位；GPU 小时 / 墙钟小时 1 位；GiB 整数；计数、轮次整数。引用别人论文的数按原文精度。
6. 多个种子：优先写「均值（范围）」或「三个种子都 …」；逐种子罗列只在差别本身是论点时用，并说明是哪三个种子。
7. 正文里出现的每个数字都要能在 `FACTCHECK.md` 里找到出处，找不到就不写。

## 五、语态、时态、措辞

1. **自称（作者 2026-11-30 确认：写法一）**
   - **做了什么用 "we" / "our"**："we trained …"、"our partition …"。单人作者也用 "we"，这是课题组的常规写法。
   - **论文本身叫 "this thesis"**："This thesis studies …"、"In this thesis, we …"。可以和 "we" 连用（Zainab 的写法）。
   - **"I" / "my" 只用在致谢**（"I would like to thank …"）。正文不用。
   - **不用 "this paper"**（现稿 11 处）。"this work" / "this study" 也统一改成 "this thesis"（现稿共 3 处），一个东西只用一个名字。
   - **"the author(s)" 只指被引论文的作者**（"The authors of [27] …"），不能用来自称：4 篇里出现的 "the author(s)" 全部是这个用法。
   - 依据（正文从第 1 章起、不含参考文献；2026-11-30 统计）：

     | | 正文词数 | we | our | I（代词） | this thesis | 致谢 |
     |---|---|---|---|---|---|---|
     | Zainab | 约 1.3 万 | 75 | 9 | 几乎没有 | 49 | I / my |
     | LLM | 约 1 万 | 0 | 1 | 0 | 25 | I / my |
     | Hexu | 约 1.4 万 | 83 | 23 | 0 | 11 | I / my |
     | Hugo | 约 2.9 万 | 115 | 49 | 0 | 5 | I / my |
     | 现稿（改写前） | 约 1.5 万 | 13 | 12 | 0 | 4（+ this paper 11、this work / study 3） | 模板占位 |

   - 原文例句：*"In this thesis, we explore the possibility of automating this manual process …"*（Zainab）；
     *"Given our limited computational resources, we therefore chose not to tune batch size in this study."*（Hexu；注意它也混用了 "this study"，我们不学这一点）；
     *"our system includes a historian database, so we created rules for SQL injections …"*（Hugo）。
     LLM 是唯一全书不用 "we" 的一篇（"This thesis aims to …"、"The models are evaluated in half-precision …"），本文**不采用**这种写法。
   - 被动语态仍然可以用，但只在动作的执行者不重要时用（"The models are evaluated on held-out data"），不要为了避开 "we" 而写被动句。
2. **时态**：描述图表与结论用一般现在时（"Figure 5.3 shows"）；描述做过的实验步骤用一般过去时（"The attackers stopped poisoning after …"）。
3. **有保留的措辞只用在真的没有直接证据的地方**；有预注册判定支持的结论直接陈述，不要层层加 "may / might / could"。
4. 不用夸张或空泛的形容词（"significantly"只在做过显著性判断时用；不用 "crucial / remarkable / novel" 之类）。
5. 不写不完整的句子（现稿例：*"Using a pre-registered white-box probe to examine the question of where the residual backdoor … comes from."*）。
6. 一个概念全书只用一个名字（见第六节术语表）。缩写第一次出现时给全称，并进 `00_acronyms.tex`。

### 5.x 句式黑名单（作者 2026-12-02 明确要求；写英文正文、改写建议、落实稿时一律不用）

作者原话：「这种只有 Claude Code 机器自动生成才会写出来的非人句子，不要再写出来了。」下面这些是已经被他点名的，同类的也不要写：

1. **用「规则 / 判定 / 分析流程」做主语去谈论分析本身**：
   - `A second reading, which the rule requires us to report but which does not enter its verdicts, shows …`
   - `The pre-registered rule classifies / calls / counts … `（结果章里到处写；预注册只在第 4 章交代一次，结果章直接叙述发现）
   - `… so the comparison is void` / `the rule leaves the cell to us` / `the verdict applies to …`
   - 一般形式：句子在说「我们的规则怎么处理这个数」，而不是「数据显示什么」。读者要的是发现，不是流程。
2. **元话语 / 自指**：`this reading`、`this restriction`、`we wrote this restriction after we had seen the data`（除非是在第 4 章或有效性威胁里正式交代，不在结果段落里随手写）。
3. **一句话塞进规则定义 + 例外 + 种子细节**：定义放第 4 章，结果章只给均值和「可以看出……」，逐种子例外进表或附录。
4. **「不是 X 而是 Y」「值得注意的是」等机器味的连接**（见 `reviews/` 里作者的批注）。

写法的正面标准：先说数据显示什么（观察 + 数），再一句话说它意味着什么；规则、阈值、预注册这些「程序」信息，章内只出现在第 4 章。写完每一段问一句：这句话是在讲实验发现，还是在讲我们怎么处理发现？后者删。

## 六、术语表（锁定的英文用语）

| 中文（仓库里的叫法） | 论文英文用语 | 不要写成 |
|---|---|---|
| 边缘服务器 / 边缘 | edge server / edge | edge device |
| 攻击者所在边缘（仓库里也叫「被攻陷边缘」） | attacker edge（第 3 章 `03_adversary.tex:457` 已这样定义） | compromised edge —— 第 3 章第 473 行的 "compromised edge servers" 指**边缘服务器本身作恶**，是本文排除的另一种威胁，不能混用 |
| 攻击者所在边缘的良性端 | benign clients of the attacker edge | benign side of the attacker's edge |
| 受害边缘 | victim edges（第 3 章第 457 行） | clean edges |
| 集中布点 / 分散布点 | concentrated / dispersed placement（第 3 章第 454、493 行） | centralized attacker, collocated, distributed |
| 有效轮 | effective round（= 云轮 × 每云轮边缘轮数 R） | round（不加限定） |
| 云周期（两次云聚合之间的 R 个边缘轮） | cloud cycle | cloud period |
| 底线（不投毒时同一触发器的成功率） | trigger floor（简称 floor） | baseline ASR |
| 超出底线的量 | excess attack success rate | — |
| 灌入 / 洗掉 / 净增量 | injection / washing / net change per cycle | washout（与 washing 二选一，现稿两个都用了） |
| 灌入—洗掉分解 | injection–washing decomposition | — |
| 评估用个性化模型（当前边缘主干 + 自己的分类头与批归一化统计量） | current personalized model（第 3 章 `03_adversary.tex:337` 定义；2026-11-30 起按第 3 章锁定）；上次参与后的那个叫 last-trained personalized model | evaluation personalized model（旧表的写法，与第 3 章冲突）、fresh PM（内部名） |
| 主干 / 分类头 | body / (classification) head（第 3 章用语） | backbone |
| margin | trigger margin | — |
| 主划分 / 组内更同质划分 / 随机分配 | institution-style partition / more homogeneous variant (λ = 0.4) / random assignment | C1、designed、equal_random（内部名） |
| 预注册判定 | pre-registered decision rule（第 4 章方法节定义一次） | — |
| 边缘级共享块 | edge-shared blocks（B = 块数） | — |
| 上传前加固 | pre-upload hardening | — |

**内部名词一律不进正文**：实验组名（G1、SNAP、ERF …）、发现 / 决定 / 预注册编号（F- / D- / N-）、配置键名。
需要备查时放在 `FACTCHECK.md`，不放在 `.tex` 里。

## 七、改写流程（每一节都走一遍）

1. **段落级提纲**（中文，`outlines/<章>-<节>.md`；`drafts/` 只放英文正文草稿，分隔线以下不许有中文和内部名词，`tests/test_thesis_figures.py` 守着）：每段一个论点 + 数字（带 FACTCHECK 编号）+ 图表 + 文献 + 篇幅 + 必须写出的限定条件。作者审、改、拍板。
2. **正文**：论证性的部分（第 1 章、Discussion、结论、贡献陈述）作者写、我审；描述性的部分（实验设置、结果描述）可以由我按提纲起草、作者改写。
   我审稿时只做：事实核对、逻辑断点、术语一致、语法错误；不改作者的行文风格，每处修改附理由。
3. **检查**：XeLaTeX 编译无错误、无未定义引用；正文数字都在 FACTCHECK 里；术语与本表一致；没有内部名词。

## 八、量化风格画像与范例句库（2026-12-01，原文在 `reference-theses/`）

> 第一到七节的规则多数是读具体页面归纳的；这一节补上**量出来的**标尺，专门对付「AI 腔」。
> 量法：`harness/thesis_style_profile.py`。参考论文读 `reference-theses/text/` 里的 `.txt`；本文的章节从**编译出的 PDF** 抽文字，两边走同一条清洗流程，
> 抽取方式带来的偏差相同。数字都是近似：段落边界按「短行 + 句末标点」猜，被动语态按 be + 过去分词数，分词把 "e.g." 算两个词。
> 复量：`/opt/venv311/bin/python harness/thesis_style_profile.py --pdf scratch/thesis.pdf --pages 63-83 --name ours-ch4`。

### 8.1 方法章对照（4 篇参考论文的方法章 vs 本文第 4 章第一稿 `ba6e44a`）

每千词计，除非另注。「范围」= 4 篇方法章的最小–最大值（Zainab 第 3 章、LLM 第 3 + 4 章、Hexu 第 3 章、Hugo 第 4 章）。

| 指标 | 4 篇方法章范围 | 本文第 4 章 | 判断 |
|---|---|---|---|
| 页数 | 13–26 | 21 | 范围内 |
| 词数 | 2 220–6 519 | 6 635 | **超出**：比最长的 Hugo 还长 |
| 平均句长（词） | 19.2–21.3 | 24.4 | **超出** |
| 句长中位数 | 18–19 | 23 | **超出** |
| 句长 90 分位 | 28–35 | 44 | **超出** |
| 超过 35 词的句子 | 2.6–8.7% | 22.9% | **超出约 3 倍** |
| 超过 45 词的句子 | 1.9–3.8% | 8.5% | **超出** |
| 段落词数中位数（近似） | 45–65 | 83 | **超出** |
| 分号 | 0–1.94 | 13.41 | **超出约 7 倍**（Zainab、Hugo 方法章一个都没有） |
| 冒号 | 3.0–11.9 | 8.4 | 范围内 |
| 括号 | 6.3–25.7 | 18.4 | 范围内 |
| which | 0.9–3.6 | 5.3 | 偏高 |
| that is | 0–0.31 | 1.36 | **超出** |
| so that | 0 | 1.51 | **超出**（4 篇方法章一次都没有） |
| thus / therefore | 0–1.23 / 0–1.34 | 0.30 / 0.75 | 范围内 |
| however | 0.24–3.03 | 0 | **低于**：参考论文用 "However," 开句表转折，本文把转折藏进分号 |
| every | 0.31–0.90 | 6.33 | **超出约 7 倍** |
| all | 0.67–3.39 | 4.22 | 偏高 |
| we / our | 0–13.6 / 0–2.6 | 5.0 / 1.1 | 范围内 |
| this thesis | 0.15–2.70 | 1.21 | 范围内 |
| 被动语态（粗略） | 8.2–24.5 | 16.3 | 范围内 |
| 引用 [n] | 1.2–4.2 | 2.7 | 范围内 |
| 图 / 表 / 代码清单题注（每 10 页；算法框不计） | 6.1–10.8 | 4.3 | **低于**：参考论文的方法章更多用图表、清单和步骤列表承载信息 |
| 公式（每 10 页） | 0–6.1 | 3.8 | 范围内 |
| 以 "The" 开头的句子 | 8.5–22.7% | 18.8% | 范围内 |

全书正文（第 1 章到参考文献前）的范围与方法章接近：平均句长 19.4–22.3、超过 35 词 3.3–9.1%、分号 0–0.91、every 0.11–0.58（完整表见脚本输出）。

### 8.2 读方法章看到的写法（逐页看过的范围注在括号里）

- **章开头很短**：LLM 一句（PDF p.33）；Hexu 四句、每句后括号注节号（PDF p.39）；Hugo 四句「First, … Then, … Finally, …」（PDF p.61）；Zainab 没有章导读，直接进 3.1（PDF p.43）。本文章导读 183 词、逐节复述。
- **节标题是具体的操作**：Data Collection and Preprocessing、Sample Size and Distribution、Model Tuning、Hyperparameters Configuration、Amazon EC2 Instance。节开头一句说「本节讲什么」（"This section outlines how …"，Hexu PDF p.42）。
- **按时间顺序叙述做了什么，用过去时、主语是 we**：「we utilized … Next, we formulated … Subsequently, we partitioned …」（Zainab PDF p.47–49）。
- **步骤用编号列表或步骤列表**：Zainab 的 4 条需求（PDF p.43）；Hexu 研究流程图 + Step 1–4（PDF p.40–42）；LLM 训练步骤的项目符号列表（PDF p.38）。
- **段首粗体小标题只用在「并列条目的定义列表」里**：LLM 的数据来源与每个超参数各一条（PDF p.33、p.35–36）；Hexu 的 Step 1–4（PDF p.41–42）。Zainab、Hugo 的方法章（看过 PDF p.43–50、p.61–68）没有段首粗体小标题。本文 30 段，几乎每段一个。
- **超参数**：表格给取值（Hexu 表 3.4 / 3.5 给搜索空间与选定值，PDF p.51；LLM 表 3.2，PDF p.37），正文逐个解释「它影响什么 + 取多少 + 为什么」（LLM PDF p.35–36）。
- **理由紧跟在选择后面，句式朴素**：Due to …, … / To …, we … / These considerations led us to … / Given our limited computational resources, we therefore chose not to …。
- **指标 = 公式 + 一句含义 + 一句注意事项**（Hexu PDF p.54；LLM PDF p.38）。本文 4.6 的攻击成功率、干净精度没有公式，margin 写在句子里。
- **局限就地写一句，并指向讨论章**（Hugo PDF p.64；LLM PDF p.37–38）。
- **图表多**：Hexu 方法章 6 张图（含研究流程图）、5 张表、3 个算法框；Zainab 3 张图（含流程图）、7 张表、3 个代码清单；Hugo 10 张图、4 张表、14 个代码清单（数「编号 + 冒号」的题注）。本文第 4 章 3 张图、6 张表、1 个算法框。

### 8.3 范例句库（原句照录；页码 = PDF 页序 / 印刷页码）

**开一章**
- "This chapter focuses on the domain-adaptive methodology from dataset preparation to model training and evaluation."（LLM p.33 / 15）
- "This chapter describes the methodological framework of this thesis, explaining the process of data handling, model design, and evaluation of the proposed misbehavior detection approach. We begin by introducing the adversary model (Section 3.1) and outlining the research process (Section 3.2)."（Hexu p.39 / 17）
- "First, the MulVAL extensions to generate CPS-specific attack scenarios are described. Then, we discuss the creation of a metamodel for CPS security and the development of the hospital's model. Finally, we explain the model transformation process …"（Hugo p.61 / 47）

**开一节**
- "This section outlines how the vehicle platoon data was obtained, and the subsequent preprocessing steps used to convert the raw .csv files into the final .npy format."（Hexu p.42 / 20）
- "This section describes our evaluation setup. We begin by introducing two modeling strategies … in Section 3.5.1. We then define the loss function used for training in Section 3.5.2, followed by a suite of metrics … in Section 3.5.3."（Hexu p.52 / 30）
- "The following sections describe the DAP methodology employed in this thesis."（LLM p.35 / 17）

**引出图表、交代流程**
- "Table 3.1 summarizes the parameter variations for each attack type."（Hexu p.44 / 22）
- "The following tables summarize the hyperparameters tuned, the search ranges, and the final selected values for each model type."（Hexu p.51 / 29）
- "Specifically, the research process is structured into four main stages: (1) data preparation, (2) dataset splitting and sliding window generation, (3) Model training and tuning, and (4) model evaluation."（Hexu p.41 / 19）

**交代超参数**
- "Learning Rate. Learning Rate (LR) is a critical parameter that directly affects the model weights update during gradient optimization. … In the experiments, the LR is configured to be relatively small, between 1 × 10−5 and 1 × 10−6, to avoid overfitting."（LLM p.35 / 17）
- "To achieve better model performance, we performed hyperparameter tuning using Keras Tuner. Specifically, we adopted the Hyperband algorithm [48], which offers an efficient trade-off between exploration and computational cost …"（Hexu p.50 / 28）

**为选择给理由**
- "Due to the limited availability of suitable cybersecurity datasets, a custom corpus is prepared for domain adaptation, …"（LLM p.33 / 15）
- "To experiment and evaluate the presented methodology, powerful Graphics Processing Units (GPUs) that enable parallel execution and offer sufficient memory and storage are needed. These considerations led us to use Amazon Elastic Computing Cloud (EC2) G5 instances for all experiments."（Zainab p.45 / 23）
- "Although batch size is also recognized as an important hyperparameter [50], using a small batch size would substantially increase the training time. Given our limited computational resources, we therefore chose not to tune batch size in this study."（Hexu p.51 / 29）
- "After obtaining only seven records of data from the previous step, we recognized the inadequacy of this dataset for effective model training. Consequently, we opted to prompt the GPT-4 model once more to expand the dataset."（Zainab p.49 / 27）

**定义指标**
- "Accuracy measures the overall proportion of correct predictions. Since our data contains padding, we only evaluate the accuracy over valid time steps, i.e., those where mask_i = 1: [公式] … This metric provides a general sense of correctness but can be misleading under class imbalance."（Hexu p.54 / 32）
- "During DAP, model performance is monitored by computing perplexity, which measures the model's ability to predict the next token in the sequence, mathematically defined as: [公式]"（LLM p.38 / 20）

**写局限**
- "Although perplexity is a good measure to quantify the model's ability to predict the next token, it is not suitable for task-oriented evaluation."（LLM p.38 / 20）
- "More attacks from CAPEC's resources could have been discussed. However, it would have been time-consuming and made the attack model too complex. Section 6.2 discusses the limitations of this approach."（Hugo p.64 / 50）
- "The exact hyperparameter values are not disclosed due to confidentiality reasons; instead, Table 3.2 provides the range of values."（LLM p.37 / 19）

**描述数据**
- "The dataset used in this project was generated entirely through SUMO simulations. Each simulation run models a small vehicle platoon (up to seven vehicles) driving for approximately 119.9 seconds, with data logged at 0.1 s intervals."（Hexu p.42 / 20）

> 注意：参考论文也有不该学的地方，比如 Hexu p.42 的 "This sequence not only helped maintain clarity but also ensured that each stage built upon the results of the previous one."。
> 那是空泛的收尾句，信息量为零；范例句库只收「信息具体、句式朴素」的句子。

### 8.4 由此定下的写作目标（方法章；其他章先沿用，量过再调）

| 项 | 目标（取 4 篇方法章的范围） |
|---|---|
| 平均句长 / 超过 35 词的句子 | ≤ 21 词 / ≤ 9% |
| 分号 | ≤ 2 个每千词；转折用 "However," 开新句 |
| every / that is / so that | ≤ 1 / 接近 0 / 接近 0 每千词 |
| 段落 | 中位数 ≤ 65 词 |
| 章导读 | ≤ 4 句；可以不写 |
| 段首粗体小标题 | 只用在并列条目的定义列表里 |
| 图表清单 | ≥ 6 个题注每 10 页：能放进表、列表、流程图、算法框的，不写成段落 |
| 方法章篇幅 | ≤ 6 500 词（参考论文最长的一篇，Hugo 约 6 500 词） |

## 九、第 2 章写作底线（2026-12-04，作者定；**优先于「压缩篇幅」**）

> **更正（2026-12-04 稍后，作者）**：目标**不是**比往届论文门槛更高，而是**对齐课题组以前论文的写作风格和习惯**（Hexu、LLM、Hugo 三篇的第二章，见 9.7）。
> 下面 1–5 条里凡是与 9.7 的做法冲突的，以 9.7 为准：**解释的深度对齐它们**——解释本课题特有的术语（用一个从句）、公式后逐个交代变量（"Here, … is …"）；
> **不为通用机器学习词汇（损失、梯度、softmax、epoch 等）另做解释**（它们不解释，用缩写表）。我 12-04 写的「我们要解释 softmax」是错的，已撤回。

**目标读者**：任意领域、有工程学学位的读者。读完第 2 章，应当具备读懂后文（第 3–6 章）的能力——这是底线，不是加分项。篇幅服从它。

1. **每个专业概念：先解释再使用**，叙述连贯、在严谨的前提下足够易懂。首次出现时给出一句直白的定义（它是什么、用来干什么），必要时给一个具体例子。不得出现「术语 A 用术语 B 解释、B 在后面才讲」的链条。检查办法：从头读，遇到没解释的词就记一笔。
2. **每个公式：读者读到这里时就能明白每个变量和每个运算**。公式后（或前）逐个交代变量的含义、取值范围；非常规运算（嵌套 min、复合 ∘、Π 投影、sign、⊙ 等）要用文字讲它在做什么。不写读者读不出含义的公式；宁可用文字加一个具体例子，也不放一个没人解释的式子。
3. **复杂部分先给直觉再给形式**：先用一两句话说这个方法想解决什么、核心做法是什么，再给公式。
4. **符号全书一致**：同一个量在全书只用一个符号，不同的量不共用符号。符号的唯一来源是 `NOTATION.md`（并填进模板的符号表 `\nomenclature`）；新增符号先登记。已知冲突见 `NOTATION.md` 第二节。
5. **不为压缩而删掉解释**：整合第三章内容后第 2 章变长是可以接受的；删公式可以，但删的同时必须保证保留下来的文字仍是自足的（2.3 的第一、二类方法去公式后，近端项、控制变量、Moreau 包络等词没有解释，就是反例）。
6. **机器检查**：审读页的中文栏必须是英文栏的逐句全译（`build_review_page.py` 已有硬检查）。上面 1–5 条靠审读页的「可读性检查」逐卡核对（见 `current-focus.md`）。

### 9.7 往届论文背景章的写法（2026-12-04 作者上传三篇的第二章，读后归纳）

读过：Hexu 第 2 章全文（PDF 12 页，Transformer 与车辆编队）、LLM 域适应论文第 2 章全文（9 页）、Hugo 第 2 章前 15 页（共 30 页；后半是风险分析方法）。**只看了这些页，没有读完 Hugo 的后半。**

1. **每章、每节开头都有路线图**：Hexu 章首一段说明各节讲什么；每节再用一两句预告小节（"In Section 2.2.1, we first describe the attention mechanism. Building on this, Sections 2.2.2 and 2.2.3 detail …"，p.9）。LLM 章首两句。**我们的第 2 章现在没有节首路线图**，要补。
2. **概念的引入顺序是「前一种做法的局限 → 新机制 → 公式 → 逐个交代变量 → 它带来什么、引出下一个概念」**。Hexu 讲注意力：先说 Seq2Seq 为什么不够（编码成定长向量），再给式 (2.1)，紧接着 "Here, T is the length of the input sequence, h_t is …, s_{t'-1} is …"（p.9–10），最后一句说它为 Transformer 打了基础。每个公式后面都有这样一段（Hexu 4 页里 8 个公式，8 个都有）。**这就是「读者读到这里就明白每个变量」的做法，我们要照这个来。**
3. **不单独设机器学习基础一节**：LLM 论文从一小段「统计方法 → 深度网络」直接进 Transformer（p.6）；Hexu 默认读者懂 ML / DL，靠缩写表（红色超链接）解释缩写。Hugo 从零定义 CPS（定义 + 特征要点列表 + 例子，p.7–9）。所以「就地解释」是他们的做法，与作者 12-04 的选择一致；**作者 12-04 更正：目标是对齐它们的写法和习惯，不是比它们解释得更多**（上一版这里写「我们要解释 softmax」是我理解反了）。
4. **每个概念配具体例子**：LLM 用一条 Paxos 与 Raft 的问题说明为什么要做域适应（p.10），用 Python 一词在日常与 CS 里的不同含义说明语境（p.11）；Hugo 用 2010 年 Stuxnet、2015 年乌克兰电网、2016 年 Dyn 说明 CPS 攻击（p.8）。
5. **用表格收束并列方法**：LLM 表 2.1（六种适应方法：成本、数据要求、更新哪些参数）；Hugo 表 2.3.1（十种建模语言 × 九个标准的对勾表）；Hexu 表 2.1。**2.6.6、2.6.7 两个新小节各配一张总结表**（做在哪一方、需要什么数据、对什么触发器有效、是否分层）。
6. **相关工作的写法**：先分类（传统 ML → 深度学习 → …），每篇两三句：谁、做了什么、一个关键数字（"accuracy of 99.92%"，Hexu p.13–15；LLM p.13）；章末有一段「这篇论文与它们的不同」定位（Hexu 2.3.3 Discussion、LLM p.14 最后一段）。我们 2.9「研究空白」对应它。
7. **句子朴素**：以 For example / For instance / However 开句，主语明确，段落短（多数 3–6 句）。与第八节量出来的画像一致。

