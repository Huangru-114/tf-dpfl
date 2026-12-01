# 第 4 章 Methodology 审稿意见（第 1 轮，2026-12-01）

- 被审版本：`ba6e44a`（`latex/Sections/04_methodology.tex`，PDF 第 63–83 页 = 印刷页码 33–53）
- 检查表：`../REVIEW-CHECKLIST.md`；标尺：`../STYLE.md` 第八节（4 篇参考论文的量化画像与范例句库）
- 位置写法：§节号 · 印刷页码 · tex 行号。「参考」一栏引用参考论文原句，页码 = PDF 页序 / 印刷页码。
- 只提意见，**正文没有改**。

## 总评（导师口吻）

内容是够的，问题出在写法上：这一章读起来不像你们组的论文，而像一份把所有细节都塞进长句里的技术报告。
4 篇参考论文的方法章几乎不用分号（每千词 0–1.9 个），你是 13.4 个；它们超过 35 词的句子占 3–9%，你占 23%；它们用表格、列表和流程图承载并列的信息，你用带粗体小标题的长段落。
更要紧的是两处实质问题：
- 上传前加固在灌入—洗掉框架里的位置，与你自己的定义、代码和数据都对不上；
- 同一个符号在本章里有两到四个意思。

先把这两处改对，再按下面的「应改」把句子拆短、把并列信息搬进表格和列表，篇幅自然会降到参考论文的范围（≤ 6 500 词）。

## 一、数字对照（方法章，每千词；画像脚本 `harness/thesis_style_profile.py`）

| 指标 | 4 篇方法章范围 | 第 4 章 | |
|---|---|---|---|
| 词数 | 2 220–6 519 | 6 635 | 超出 |
| 平均句长 / 中位数 / 90 分位（词） | 19.2–21.3 / 18–19 / 28–35 | 24.4 / 23 / 44 | 超出 |
| 超过 35 词的句子 | 2.6–8.7% | 22.9% | 超出约 3 倍 |
| 段落中位数（词，近似） | 45–65 | 83 | 超出 |
| 分号 | 0–1.94 | 13.41 | 超出约 7 倍 |
| every | 0.31–0.90 | 6.33 | 超出约 7 倍 |
| so that / that is | 0 / 0–0.31 | 1.51 / 1.36 | 超出 |
| which / all | 0.9–3.6 / 0.67–3.39 | 5.28 / 4.22 | 偏高 |
| however | 0.24–3.03 | 0 | 偏低（转折藏进了分号） |
| 图 / 表 / 清单题注（每 10 页） | 6.1–10.8 | 4.3 | 偏低 |
| 冒号、括号、被动语态、we、引用密度、公式密度、以 The 开头的句子 | — | — | 都在范围内 |

## 二、必改

