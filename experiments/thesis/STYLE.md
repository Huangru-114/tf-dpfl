# 论文写作规范（2026-11-30 起草；第五节第 1 条「自称」已由作者确认，其余待确认）

> 用途：改写和新写论文正文时的统一规则。来源是作者提供的 4 篇往届学位论文（同一课题组，考官都是 Panos Papadimitratos，2026 年 1 月），
> 下面每条规则后面括号里注明是从哪篇、哪一页归纳出来的，方便你自己翻原文核对。
> 这份文件只管**写法**；数字与结论的出处在 `FACTCHECK.md`，章节内容在 `OUTLINE.md` 与各节提纲（`outlines/`）。
>
> 4 篇参考论文（下文简称）：Zainab = *Fine-Tuning Large Language Models for Automating NEF API Calls*；
> LLM = *Domain Adapting LLMs for Cybersecurity Awareness*；Hexu = *Transformer-based Misbehavior Detection for CACC Platooning Systems*；
> Hugo = 系统工程攻击图那篇（版式与另外三篇不同，只参考结构）。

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

**第 1 章的小节**（4 篇的交集，顺序取多数）：Background and Motivation → Problem Statement → Purpose / Research Objectives →
Research Questions → Research Methodology → Scope and Delimitations → Ethics and Sustainability → Use of Generative AI → Thesis Outline。
伦理与可持续性放在**第 1 章**（4 篇都是），第 7 章可以回扣，但不能只放在结尾。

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

1. 攻击成功率、精度：正文一般写 **2 位小数**（0.27）；差别本身很小、或要与表格对上时写 3 位。百分比只在说「比例」时用。
2. 范围用 en dash：0.04–0.10（LaTeX 里写 `0.04--0.10`）。
3. 多个种子：优先写「均值（范围）」或「三个种子都 …」；逐种子罗列只在差别本身是论点时用，并说明是哪三个种子。
4. 每有效轮的速率这类小数，保留 2–3 位有效数字（0.022 per effective round）。
5. 正文里出现的每个数字都要能在 `FACTCHECK.md` 里找到出处，找不到就不写。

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
