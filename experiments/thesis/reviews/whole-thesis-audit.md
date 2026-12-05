# 全文连贯性审查（2026-12-05）

> 范围：`latex/Sections/01`–`06` 加前置部分与附录，对着本会话编译出的 PDF（143 页，0 个错误、3 个未定义引用、1 个未定义文献）通读。
> 方法：逐章读章首导读与章末，核对「前一章的承诺 ↔ 后一章的交付」「各章对同一件事的说法」「第 6 章的每个数字对第 5 章」。
> **这份文件只记录问题与建议，tex 一字未改。** 每一项给出：在哪里、为什么是问题、建议怎么改、谁来拍板。
> 页数分布：第 1 章 5、第 2 章 33、第 3 章 7、第 4 章 23、第 5 章 26、第 6 章 5（含参考文献前）。

---

## 一、不处理就不能提交的（交付缺口）

| # | 问题 | 位置 | 建议 | 谁定 |
|---|---|---|---|---|
| A1 | **前置部分全是模板占位**：标题页（标题、作者、导师、考官、学位项目）、英文摘要、瑞典语摘要（Sammanfattning）、两套关键词、致谢、DiVA 信息；模板的说明文字还在 | `main.tex` 第 19–200 行 | 摘要最后写（第 6 章定稿后）；先决定标题。摘要不能带引用、缩写要展开、250–350 词 | 作者 |
| A2 | **没有附录，但正文三处指向附录**，PDF 里显示「??」：`app:retraining`（4.8、5.3.1）、`app:inconclusive`（第 6 章） | `04_methodology.tex:883`、`05_evaluation.tex:525`、`06_conclusion.tex:25` | 二选一：(a) 写一个短附录（重训探针的做法与结果、判不出的结论清单）；(b) 删这三处指针，把必要的一两句话挪进正文。我倾向 (b) 加一个很短的附录 A 只放重训探针 | 作者 |
| A3 | **`sec:adaptive` 未定义，且第 3 章与其余章节矛盾**：3.3「Knowledge」写「?? discusses an adaptive counter-strategy for each defense, **and a minimal adaptive adversary is run as a supplementary experiment**」；而 1.5、4.3.1 的 D3、5.2、第 6 章都说**没有测自适应攻击者** | `03_adversary.tex:316` | 删「is run as a supplementary experiment」；把「?? discusses」改成指向第 6 章讨论里的「自适应攻击者」一段（新章里要写） | 我改，作者确认 |
| A4 | **三个红框（`\needsinput`）还在正文里**：4.3.1 的 D3 后（是否补自适应实验）、4.5（官方代码在不分层设定下的复现值、哪两个结果没复现、80.29% / 97.95% 是否 CIFAR-10）、5.4 末（是否补基线） | `04:175`、`04:655`、`05:748` | 4.3.1 与 5.4：若不再补实验，改成一句局限 + 指向第 6 章；4.5 的复现值只有作者有 | 作者 / 导师 |
| A5 | **文献缺口**：2.9 的 RoHFL 是占位键 `TODO-RoHFL2023`；`main.bib` 里有 6 条 `% TO VERIFY`（作者首字母、卷号、页码）；GDPR / CCPA 的文号；Gupta 等条目来自作者口述、未读原文 | `02:473`、`main.bib` 942–986 | 作者给摘要 / 核对后补；2.10 的「检索日期 December 2026」投稿前重查 | 作者 |
| A6 | **图里还有旧文字标签**：图 5.10(a)、5.11 里写着「criterion 0.5」，其余图里的「accuracy threshold」「feasibility threshold」（交接已记）；图注已改成「goal」 | `harness/thesis_figures.py`；`FIGURE-NOTES.md` 图号仍是旧的 6.x | 改画图代码重画，同步 `FIGURE-NOTES.md` 与 `tests/test_thesis_figures.py` | 我改 |

## 二、章与章之间「承诺 ↔ 交付」对不上的