| # | 位置 | 问题 | 条目 | 建议 |
|---|---|---|---|---|
| M1 | §4.2「Three ways for a defense to act」· p.37 · L179–188；表 4.1 · p.39 · L269–270；§4.3.3 · p.40–42 · L329–335、算法 1 L410–412 | 正文说加固 "on a victim edge this adds to the washing"，表 4.1 写 "Washing; attacker edge's upload"。但代码（`fedavg/hardening/online.py:5–7`）是：云端聚合加固后的权重，**边缘自己的模型不变**，随后被云广播覆盖。按式 (4.1)，加固发生在 a_e(k) 之后、a_e^+(k+1) 之前，落在**下一次灌入**里，不在洗掉里。数据也是这样：margin 口径下前半程每周期灌入从不设防的 2.00 / 2.00 / 1.75 降到 1.37 / 1.44 / 1.07，攻击成功率口径的洗掉没有一致地变大（0.162 / 0.201 / 0.112 vs 0.194 / 0.190 / 0.115，三个种子一增两减；`experiments/thesis/analysis/defense_balance.md`，描述性） | 1.3、3.1 | 把加固归到「减少灌入：洗的是每台边缘交给云端的模型」，表 4.1 同改；算法 1 末尾写明「边缘保留未加固的模型，云端聚合加固后的模型」。三种作用方式变成「减少灌入的两种（不让一部分参数上云 / 上云前洗掉后门）+ 在源头剔除」，需要你重新组织 4.2 末段 |
| M2 | 全章 | 符号一词多义：α = Blended 的混合比例 0.2（L531）与 Dirichlet 参数 0.5（L694–695）；β、γ = CCS 的损失系数（L450–453）与 BN 的仿射参数（表 4.2 L573、第 3 章）；λ = SAU 系数（L366–367、L381）与更同质变体的 0.4（L722、L743）；ε = SAU 半径（L348、L379）、触发器上界 ε_ξ、ε_δ（L577）与 BN 的 epsilon（L549）；p = 扰动（L348）、翻转概率 0.5（L569）、边缘类分布 p_e（L694）与概率 p(y\|x)（L826）；R = 聚合周期（第 3 章）与设计要求 R1–R3（L227–241）。另外 λ1、λ3 有、λ2 没有（L381 只在括号里提了一句） | 4.1、4.2 | 建一张全书符号表（可放第 3 章或附录）。建议：Blended 的比例写成文字 "blend ratio 0.2"；CCS 系数改 κ_KL、κ_MMD；更同质变体的 λ 改 μ；SAU 系数沿用 BackdoorBench 的名字但只出现 λ_cl、λ_sh 两个；扰动改 δ_p 或 u；设计要求改 D1–D3 |
| M3 | §4.3.3 L343–373；§4.3.4 L472–502；§4.6 L839 | "reference" 一词三义：SAU 的参照模型、参照打分 / 过滤、检测视角里的参照池（"uses the other uploads of the same edge as reference"） | 4.3 | SAU 的叫 "frozen copy" 或 "pre-hardening model"；检测视角写 "comparison pool"；"reference" 只留给参照打分 |
| M4 | §4.1 p.34 L102；§4.4.1 p.45 L592；§4.3.4 p.43 L463；表 4.3 p.48 L623；§4.3.3 p.42 L427 | 无出处或不精确的说法：① "About 15 such rules"（考官会问到底几条——给确数，并在附录列出每条规则的问题、阈值与标签）；② "mostly by changing our implementation"（给数：14 处里几处是改成与官方一致，几处是另修）；③ MMD "follows a widely used implementation"（没有引用；仓库里的原话是「推断，没有证据」——照实写 "We could not find the function in the official repository and used a Gaussian-kernel MMD with bandwidths {10, 15, 20, 50}"）；④ "apparently unintentionally"（推测；改成陈述事实：代码覆写了名为 clean 的批次，论文式 7 用的是干净数据）；⑤ "the candidate closest to them"（没定义「近」：写明它的削减率与精度降各是多少、离两条门槛各差多少，数放第 5 章、这里写规则） | 2.1、2.2、1.1 | 见左 |
| M5 | §4.3.3、§4.3.4、表 4.2 | 外人复现不出来的地方：① 加固后边缘保留哪个模型（见 M1）、从第几个云轮开始加固；② 每个模拟客户端从干净集抽多少张（代码：375 张，有放回）；③ 过滤阈值的数值（正文只给了规则，数值在仓库里：主划分 0.119039、隔离 1 块 0.120629、更同质变体 0.004079 / 0.003728——至少放附录）；④ 只开聚类的变体用了几个种子；⑤ 表 4.2「final value = mean of the last 10 evaluation points」（L581）没说只算云轮末的全量点（4.6 L822 说的是第 51–60 云轮，两处要一致） | 3.1、3.3 | 补进正文或表；阈值进附录 |

## 三、应改

