# 第 3 章审读进度（2026-12-02 夜起）

范围（作者 2026-12-02 确认）：`latex/Sections/03_adversary.tex` 的 **3.8 System Model** 与 **3.9 Threat Model**；这两节审完，加上第 4、5 章，就是审阅完成的实验部分。
计划与核对重点见 `../current-focus.md` 的「下一个会话：第 3 章审读计划」。流程、页面块号规则（`s<节号><a|f><轮次>`）、工作流教训见 `ch5-progress.md`。
章里其余节（3.1–3.7、3.10）这一轮不审；前半部分的修订草稿（`../outlines/ch3-adversarial-system-model.md`、`../drafts/ch3-part-a-draft.md`）作者说「现在不关心」，先放着。

编译基线（2026-12-02 夜实测）：`python3 harness/thesis_pdf.py build --out scratch/thesis.pdf` → 0 个错误、4 个未定义引用。节号取自该 PDF：3.8 System Model（第 57 页起）、3.9 Threat Model（第 60 页）、图 3.1、表 3.2、表 3.3、式 3.4–3.9。

## 第 1 轮审读页（2026-12-02 夜，等作者；**tex 没有改**）

| 节 | 块号 | 页面 | 卡片 |
|---|---|---|---|
| 3.8 系统模型 | `s38a1` | `https://claude.ai/artifact/XyymzFyDamxCYMZHX6RgYb` | S0–S10 十一张 + 白话卡 W（BN 统计量）+ Q1–Q3 |
| 3.9 威胁模型 | `s39a1` | `https://claude.ai/artifact/1SsqMma8wwJkbUwoJHVCut` | T0–T7 八张 + 白话卡 W（ξ 与 δ）+ Q1–Q3 |

读回：`ArtifactData` 的 `query`，集合 `review`，`where: [["block","==","s38a1"]]`（或 `s39a1`），核对每张卡都有状态。**页面生成脚本与数据文件在会话临时目录，不入库**；要重做就照 `tools/build_review_page.py` 的文件头。

### 我核对到的事实问题（都对着代码，来源写在页面各卡里）

3.8：
- **BN 统计量「私有」**：原文说私有 = 从不进聚合，又说统计量被上传。代码里统计量在「主干」索引中，被边缘平均、再被云平均（FINDINGS F-123）；真正私有的是客户端收到新模型时换回自己那份。表 3.2 这一行 Edge average / Cloud average 写 no 是错的（应 yes）；图 3.1 图例同样。
- **参与次数**：「每个客户端参与次数相同」不对，边缘内是随机抽的，只在期望上 10%。
- **有效轮下标**：式 3.4 的 r 从 0 起，代码与第 4 章（云轮 51–60）都从 1 起；学习率首轮是 0.1·0.992¹。
- **式 3.8 求和下标** e=1..E 与边缘 0–3 不符。
- 聚合：BN 统计量也被平均，式里没写；「in all our partitions」说宽了（不分层的 CCS 线客户端不等大）。
- 其他：`aggregation period` 与全书 `cloud cycle`；`\label{sec:sys-local}` 没人引用；θ 记号上下标两种写法；图 3.1 只画上行、图注与图例重复；评估模型首句无出处；上传的是完整权重列表（含分类头）。

3.9：
- **ξ 在哪个模型上算**：训练时是每个恶意客户端自己当时的模型（`client_badpfl.py` 的 `on_batch`），只有**评估触发器**用「按种子固定的一个攻击者的当前个性化模型」。原文把评估的写法写进了训练时的触发器；「as in the official code」也说多了（官方用上次训练后的陈旧模型）。第 435 行 TODO 的答案：评估用 current，已证实（REPORT §3.6、AUDIT A02 / D-033）。第 4 章 4.7（tex 第 833 行）同一句「follows the official code」要一起改。
- **Knowledge 段承诺了没做的实验**：「a minimal adaptive adversary is run as a supplementary experiment」与第 4 章 D3「we did not test adaptive attackers」矛盾，且 `sec:adaptive` 未定义。
- 「participate whenever sampled … always online」不是能力（`forced_participation: false`）；「convergence-gating」是内部叫法（应指 5.1.2、5.1.4）；生成器每次被抽中先训 30 步、Adam；「compromised institution」与「compromised edge servers 不考虑」读起来冲突；「two placements」写了三种；表 3.3 把正文重说一遍；第 469 行 TODO（云是否遵守协议）要作者定。
- 生成器优化器 Adam 是仓库代码里的事实，**官方是否也用 Adam 我没查**。