| # | 问题 | 出处（说） | 出处（做） | 建议 |
|---|---|---|---|---|
| B1 | **第 1 章说「Chapter 6 lists the contributions」，第 6 章没有贡献清单** | 1.3 末句 | 第 6 章 | 新第 6 章加「Contributions」一节（第 1 章 Q1 = sentence 已定：1.3 一句 + 第 6 章清单） |
| B2 | **5.5 末句「The next chapter asks what these results mean for where a defense has to act」，第 6 章没有这部分讨论**；第 5 章提纲、`STYLE.md` 2.5 都把「跨实验的综合、与文献的比较、对设计的含义」留给第 6 章；`o1a2` Q2 = 6 章，说好「综合讨论放进 5.5 与第 6 章」 | 5.5 末段 | 第 6 章现在只复述数字 | 第 6 章改成「讨论 + 结论」（见 `outlines/ch6-discussion-conclusion.md`） |
| B3 | **假设 1、2 的结论没有在第 5 章里下，第 6 章却用了「refuting」**：2.10 的表写 H2 在 5.1.2 检验，但 5.1.2 全节没有出现「Hypothesis 2」，5.2 开头说「tests Hypothesis 1」但结尾没有写「这一假设不成立」；第 6 章说「refuting Hypothesis 2」「refuting Hypothesis 1」。第 5 章自己有限定（5.1.2：攻击者所在边缘全部饱和，「on that side the experiment could not have detected a dependence」，结论只适用于到达受害边缘的峰值；5.2：只在「边缘只是轻度同质、攻击者不适应」下成立） | 2.10 表 2.7、1.4 | 5.1.2、5.2、第 6 章 | ① 在 5.1.2、5.2 各加一句明说结论与范围（我拟稿）；② 第 6 章不用「refute」，写「not supported in our setting」并带范围；③ 第 6 章的 Hypothesis 3 删掉（2.10 已定只有 H1、H2） |
| B4 | **1.8 对第 6 章的描述要跟着最终结构改**；1.5「Weaker baseline attacks and an adaptive attacker are left to future work (Section 6.3)」要与新节号一致 | 1.5、1.8 | 第 6 章 | 第 6 章定稿后用 `\cref` 重核 |
| B5 | **第 4 章的「预注册」与第 6 章的说法不一致**：交接已定「预注册只在第 4 章交代一次，结果章平白叙述」，第 6 章出现两次「pre-registered」，并写了「Two evaluation scripts were finalized after partial data arrival」「13 verdicts」等**第 4、5 章从没交代过**的流程细节 | 4.1、4.3.3、4.3.4、4.8 | 第 6 章 6.2 | 有效性一节只写读者能在第 4、5 章找到依据的事（数据在哪一步之后才定的规则，5.1 导读已有一句通用话） |
| B6 | **第 2 章（33 页）远长于约定的 22–25 页**；表 2.3–2.7 全漂到章末 | 全章 | — | 第 2 章已定稿，只处理版面（`\FloatBarrier` 或调整位置）；是否压缩由作者定 |

## 三、第 6 章现稿的问题（详见 `outlines/ch6-discussion-conclusion.md` 第一节）

1. **不是讨论，是第 5 章的数字复述**：RQ3 一段一口气放了约 25 个数字，读者读完得不到「所以呢」。
2. **用了正文里从没定义的词**：「C1 partition」「legacy split」「TV ratio」「head–body staleness」「last-trained personalized model」「flat CCS arm」「blocks labels」「rule edge cases」。第 4、5 章把同一个划分叫「institution-style partition」。
3. **违反作者定下的写作规则**：用「rule / verdict / pre-registered / the comparison is void」讲分析本身（句式黑名单）；「arm」；`\paragraph` 带到目录里变成「6.1.0.0.1」这样的 5 级编号（作者说 4 级标题「绝对不能」）；英式拼写「defence」7 处，全书其余是「defense」。
4. **与第 5 章不一致或说过头**：
   - 「refuting Hypothesis 1 / 2」超过第 5 章的限定（B3）。
   - 「Neither detection-free defence protects … and both fail when attackers are dispersed」：表 5.5 里加固在分散布点下 0.986 → 0.713（单种子），不是「失效」；5.5 本身写的是「edge-shared blocks lose most of their effect」。
   - 「SAU … accuracy cost ≤ 0.015」：5.3.2 写集中布点下降 0.012，分散布点（单种子）0.030 超过精度上限，第 6 章漏了后者。
   - 「edge-reference filtering … aids dispersed placement when paired with B=1」：表 5.5 里分散布点下单独过滤 0.607、加 B=1 是 0.622，二者没有改善；只相对「单独 B=1（0.956）」成立。
   - 「Coordinate-wise median is largely ineffective at either tier」漏了 5.4 自己写的限定「这不是公平检验（每次边缘聚合只有两三个上传）」。
   - 「percentile bootstrap intervals collapse to min–max」：第 4、5 章都没有提到自助法区间，第 5 章图都是最小到最大。
   - 「stalls at 0.30–0.62 ASR」：5.3.3 写的是 0.536（过滤单独，集中布点，受害边缘）与 0.607 / 0.622（分散）；0.30 的出处需要核。
   - 「erases the backdoor back toward the trigger floor over roughly 200 effective rounds」：5.1.4 写的是停止后观察了 200 个有效轮；持续时间（ASR 降到 0.5 以下）平均 32 个有效轮（分层）/ 40（不分层）；停止后 105–150 个有效轮时，超出底线的部分只剩停止时的 0.15 左右。「roughly 200」两头都对不上。
   - 「underestimates clean accuracy by 0.011–0.094 relative to the last-trained personalized model」：这两个数在第 4、5 章**都没有**（4.7 只说次要列每隔一个评估点算一次），是第 6 章单独引入的；要么在 4.7 / 5.x 报出来，要么第 6 章只写方向。