| # | 位置 | 问题 | 条目 | 参考 | 建议 |
|---|---|---|---|---|---|
| S1 | 全章；分号最多的段落：L591–610（6 个）、L179–188（4）、L4–22（3）、L93–114（3）、L312–324（3）、L751–777（3）、L835–847（3） | 每千词 13.4 个分号，参考论文 0–1.94 | 5.2 | Zainab、Hugo 方法章一个分号都没有 | 分号一律拆成句；列举三项以上的改成列表或表；转折用 "However," 开新句 |
| S2 | 最长的句子：L416–429（86 词）、L527–541（73）、L591–610（70）、L547–556（65）、L444–470（65、62）、L835–847（61）、L859–876（58） | 22.9% 的句子超过 35 词，参考论文 2.6–8.7% | 5.1 | 平均 19–21 词 | 一句一个信息。例：L416–429 的 86 词长句 → 一张「候选配置」小表（目标 × BN 模式 × 预算）+ 一句 "We screened 36 configurations (Table x) on saved snapshots." |
| S3 | 例：L124–133（10 行里 5 个 every）、L329（一句 2 个）、L476–488 | every 每千词 6.3 个，参考论文 0.31–0.90 | 5.4 | — | 多数换成 "each" 或直接删（"after every round" → "after each round"；"every edge server applies" → "each edge server applies"） |
| S4 | so that：L133、L374、L494、L519、L536、L554、L692、L726、L840、L874；that is：L154、L303、L371、L384、L817 | so that 每千词 1.5 个（参考论文为 0），that is 1.4 个（参考 ≤ 0.31） | 5.3 | — | "so that" 多数可以拆成两句或删掉目的从句；"that is," 后面的内容要么并进主句，要么删 |
| S5 | 段首粗体小标题 30 处（L40、L65、L69、L75、L93、L116、L123、L152、L179、L300、L312、L337、L378、L416、L444、L472、L507–527、L679、L687、L718、L751、L781–835） | 几乎每段一个，读起来像幻灯片 | 5.7 | 参考论文只在并列条目的定义列表里用（LLM PDF p.33、p.35–36 的数据来源与超参数；Hexu 的 Step 1–4，PDF p.41–42）；Zainab、Hugo 的方法章没有 | 保留 4.3.5 Baselines 与 4.6 指标这两个「定义列表」（与 LLM 的用法一致）；其余去掉，换成子节或直接靠段首句 |
| S6 | 章导读 §4 · p.33 · L4–22（183 词）；§4.3 开头 L212–218；§4.1 的研究问题清单 L28–38 | 章导读逐节复述目录；4.3 开头再复述一次 | 0.2、1.4 | "This chapter describes the methodological framework of this thesis, explaining the process of data handling, model design, and evaluation of the proposed misbehavior detection approach. We begin by introducing the adversary model (Section 3.1) and outlining the research process (Section 3.2)."（Hexu p.39 / 17）；LLM 只有一句（p.33 / 15） | 章导读压到 3–4 句；4.3 开头删到一句；研究问题等第 1 章写好后改成一句引用 |
| S7 | §4.1–4.6 | 并列信息写成段落：三个阶段（L40–55）、三条设计要求（L227–246）、SAU 超参数（L378–390）、36 个候选（L416–429）、CCS 参数（L444–470）、6 项分层特有的选择（L602–608） | 5.8、5.9 | Hexu 用研究流程图 + Step 1–4（PDF p.40–42）；Zainab 用编号需求清单（PDF p.43）；超参数用表（Hexu 表 3.4 / 3.5，PDF p.51；LLM 表 3.2，PDF p.37） | 三阶段 → 流程图 + 编号步骤；设计要求 → 编号列表；SAU / CCS 超参数 → 一张「防御超参数」表（可以并进表 4.1）；36 个候选 → 小表；6 项分层选择 → 列表。题注密度能升到参考范围（≥ 6 个每 10 页），正文同时变短 |
| S8 | §4.6 · p.51–52 · L792–834 | 攻击成功率、干净精度、trigger margin 只用文字定义，没有公式 | 3.3 | "Accuracy measures the overall proportion of correct predictions. … [公式] … This metric provides a general sense of correctness but can be misleading under class imbalance."（Hexu p.54 / 32） | 三个核心指标各给一个编号公式 + 一句含义 + 一句注意事项（ASR 的注意事项 = 饱和时用 margin；干净精度的注意事项 = 低估，见 L809–814） |
| S9 | §4.3.1 · p.38 · L227–246；§4.3.4 · p.43 · L434 | 设计要求用结论口吻陈述第 5 章才证明的结果（"The benign clients of the attacker edge are compromised as soon as poisoning starts"） | 0.3 | 参考论文用需求引出设计（Zainab PDF p.43），不在方法章里先讲自己的结果 | 每条改成「\cref{…} shows that … ; a defense must therefore …」的前向引用；或者在 4.3.1 开头明说「以下三条来自第 5 章的测量」 |
| S10 | 全章 | 篇幅 6 635 词，超过参考论文最长的一篇 | 7.1 | Hexu 约 4 100 词 / 18 页 | 可删的候选：4.3.4 的 CCS 实现细节（L444–470，297 词一段）→ 表 + 两句；4.7（L851–876）压到一段；4.4 开头的配置生成细节（L550–556）删到一个从句；4.3.2「Relation to existing work」压到三句（细节归第 2 章） |