### 问题（每页 3 个）
- 3.8：Q1 θ 记号怎么统一；Q2 有效轮从 1 还是 0 起；Q3 要不要写「上传完整权重列表、分类头被丢弃」（并提到表 4.5 与 3.8 的重复）。
- 3.9：Q1 Knowledge 里那句承诺怎么办（倾向删）；Q2 表 3.3 保不保留（倾向删）；Q3「云遵守协议」是否有意假设。

### 作者回复后要做的（计划）
1. 读回两页，核对每张卡有状态；只做作者明确要求的改动；改 tex 前备份 `03_adversary.tex`，改完用「未定义引用数（现 4，若删 `sec:adaptive` 则 3）与章节标题数」核对。
2. 编译 → 落实稿页（`s38f1` / `s39f1`，英文栏从 `pdftotext -layout` 取），标出与改写不同处。
3. 连带：第 4 章 L833 的「follows the official code」；`FACTCHECK.md` 补第 3 章行（拓扑、划分、学习率、聚合、触发器构造、布点、干净集）；`STYLE.md` 术语表里「aggregation period」。
4. 全书统一（不在这一轮）：表 3.3 位置（浮动体）、θ 记号若改要同步第 4 章宏。

## 3.8 作者回复与落实（2026-12-02 夜）

- 审读页 `s38a1` 读回：S0–S10 与白话卡 W 全部 ✔；Q1 = 记号统一成上标 c / e / p，Q2 = 有效轮从 1 起，Q3 = 写半句（上传完整权重列表、边缘丢弃分类头）。全部与建议一致。
- **tex 已改**（`03_adversary.tex`）：式 3.4（r 从 1 起）、式 3.7 后加 BN 统计量也被平均、云聚合条件 `t mod R = 0`、式 3.8 求和下标 e=0…E−1；表 3.2 BN 行改 yes / yes / replaced + 新脚注；`aggregation period` → `cloud cycle`；评估模型删首句；图 3.1 加下行虚线箭头（云节点上移、上下箭头平行错开）、图例精简。编译：0 个错误、4 个未定义引用（与基线相同）。
- 落实稿页 `s38f1`：`https://claude.ai/artifact/GteCEwq3NzCVikagjXo7rv`（11 张卡，等作者点 ✔）。图 3.1 的版面改动（云节点上移等）不在审读稿里，已在 S10 卡里写明。
- 3.9：审读页 `s39a1` 等作者回复。作者问是否需要 Bad-PFL 文献或代码：不必须；官方评估 ξ 用上次训练后的陈旧模型、官方训练时 ξ 的细节两处出自 AUDIT 记录，若作者提供 `fba.py` 可直接核对。
- 连带待办（3.9 通过后一起做）：第 4 章 L833「follows the official code」；`FACTCHECK.md` 补第 3 章行；`STYLE.md` 术语「aggregation period」→ cloud cycle。

## 3.8 落实稿与 3.9 的作者回复（2026-12-02 夜）

- 3.8 落实稿 `s38f1` 读回：S1–S10 全部 ✔，**S0 没有状态记录**（可能没点到，下次读回时提醒作者）。
- 3.9 审读页 `s39a1` 读回：T0–T7 全部 ✔；Q1 = keep（保留 Knowledge 最后一句，等导师决定）、Q2 = drop（删表 3.3）、Q3 = assume（写明云遵守协议，范围之外加「被攻陷的云」）；白话卡 W 没有状态。
- **T4 的 ✔（改写 = 删掉那句）与 Q1 = keep 冲突**：按存下来的选项写（保留）。后果是 PDF 里这句开头是「??」，且说有一个仓库里没有的补充实验。落实稿里单列问题 1 再确认（选 delete → 未定义引用 4 → 3，并改成「We did not test adaptive attackers」）。
- **tex 已改**：`03_adversary.tex` 的 3.9 整节按 T0–T7 改写（Capability 合并成一段，含 ξ、δ 的构造；删两个 TODO 注释；删表 3.3；「aggregation period」→ cloud cycle 的长度 R；范围之外加被攻陷的云）。第 4 章 `04_methodology.tex` 4.7 的评估触发器那句改为「ξ 在该客户端的当前个性化模型上算（官方代码用它最后一次训练后的模型）」（依据 AUDIT A02 记录，未直接对官方源码）。编译 0 个错误、4 个未定义引用（`sec:adaptive` 因 Q1 保留仍在）。
- 3.9 落实稿 `s39f1`：`https://claude.ai/artifact/3G6qNnfYX67odGfrXmDwRU`（T0–T7 + X1 表 3.3 已删 + X2 第 4 章改句 + 问题 1），等作者点 ✔。
- 其余待办：第 4 章 L93 还有「aggregation periods R」（与 cloud cycle 不一致，作者没提，待问）；`FACTCHECK.md` 补第 3 章行；`STYLE.md` 里没有「aggregation period」条目，不需要改。