5. **缺的东西**：贡献清单（B1）、对「杠杆在机构边界」的讨论（B2）、与第 2 章文献的关系（Qin 等、Bad-PFL、CCS / BNGuard、SHIELD、Alqattan）、自适应攻击者逐防御讨论（A3）、「离线读数高估在线效果」的方法学提醒（5.3.2、5.3.3 各出现一次，第 6 章没收）、第 5 章交接里记下的几条待回答（洗掉量混着触发器漂移、饱和时看触发器间隔、周期 20 两格靠近自清洁阈值）。

## 四、术语与写法（全书）

| # | 问题 | 位置 | 建议 |
|---|---|---|---|
| D1 | 「defence」（英式）7 处 | 第 6 章 | 统一「defense」 |
| D2 | 「arm」两处（交接已记，未改） | 4.3.6「defense arm」、设置表「comparator arm」 | 改「defense」/「comparator」 |
| D3 | 第 6 章用词与第 4、5 章不一致 | 见上 3.2 | 全部改成第 4、5 章的叫法 |
| D4 | 「edge-shared blocks」「B = 1」「the shared block」混用 | 第 5、6 章 | 第一次写「edge-shared blocks with B = 1」，之后「edge-shared blocks」 |
| D5 | 「pre-upload hardening」「SAU」「adversarial unlearning」三个名字指同一防御 | 4.3.3、5.3.2、6 | 定名「pre-upload hardening」；SAU 只在说明它的算法处出现一次 |
| D6 | 「reference filtering / edge-reference filtering / filtering」 | 5.3.3、5.5、6 | 同上，定一个长名 + 一个短名 |
| D7 | 缩写术语表与 `\nomenclature` 为空；符号冲突（F 既是冻结特征提取器又是 2.1 的 F_i，α / λ / ρ / τ / E / B 等）作者说逐条改，**明细仍未给** | 2.1、3.3、`NOTATION.md` | 等作者的符号明细 |

## 五、已核、可以放心的（不用再查）

- 1.1–1.8 的事实：研究范围一句（CIFAR-10 / ResNet-10 / FedRep / Bad-PFL / 4 × 25）与第 3、4 章一致；节号全部是 `\cref`。
- 第 3 章系统模型与第 4 章式 (4.1)–(4.3) 的符号与定义一致（效应轮 t、云周期、θ^c / θ^e / θ^p）。
- 第 5 章导读对 5.1–5.5 的路线图与实际结构一致；表 5.5 的数与 5.3.1–5.3.3 正文一致。
- 第 6 章里与第 5 章逐字相符的数：0.996 → 0.281、精度降 0.002、注入 0.13–0.27 / 洗掉 0.11–0.22、0.781、0.184、0.52 / 0.73（旧划分）、B = 4 的 0.022、TV 比 0.79、每个边缘约 9,400 张训练图（25 × 375）。