## 四、可改

| # | 位置 | 问题 | 条目 | 建议 |
|---|---|---|---|---|
| C1 | §4.2 L160–161 | 式 (4.1)、(4.2) 编了号但正文没引用（只引了 (4.3)） | 6.3 | 正文引用它们，或改成不编号 |
| C2 | L133、L194、L237–239、L253、L331、L853 | 铺垫与漂亮的收尾句："so that a measurement never alters the training it measures"、"The figure only illustrates the definitions"、"The last point at which an institution controls what leaves it, and what it accepts"、"after all"、"The edge is the natural place for this step"、"Some questions are answered more cheaply, and more precisely, on a frozen model than in a new training run." | 5.10、5.11 | 删掉或换成具体陈述（例："The edge is the natural place for this step:" → 直接说 "The edge server is trusted, holds clean data and acts before the cloud aggregates."） |
| C3 | 全章 `\emph` 25 处 | 强调太多 | 5.12 | 只在第一次定义术语时用 |
| C4 | §4.4 · p.45 · L550–556 | 配置怎么生成（模板、哈希）是工程细节，参考论文的方法章不写这一层 | 7.2 | 删到一句 "All configurations were generated from one template and recorded with each result."，或移到附录的可复现性说明 |
| C5 | 全章 | 叙述方式偏静态（"X is Y"），参考论文按时间顺序叙述「我们做了什么」 | 5.14 | 「How the configuration was chosen」那段的写法（L416–429，拆短之后）就是对的方向；4.4、4.5 可以照这个方式改：「We first …, then …」。参考 "After obtaining only seven records of data from the previous step, we recognized the inadequacy of this dataset for effective model training. Consequently, we opted to …"（Zainab p.49 / 27） |
| C6 | 表 4.3「Preprocessing」行（L630） | 理由写的是事后读数（官方预处理下干净精度约低 0.10，来自一次事后判据、有混杂） | 2.3 | 加 "in an exploratory comparison"，或换成不依赖这次读数的理由 |

## 五、若只改五处，改这五处

1. **M1**：上传前加固归到「减少灌入」，正文、表 4.1、算法 1 一起改，并重写 4.2 末段的三种作用方式。
2. **M2 + M3**：建全书符号表，消除 α、β/γ、λ、ε、p、R 的一词多义和 "reference" 的三义。
3. **S1 + S2**：所有分号拆句，所有超过 45 词的句子拆开（按 tex 计共 22 句，S2 列了最长的几句）。
4. **S5 + S7**：去掉普通段落的粗体小标题；三阶段、设计要求、SAU / CCS 超参数、36 个候选改成列表和表格。
5. **M4 + M5**：五处无出处的说法给出处或改成事实陈述；补齐复现所需的五项细节。

## 附：这一轮没查的

- 第 2.4 条（每个数字对 `FACTCHECK.md`）：起草时已逐个对过（`FACTCHECK.md` 第 4 章，含 2026-11-30 新增的 14 行），这一轮没有重对。
- 第 6.5 条（每个 `\cref` 指向的内容）：只抽查了指向第 5 章的几处；第 5 章还没写，指向它的结论要等第 5 章写完再核。
- 三处红色占位框（阶段一复现的数字、两组集群结果）等作者的材料，不算审稿意见。
