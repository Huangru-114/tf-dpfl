# 2026-12-12 交接（写作收尾，审阅台之前）

- 有效数字统一已完成（`b64b4a5e`）：第 4–7 章 2 位比率全部从判定文件重取 3 位，FACTCHECK「有效数字统一」一节 NF-01…24；阈值 / 设计值在 tex 同行写 `% numfmt-ok: 数 -- 理由`，`thesis_numfmt.py` 现在只报 10 处待定（洗掉速率 4 位 ×7、0.0985、GPU 小时 0.24 ×2）。
- 摘要（英 / 瑞）已按新结果重写（`a9151337`，352 词）。
- 相对 12-05 版的逐章改动清单：Claude Doc「论文相对 12 月 5 日版的改动（按章）」https://claude.ai/artifact/Pz7y4HqrniWbUQdceAJc7P ；修订对照 PDF `/mnt/project-files/thesis/diff-since-2026-12-05.pdf`；Overleaf 包 `overleaf-update-2026-12-12.zip`。
- 不能再跑实验（作者 12-11：权限已撤销）。FLTrust 红框保留给 Ahmed 看；MTH1 / MTF 只有两个种子。
- 下一步：审阅台一章一章过（作者要求每页先说明该章相对 12-05 的改动）；图表修改等作者给清单。

# 交接 —— 论文写作（2026-12-11，thread「完成 Ahmed 评阅前的论文修改」）

> - 计划表（Claude Doc）：https://claude.ai/artifact/VunkbE52LqvxiEDGtX3vpZ ；对表报告 `reviews/overleaf-sync-2026-12-11.md`；覆盖包在项目文件 `thesis/overleaf-update-2026-12-11.zip`。
> - 已写入 tex：5.3.4 伪造统计量（3 段 + 表 `tab:eval-adaptive`，均值（最小–最大）按 STYLE §四.6）、5.4.1 中位数参与率 0.2 一段、4.3.1 D3 句；「统计量不进受害者模型」改成「只在首次接收时进」（F-142），04 / 05 两处。FACTCHECK 5.3.4-k … m、5.4.1-d。
> - 作者已定：FLTrust 保留（FLTP → 只做集中 × 3 种子）；拓扑节先用两个种子写、标预读；图号与面板字母之间统一 `~`。
> - 待作者：两节落实稿审阅；表用均值（范围）还是逐种子；0.0985 写 4 位；有效数字两个边界问题进审阅台。

# 交接 —— 论文写作（2026-12-10）：**BNFD / MEDH 已回传并判定；5.3.4 / 5.4.1 提纲 + FACTCHECK + 有效数字分诊表已交付，等作者审；导师问能否 12-18 前答辩**

> **下个会话第一件事**：问作者 ① 对提纲（`outlines/ch5-evaluation.md` 末尾「增补（2026-12-10）」）的意见；② 下面四个问题的答复；③ 导师回没回「opponent / 考官要提前多久拿论文」、12-18 还是 1 月。
> 实验侧交接：`experiments/defense/edge-native/current-focus.md` 最上一节（补交命令、FLTP → FLT 流程、存档清单）。

- **新结果**（FINDINGS F-148 / F-149 / F-150）：
  - BNFD（分散 × 伪造统计量，N-020）：问题 1 `inconclusive` —— 统计量范数 AUROC 0.876 / 0.902 / 0.918 → 0.777 / 0.738 / 0.884，降 0.098 / 0.163 / 0.034，均值 0.0985（离门槛 0.0015，**不改规则**）；问题 2 `no_attack_cost`；参照分数 0.907 → 0.540（三个种子一致），漏网 0.05–0.43 → 0.69–0.99。`E/analysis/bnfd_verdict.json`。
  - MEDH（参与率 0.2 的边缘中位数，N-021）：`inconclusive`，受害边缘降 0.037 / 0.013 / 0.135，精度代价 ≈ 0。`E/analysis/medh_verdict.json`。
  - MTH1 / MTF：只有两个种子，预读 `topology_neutral`、干净精度分层低约 0.04 —— **不进正文**，等 s44。
- **已交付、等作者审**：
  - 提纲：5.3.4 自适应攻击者（分散 BNFD 为主 + 集中 B = 1 / 安慰剂补充，措辞「参照分数可被零代价伪造；统计量范数下降方向一致但幅度不稳」）、5.4.1 中位数第三段（MEDH）。
  - FACTCHECK「5.3.4 / 5.4.1 增补」（5.3.4-a … j、5.4.1-a … c）+ 重算命令 R7。
  - 有效数字分诊 `analysis/numfmt_triage.md`：扫全部章节共 182 处（含第 2 章 20 处文献原值）—— A（阈值 / 设计值 / 文献，不改）68、B（FACTCHECK 已有 3 位）19、C（回 JSON 重取）85、要定 10；取不回来的目前 0。
- **等作者拍板**：① 表 5.x 用「均值（最小–最大）」还是逐种子（建议逐种子，与全文一致）；② 集中 B = 1 放正文还是附录（建议正文）；③ 洗掉速率保留 4 位（建议是）；④ 表 5.5 的 GPU 小时 0.24 保留 2 位 + 表注（建议是）；另外 04:692 官方 Bad-PFL 复现数字只有作者有 —— 补上或删句。
- **审过之后的顺序**：写 5.3.4 / 5.4.1 正文 + 04:175 一句 + 第 6 章 RQ2 对应句 → 有效数字按分诊表改（先 B、再 C 按节：Observability → Propagation → …；A 类加进 `thesis_numfmt.py` 白名单并配测试）→ `harness/thesis_pdf.py build` + `diff` → 发改过的 .tex（Overleaf 覆盖）。
- **还缺的数据**：MTH1 / MTF s44 → 拓扑节（05:287）；FLTP → FLT → FLTrust 节（05:816）与表 5.5（05:846）。FLT 若 12-12 前没回 → FLTrust 写成局限或只写集中布点。
- **答辩时间线**（导师 12-10：「thesis 写完、代码数据文档存档、ppt、找 opponent、约时间；18 号前不行就 1 月」）：
  12-13（周日）发导师完整稿 · **12-12 晚定 18 号还是 1 月** · 12-14 定稿给 opponent / 考官 · 12-15–16 存档 + PPT · 12-17 排练。回复导师的草稿已在对话里给作者（不入库）；作者今天开始找 opponent，报「12-17/18 或 1 月上旬」两个窗口。
- **推送**：权限检查只认作者在对话里说「推送」；停止钩子的提示不算。

# 交接 —— 论文写作（2026-12-07 晚）：**按导师意见改了 03 / 04 / 05 / 06 四章；结果位置是 `\needsinput`，等补实验回传**

> - 计划：`REVISION-PLAN-2026-12-07.md`（导师意见逐条 → 实验 / 代码 / 论文改法）。实验侧交接：`experiments/defense/edge-native/current-focus.md` 最上一节。
> - 改了什么（发作者覆盖上传：`Sections/03_adversary.tex`、`04_methodology.tex`、`05_evaluation.tex`、`06_conclusion.tex`）：
>   ① 自适应攻击者：3.x 与 4.3.1 D3 指向新节 5.x「An Adaptive Attacker That Forges the Statistics」（`sec:eval-adaptive`，数据 = BNFD，N-020）；
>   ② 基线：表 4.x 中位数参与率 0.1 / 0.2、新增 FLTrust 一行与 4.x 一段（式 `eq:fltrust`）；5.4 拆成中位数（MEDH）与 FLTrust（FLT）两小节，并写明 BadNets / Blended / DBA 不跑的理由；
>   ③ 拓扑：「两种平铺设置」表（匹配平铺 vs 对照平铺）+ 新节「Effect of the Aggregation Topology」（`sec:topology`，数据 = MTH1 / MTF / SNAP，N-023）；
>   ④ 结论局限一句改成与上面一致。
> - 编译：`python3 harness/thesis_pdf.py build --out …` 通过（本地缺 STIX Two Text 字体的 3 条报错是模板字体，与正文无关；未定义引用只剩第 2 章原有的 `TODO-RoHFL2023`）。
> - 有效数字：规则见 `STYLE.md` §四（12-07 改：[0,1] 比率一律 3 位）。`python3 harness/thesis_numfmt.py` 列出 162 处待改（`analysis/numfmt_issues.json`），**回判定 JSON / FACTCHECK 取数，不能补 0** —— 下一轮做，改完 FACTCHECK 同步。
> - 图的格式意见（导师 Overleaf 批注）：用户说之后再处理。

# 交接 —— 论文写作（2026-12-07）：**下个会话按导师意见调整论文与补实验；先读实验侧现状**

> - 下个会话开场：先问用户导师的具体意见，再对照实验侧现状定改法。实验侧现状（哪些组已回传 / 没交 / 暂停、每组交之前要确认什么）在
>   `experiments/defense/edge-native/current-focus.md` 最上一节；补实验清单仍是本目录 `EXPERIMENT-REQUESTS.md`。
> - **4.3.1 的 D3 红框（自适应攻击者能否伪造上传的 BN 统计量）**：实验已做一半。BNFC（B = 1 集中、只打分）回传：伪造让参照打分（mix_res）的区分度从 0.996–0.999 掉到 0.56–0.59、
>   部署阈值下漏网 68–95%（诚实攻击者 0–3%）—— 「检测可以被伪造统计量绕过」这一半有数值证据（FINDINGS F-145）；
>   但「伪造削弱三层个性化」（受害边缘 +0.16–0.27）**解释未定**，可能只是训练轨迹分叉，安慰剂臂 BNFS 没交（集群暂时登不上）。**这一句论文里先别写成结论。**
> - 静态基线攻击（5.4 红框）、公平中位数 MEDF、自适应攻击者最小版（梯度置零）截至 12-07 **都没有结果**。
> - 导师若问机时：一卡三跑每 run 约 1.5 GPU 小时，墙钟约 65% 是评估与只读记录（edge-native FINDINGS F-146）。

# 交接 —— 论文写作（2026-12-05，深夜）：**简报已按作者在 `br1` 上的审阅改完**

> - 作者审阅（读回 `br1`）：删 C03、C25、C29、C30；改 C05、C14、C15、C18、C23、C24、C28、C31；C17 通过并问「是不是 5 个种子」（核对：参照过滤是 3 个种子，5 个种子的是统计量聚类）。处理对照在 `SUPERVISOR-BRIEF-SOURCES.md` 最后一列。
> - 新版：`SUPERVISOR-BRIEF.md`（中英）、`brief-chat/brief-zh.txt`（6 条）、`brief-chat/brief-en.txt`（6 条）；在线页同一链接已更新。改法：先给术语条（含触发器底线）、防御结果改成逐项列表（每个数字前写明指标）、解释「检验不公平」「离线 / 在线」、删去作者看不懂的术语、未做的实验改称「备选的简单基线与补充检验」、进度只写正文。
> - 注意：从简报删掉的「CCS 官方代码跑不起来」「统计量聚类 / 对抗训练不可比」论文里**仍然要补**（全文评估第二节第 4 条）；`gen_brief_review.py` 不再覆盖 `brief-chat/`。
> - 其余待办不变：第 6 章 `o6b1` 与第 6 章格式六条改法（`ch6-format-check-2026-12-05.md`）等作者；摘要 / 致谢 / 个人信息。

# 交接 —— 论文写作（2026-12-05，深夜）：**第 6 章格式核对（对照四篇参考论文）+ 简报审阅页 `br1` + 群消息中英文文本**

> - 第 6 章格式核对：`reviews/ch6-format-check-2026-12-05.md`。结论：导读、研究问题逐条回答、句长、分号、「we」密度相符；**偏离**四处——6.1 数字密度比四篇的结论高约 3 倍（6.6 对 1.6–2.1 / 100 词）、贡献与未来工作用了编号列表（四篇都没有）、局限两大段太密、与相关工作的比较只有一段（三篇单独成节且带表）、末尾写了伦理（无一篇这样做）。六条改法见该文件第三节；**草稿没动**，等作者审完 `o6b1` 内容后一次改。
> - 简报：`SUPERVISOR-BRIEF.md`（已按核对结果修了五处：4 核前提、过滤两项都略未达标、B = 4 超限、加固 +113–122%、衰减判定标签）；出处对照 `SUPERVISOR-BRIEF-SOURCES.md`（31 条）；审阅页 br1（https://claude.ai/artifact/NcA96c3UwtaVkZrrnKtCid，slug `aef89387-8373-4d4b-9ef0-7bd7af8862f2`，生成脚本 `reviews/pages/gen_brief_review.py`）；群消息 `brief-chat/brief-zh.txt`（4 条，每条 ≤ 560 字）、`brief-chat/brief-en.txt`（4 条）。在线简报页已更新。**没有数字不符**；9 条带「注」。
> - 核对中的新发现：① `registry.yaml` 的 TBH 与 MED 两组已开 `frozen_trigger`，可先零 GPU 做分解核查（已补进 `EXPERIMENT-REQUESTS.md` B3）；② 衰减的预注册判定标签是 `user_decides`，论文写的「退回底线」是作者的判断（D-076）；③ 论文 4.3.3 的「+116%」是种子 42 的单个数，三个种子是 113–122%；④ 论文里还没写「CCS 官方代码跑不起来」。

# 交接 —— 论文写作（2026-12-05，夜）：**第 6 章英文拟稿审读页 `o6b1` 已发，等作者审；另有三处小改 F1–F3 待作者点 ✔**

> - 页面 https://claude.ai/artifact/B3rcHMuukrCp3S2YvVdGzq（slug `51617243-e09e-4f2a-bd03-ad27c30fc4f6`，块号 `o6b1`；21 张卡 + Q1、Q2；读回 `db_query` collection `review`，每张卡要有状态）。生成脚本 `reviews/pages/gen_o6b1.py`；英文 tex 稿 `drafts/ch6-draft.md`。**第 6 章 tex 未改**。它取代 `o6a1` 里的第 6 章提纲卡（`o6a1` 的审查卡仍有效，也还没有状态）。
> - 按推荐默认写：6.1 先答研究问题、6.2 讨论七段、6.3 局限两段、6.4 贡献三条（无数字）、6.5 未来工作五条、6.6 伦理 + 收束；假设写「not supported in our setting」；**加固的地位、B = 1 还是 B = 2 主推——作者要和导师谈完才定，本稿只写事实**。
> - 作者点 ✔ 之后：按 `ch6-draft.md` 写进 `06_conclusion.tex`（`\textbf` 小标题、`\cref` 节号、定 `sec:discussion-adaptive` 之类的标签）→ 删旧第 6 章 → 改 1.8、1.5 的节号 → 编译 → 落实稿。F1（5.1.2 加一句）、F2（5.2 加两句）、F3（5.1.4 措辞、3.3 删错话）作者点后一并写。
> - 已做的机械改动（已提交）：「arm」三处、「earlier experiments / earlier Dirichlet partition」五处、5.5「at no accuracy cost」、图 5.10 / 5.11 的「criterion」→「goal」、图 5.14「normalisation」→「normalization」。
> - 等实验会话的结果才能定稿的句子：6.2 ⑤（自适应）、6.3（没测其他攻击；加固只跑一个配置）、6.5 第 1–3 条；4.1 的「confirmed」与 4.5 红框（阶段一复现数字）；5.4 红框。

# 交接 —— 论文写作（2026-12-05，晚）：**第 1–5 章全文读完；前置部分与附录已有草稿；完整评估见 `reviews/full-review-2026-12-05.md`**

> - **前置部分**：写在 `latex/Sections/00_preamble.tex`（填表式）与 `latex/main.tex` 第 20–75 行（摘要、瑞典语摘要、致谢）；逐项说明 `FRONTMATTER-GUIDE.md`。标题 / 关键词 / 两份摘要已有草稿；**学位、课程、作者、导师、考官、致谢只有作者能填**；瑞典语摘要待母语者核。
> - **附录 A（重训探针）**已写进 `latex/Sections/07_appendix.tex`（表中 12 档对 `analysis/d3pa2_frozen.json` 核过）；`harness/thesis_pdf.py` 的 `CHAPTERS` 已加 `07_appendix`。编译 0 错误、未定义引用只剩 `sec:adaptive`、未定义文献只剩 `TODO-RoHFL2023`。
> - **完整评估**（缺什么 / 哪里有错 / 前后不一致 / 结论说服力 / 迫切要补的实验）：`reviews/full-review-2026-12-05.md`。要点：阶段一复现结果没有出现；CCS 复现状态没交代；B = 2 按论文自己的目标优于 B = 1 却没进表 5.5；加固不达标却被称为 proposed defense；H2 的检验功效很弱；自适应攻击者 / 静态基线攻击 / 公平中位数**无结果，时间盒 2026-12-06**。
> - **实验清单（给实验会话）**：`EXPERIMENT-REQUESTS.md`（A 计划内、B 补强、C 加固深入、D 泛化）。论文会话只处理文字。「2026-12-06」是 D-135 ④ 自己定的内部时间盒，不是外部截止日期。加固分支只检验了一个配置、单种子离线筛选、`A-every` 等未实现（见该文件第三节）。

> - 审读页 `o6a1`（第 6 章提纲 + 审查）仍等作者答 5 个问题。

# 交接 —— 论文写作（2026-12-05）：**全文连贯性审查 + 第 6 章（最后一章）提纲已发，等作者审：页面 `o6a1`**

> 页面 https://claude.ai/artifact/UFDu9uDF1ptU98eZvjTRTe（slug `dca31b23-a3e7-4333-be63-3f3301bd7fb9`，块号 `o6a1`；19 张卡 + Q1–Q5；读回 `db_query` collection `review`，每张卡要有状态）。生成脚本 `reviews/pages/gen_o6a1.py`。
> 记录：`reviews/whole-thesis-audit.md`（全文审查：A 交付缺口、B 承诺 ↔ 交付、D 术语）、`outlines/ch6-discussion-conclusion.md`（新第 6 章段落级提纲）。**tex 一字未改。**
> 要点：① 前置部分（标题、摘要、瑞典语摘要、关键词、致谢）和附录全是空的，三处 `app:` 引用是「??」；② 1.3 承诺「Chapter 6 lists the contributions」、5.5 承诺下一章讨论，第 6 章都没有 → 第 6 章要重写成「Discussion and Conclusions」；③ 第 5 章没有对假设 1、2 下结论，第 6 章却写「refuting」，还有孤立的假设 3；④ 3.3 说自适应攻击者「作为补充实验运行」，其余章节说没测（`sec:adaptive` 未定义）——仓库里只有计划（PREREG-v2 §7，时间盒 2026-12-06），登记表无该组、无结果；ATK / ATKP 也无回传结果；⑤ 第 6 章与第 5 章有 6 处不一致（roughly 200 轮、0.011–0.094、bootstrap、加固分散布点、过滤加 B = 1、中位数限定）。
> 作者答复后：先在 5.1.2 / 5.2 各加一句假设结论 → 写第 6 章英文稿审读页 → 写进 tex → 统一术语（defence、arm）→ 摘要最后写。

# 交接 —— 论文写作（2026-12-04 深夜）：**第 2 章已通过（`s210f1` 全 ✔），tex 即最终版本**

> **2026-12-04 第 3 章已写进 tex**：新 3.1（形式化 + 3.1.1 指标）按 `o3a1` 落实，章名 System and Threat Model；落实稿 `s31f1` 等作者点 ✔（https://claude.ai/artifact/WzVFDWDvV8qB3EURkeA3Lc）。第 3 章还剩：`sec:adaptive`（`s39f1` T4）、冻结特征提取器 F 的符号（等作者符号明细）。详见 `reviews/ch2-progress.md` 末节。

> **最新（12-04 夜，晚）**：**第 1 章已写进 tex**（`01_introduction.tex`），落实稿 `s1f1` 等作者点 ✔（https://claude.ai/artifact/BzYskkhR2QgsyofyVv3ivr，slug `59046cda-1aa7-4a92-9ffc-00b985a74817`）。下一步：第 3 章 `o3a1`（3.1 英文拟稿；作者只点了 A、I）→ 写 3.1 进 tex。细节见 `reviews/ch2-progress.md` 末节。

# 交接 —— 论文写作（2026-12-04 深夜）：**第 2 章文字全部写完；2.10 与章导读的落实稿 `s210f1` 等作者点 ✔**

> 读回 `s210f1`（slug `9d025721-2032-491f-91ff-1aad3d8d1645`，块号 `s210f1`，每张卡要有状态）。第 2 章遗留：RoHFL 摘要（正文 `[TODO-RoHFL2023]`）；2.9 里 FLVaccin / FeatShield / RaSA / Hier-pFedMe / PHE-FL / SHFL 的待核（`reviews/ch2-s29-literature-todo.md`、`FACTCHECK.md` 2.9 分区）；全章表格版面；**投稿前作者自己再查一次文献，改 2.10 的「early December 2026」**。第 3 章审读由另一路在做（见下一节的 `o3a1`）；`03_adversary.tex` 里残留的 Research Gap 半句我已删。

> **最新（12-04 夜）**：第 1 章文字审议稿 `s1a1` 已发（https://claude.ai/artifact/BHAkb7RTrBYUKdZ5tmnXJC，slug `533d4be7-e46a-4f03-a391-b93690b8f9c5`，英文稿 `drafts/ch1-draft.md`），等作者审；通过后写进 `01_introduction.tex`（删模板占位引用与 `\gls{IoT}` 孤行，三处【作者】加红框，补 `sec:ethics` / `sec:rqs` 标签）。第 1 章提纲页 `o1a2` 与第 3 章 `o3a1` 仍待作者点。

# 交接 —— 论文写作（2026-12-04 深夜）：**第 2 章只剩 2.10 + 章导读，审读稿 `s210a1` 已发（作者未审）；2.9 落实稿 `s29f1` 等作者点 ✔**

> `s210a1`（slug `84ebf6d3-f4d5-4963-876f-a3acb56189ef`）与 `s29f1`（slug `d24b54fe-ed8e-49a5-9617-3522f0e8e3f3`）都要读回、核对每张卡有状态。2.10 审过后的写入步骤见 `reviews/ch2-progress.md` 末节。第 2 章写完后：全章版面（表漂移）与 2.9 的 [待核] 文献（`reviews/ch2-s29-literature-todo.md`）；然后第 3 章。

# 交接 —— 论文写作（2026-12-04 夜，新会话）：**作者要求开始审第 1 章与第 3 章；两页已发，等作者审：`o3a1`（第 3 章 3.1 英文拟写稿 + 杂项）、`o1a2`（第 1 章提纲第 2 版，已按 4 篇参考论文第 1 章重排；`o1a1` 作废）**

> `o3a1` https://claude.ai/artifact/Kz6Hbhe2zzi57yhdyGGpje（slug `99bd2603-982e-4f8c-8b59-acb55dfcfb8d`）；`o1a1` https://claude.ai/artifact/M68MY1gnmky1kCyGbKcdt3（slug `a2ae062e-2929-4924-83b1-af46c99f0538`）。读回方法与要点见 `reviews/ch2-progress.md` 末节。
> 作者通过后：3.1 写进 `03_adversary.tex`（合并现 3.1 + 3.2 + 3.2.1，保留标签 `sec:backdoor-formal` / `subsec:metrics`，删空的 Research Gap 节，改章导读与章标题，删 MTA）→ 落实稿 → 第 1 章提纲通过后再写正文（先重算 GPU 小时）。2.9（`s29a1`）与 2.8 落实稿（`s28f1`）仍等作者点 ✔。

# 交接 —— 论文写作（2026-12-04 深夜之后）：**2.9 已写进 tex，落实稿 `s29f1` 等作者点 ✔；文献清单 `reviews/ch2-s29-literature-todo.md`（6 个 TODO- 占位引用待补 bib、其余待对原文）**

> 下一步：作者点 `s29f1`（slug `d24b54fe-ed8e-49a5-9617-3522f0e8e3f3`，读回 collection `review`、块号 `s29f1`，每张卡要有状态）；作者上传 PDF 后把 2.9 的 [待核] 逐条核掉（更新 `FACTCHECK.md` 2.9 分区与 bib）；然后写 **2.10 研究空白与假设**（H1、H2；FoggyTrust 在此再引用一次），章导读最后写；4.3.2 压缩（Q3 = later）与 `04_methodology.tex` 第 653–655 行 `\needsinput` 的删除仍待作者开口。

# 交接 —— 论文写作（2026-12-04 深夜之后）：**2.8 已写进 tex，落实稿 `s28f1` 等作者点 ✔；2.9 审读稿 `s29a1` 已发，等作者审**

> 读回：`s28f1`（slug `60b860b9-f847-437a-bb30-066677f03044`）、`s29a1`（slug `637768e4-a9cf-4292-847c-7993d0761a59`），`db_query` collection `review`；**每张卡都要有状态**。
> 2.8 的审读结果与落实见 `reviews/ch2-progress.md` 末三节；2.9 注意：**本会话没读过 2.9 涉及的原文**，卡里标了 [待核]，作者上传 PDF 后逐条对原文核并更新 `FACTCHECK.md`。2.9 落实时要连带：删现有「Related Work」里与 2.1–2.4 重复的部分（标签 `sec:rw` 被 4.3.2 引用）、压缩 4.3.2 的 FLVaccin / FeatShield 描述（视 Q3）、补 bib。第 4 章第 653–655 行的 `\needsinput`（80.29% / 97.95% 已核对原文，可删）还没动。

# 交接 —— 论文写作（**最新见「〇〇　2026-12-04 深夜交接」：2.8 等原文**；以下为 12-04 晚的旧标题）：**第 2 章重组中；已改完 2.1–2.3 初版，作者要求撤掉 2.4 并按往届论文风格重做；先读下面「〇·零·零」**

## 〇〇〇　2026-12-04 深夜（再晚）：**作者已发来两篇原文，2.8 对照原文的重审已完成，等作者在 `s28a1` 上审**

作者发来 Qin 等（KDD 2023）与 Bad-PFL 原文，重审 2.8。结果与页面见 `reviews/ch2-progress.md` 末节、`outlines/ch2-s28-audit.md`（含建议英文稿）、`FACTCHECK.md` 的 2.8 分区。页面 https://claude.ai/artifact/NaVCuCnCBpvaxZLoNEYoh4（slug `aebcd69c-7ece-4ddc-8a38-1263295c9953`，块号 `s28a1`，卡 A/P1/P2/P3/P3b/P4 与 Q1–Q3，**读回前先核对每张卡都有状态**）。要点：之前删错了「四种攻击、六种方法、600 个实验」；「ASR < 30%」不是 Qin 的数。**tex 未改**；作者审过再写入 `02_preliminaries_and_rw.tex`（2.8 尚未在 tex 里）。节号：12-03 版 2.8 = 12-04 撤掉 2.4 后的 2.7。

> **对上面「〇〇」节第二条的回答**：B3 的数字已逐表对原文核过（`FACTCHECK.md` 2.8-8 … 2.8-17），**全部与原文一致**；数据集：表 1、表 3 的标题明写 CIFAR-10；表 4、表 21 的标题没写数据集，只有附录 B.2「未特别说明则沿用 §4.2 的设置」（§4.2 = CIFAR-10），所以这两张表是推断为 CIFAR-10。`04_methodology.tex` 第 653–655 行的 80.29% / 97.95% = Bad-PFL 表 1 / 表 3 的 CIFAR-10、FedRep、不设防，**可以删掉那个 `\needsinput`**（本会话没动第 4 章，等作者审完一并改）。「ASR < 30%」确实不是 Qin 的数（是 Bad-PFL 引言的转述）；「四种攻击、六种方法」确认有出处。Simple-Tuning 的定义已核（Qin §6）。


## 〇〇　2026-12-04 深夜交接（**最新，先读这一节**）——2.8「个性化作为隐式防御」**暂停，等作者给 Qin 与 Bad-PFL 原文**

**作者原话**：这是第二章的关键部分，不能瞎写；下个会话他会上传 **Qin 等（KDD 2023）与 Bad-PFL（ICLR 2025）原文**，读完再写。他对 B3 里的几组数字「感觉很可疑」。

### 一、状态（读回自页面 `s27b1`，slug `e11d3451-e8d0-41d6-84e8-aa7a2abdecd5`，https://claude.ai/artifact/UoHdQKGNKfAtPUedGzspm2）
| 卡 | 作者 | 含义 |
|---|---|---|
| F1 / F2 | ✔ | **2.7（异质性与分层）与 2.6 两处前向承诺定稿**（tex 已写，`227e10b`） |
| B1（2.8 开头：Qin 等） | ✔ | 但只是摘要级的写法；下面「原文到了以后」要用原文复核 |
| B2（机制：为什么私有头稳） | **✎「我给你上传 qin 的原文，你读了之后再说」** | 暂停 |
| B3（Bad-PFL 与数字） | **✎「同上，我给你 bad-pfl 全文后你再核对，我感觉你给出的几组数字很可疑」** | 暂停；数字一律作废，见二 |
| B4（两条结论） | ✔ | ⚠ 其中「FedRep 在 Bad-PFL 下攻击成功率高于 97%、微调不降」依赖 B3 的数，**原文核过之前不算通过** |
| Q1 Simple-Tuning | 选 **send**（我发原文） | |
| Q2 私有头一段 | 备注「同上，你看了原文后再说」 | 没选 |
| Q3 Bad-PFL 细节量 | 选 **full**（触发器 + 消融 + 微调 / Simple-Tuning 数字） | 前提是数字核对过 |
- `s266f1`-F1（FedBN 完整段）库里仍是旧批注，作者未重勾；tex 本来就是完整的。**不要当作未决问题反复问**，下一页顺带提一句即可。
- **2.8 一个字也没写进 tex**。`03_adversary.tex` 里旧 `sec:def-pfl` 节（第 57–66 行）原样还在；新 2.7 之后的「Related Work」暂时编号 2.8。

### 二、**哪些「数字」不可信、为什么**（下个会话先清掉）
1. **B3 里的全部数字**（FedRep 去 δ 97.95 → 12.82、去 ξ → 79.32；微调 15 / 30 / 45 步 97.31 / 97.76 / 97.01；Simple-Tuning 88.82、IBA 49.31、PFedBA 42.36）来自 `experiments/defense/edge-native/LITERATURE.md` 第 2.1 节——那是**更早的会话**对着原文 PDF 摘录的；本会话**没有重读原文**，摘录里**没有写这些表用的数据集**（旧草稿写 CIFAR-10 是未经核对的补充）。作者怀疑它们。**当作未核实的二手数字**。
2. **`04_methodology.tex` 第 653–655 行已经写了「原文报告 FedRep 无防御的干净精度 80.29%、ASR 97.95%」**，且自带 `\needsinput`：「请确认这两个值是论文里 CIFAR-10 的值」。**这两个数就是上面第 1 条里的数**——读原文时一并核，核错要改第 4 章。
3. 「后续工作把部分共享方法的 ASR 降到 30% 以下」：**没有出处，已删**，别再加回来。
4. 「Qin 等测了四种攻击、六种个性化方法」：摘要级**已核**（检索结果：4 种广泛使用的后门攻击 × 6 种 pFL 方法，FEMNIST 与 CIFAR-10，共 600 次实验；部分共享的方法如 FedBN、FedRep「显著提高」鲁棒性，整模型共享的没有）。我先前说「没有证据」是错的，已更正。但仍是**摘要**，正文没读。
5. Simple-Tuning 的做法（「重新初始化并重训分类头、用干净本地数据」）：**没有核到**。摘要只说「轻量防御、经验上提高防御表现」；Bad-PFL 表 21 只给结果不给定义。**原文读到之前不写做法**。
6. 容器**连不上 arxiv.org**（DNS 失败）。WebSearch 能给摘要级信息，WebFetch / curl 不行。原文只能靠作者上传。

### 三、原文到了以后的做法（**逐条对着原文，不凭记忆；每个数字记「表号 / 页 / 数据集 / 设定」**）
**Qin 等**：
- 摘要原文；4 种攻击、6 种方法各是什么、数据集、模型；
- 「部分共享更稳」的**他们自己的论证**（有没有「阻断触发器传播」之类，在哪一节）→ 若有，B2「我们的解读」改成有出处的一句；
- Simple-Tuning 的**精确定义**（重置什么、用什么数据、几步、与微调的区别）；
- 是否有「ASR 低于某值」的说法（用来判断旧稿「30%」是不是出自这里）；
- FedRep / FedBN 在他们的设定下的数字（若要引）。
**Bad-PFL**（`LITERATURE.md` 2.1 的摘录**逐表复核**）：
- 表 3（清除前 / NAD / I-BAU / FT-15 / 30 / 45）、表 4 / 18（消融：去 δ / 去 ξ；δ、ξ 预算扫描）、表 21（Simple-Tuning / BAERASER / MAD）、表 22（Neural Cleanse / STRIP）：**每个表的数据集、模型、PFL 方法、攻击者数、轮数**；
- 80.29 / 97.95 是不是 **CIFAR-10、FedRep、无防御**（第 4 章 `\needsinput` 的问题）；
- ASR 的口径（是否过滤目标类；LITERATURE 与旧草稿说「不过滤」，核）；
- 触发器式 5–7（δ 的定向生成器、ξ 的单步符号梯度、ε / σ 取值），对比本仓库 3.3 威胁模型的写法；
- 摘要里的三条（手工触发器不持久、自然特征触发器、对带最先进防御的方法有效）与正文对应处；
- 原文对「为什么微调反而使后门更持久」的**原话**（LITERATURE 写的是：三种方法都在自然数据上微调，而 Bad-PFL 的后门来自自然数据本身）。
**产出**：先把核对结果写进 `FACTCHECK.md`（新增 2.8 一节，逐数字：句子 → 原文表 / 页 → 一致 / 不一致），**再**改 `LITERATURE.md` 2.1 里不一致的行，**再**做 2.8 的第二版审读页（`gen_s27b2.py`，沿用 `gen_s27b1.py` 的 B1–B4 结构，但每个数字旁标表号）；作者审过再写 tex。

### 四、已定的写法（不用再问，除非原文推翻）
- 作者在 B1 ✔：开头一段（摘要级的 Qin 等）可用；B4 的**结构**（两条结论：个性化的鲁棒性是有条件的；评估必须在个性化模型上逐客户端报告）可用，但数字部分待核。
- 2.8 的标题定为「Personalization as an Implicit Defense, and How Bad-PFL Breaks It」；`sec:def-pfl` 标签保留（第 4 章有引用）。
- 第 2 章不剧透结果、不放本文系统的参数；「federation(s)」一词禁用；别人论文的描述只写读过原文的，只见摘要的写「根据其摘要」；θ 记参数。

### 五、第 2 章剩余（顺序不变）
- **B**（本节，等原文）→ **C** 分层 / 个性化设定下的防御（草稿 3.8 + 旧 Related Work 的 Hier-pFedMe / PHE-FL；候选 FLVaccin、FeatShield、PFL-ALP、RaSA 要先核 bib 与摘要）→ **D** 旧「Related Work」并入 C → **E** 研究空白与 H1 / H2（草稿 3.11，tex 现在只有一个半句的壳；不列 H3）→ **F** 第 2 章引言（≤4 句，最后写）→ **G** 收尾：表 2.4 / 2.5 浮动体位置、术语表长展开、`\nomenclature` 为空、符号冲突（α/λ/ρ/τ/E/B/F，作者要逐条改）、DBA / CerP / Neurotoxin / HierFAVG 的描述未对原文核、IBA / PFedBA / GDPR / CCPA 的 bib 核对、**2.5.2 里 IBA / PFedBA 的描述（`02_preliminaries_and_rw.tex` 第 250 行附近）也未对原文核**。
- 第 3 章：H 引言重写（现稿第 4 行还是旧稿，引用已改指 `sec:hetero-defense`）；I 3.1 形式化与指标（去 MTA 缩写、ASR 只数非目标类、TPR / FPR 只限过滤型防御）；J 系统模型与威胁模型（已审定稿）改节号并核 `\cref`（系统模型现在编译成「Section 3.5」之类旧号，正文里有多处指向它）；K 删被搬走的节。
- 第 6 章约第 28 行写着「Hypothesis 3」，要改成不依赖 H3 编号的说法。

### 六、工具与命令（照旧）
- 页面：`reviews/pages/gen_s27b1.py`（B1–B4 的中文全译、旧稿、改写都在里面，可直接复用改数字）；构建 `python3 reviews/tools/build_review_page.py --data … --block … --out … --title … --h1 … --h2 … --lead … --qlead … --export …` → node 语法检查 → `publish_files`（不传 `shared_live`）→ `declare_capabilities {"db":{}}`（要 slug + base_version）。读回 `db_query`，`collection="review"`，**不带 filter 参数**（会 400），整库读，按 `data.block` 前缀筛。
- 编译与测试：`python3 harness/thesis_pdf.py build --out scratch/thesis.pdf`（基线 0 errors / 4 undefined refs / 0 undefined citations）；`pdftotext -layout scratch/thesis.pdf scratch/thesis.txt`；`/opt/venv311/bin/python -m pytest tests/test_thesis*.py -q`（46 passed, 1 skipped）。
- 提交：分支 `claude/gallant-feynman-tu090c`，不开 PR；提交尾注两行（Co-Authored-By、Claude-Session）。最近提交：`227e10b`（2.7 写入 + s27b1 页面）。

> **12-04 深夜更新（第 2 章）**：2.1–2.5 定稿；2.6.1–2.6.7 已写进 tex（2.6.6 BN、2.6.7 对抗样本的落实稿 `s266f1` 等作者点）；下一步 2.7（个性化的隐式防御 / Bad-PFL）→ 2.8–2.9 → 章导读最后写。详见 `reviews/ch2-progress.md` 末节。表 2.4 / 2.5 漂到章末是遗留的版面问题。
## 〇·零·零·零　2026-12-04 深夜（**最新；先读这里，再读下面**）

- `o2c1` 作者未在页面上点；他在对话里答了三问：**Q1 符号冲突 = 逐条改（明细还没给，α、λ、τ、E、B、F 等待他列）；Q2 文献 = 先补读（等他发 FedBN / BackdoorIndicator / FLIP / MASA 等 PDF）；Q3 = 先重写 2.1–2.3**。
- **2.1–2.3 的 tex 已按卡 F2 重写**（`7b99fca`）：θ、节首路线图、式后逐个交代变量、术语一个从句、客户端漂移例子。⚠ 三处没对原文核：SCAFFOLD 控制变量、FedNova 归一化、pFedMe 的 Moreau 包络。
- **已发两页，等作者读**：2.1–2.3 落实稿 `s2123f3`（https://claude.ai/artifact/JSoDkvYzsGSU8e3MGc2RHa）；2.4 分层联邦学习审读稿 `s24a3`（https://claude.ai/artifact/1ZvwP79v7tvddXSGEe3UEx，含 3 个问题）。读回方法与要点见 `reviews/ch2-progress.md` 末节。
- **（深夜更新）** `s2123f3` 全 ✔（2.1–2.3 定稿）；`s24a3` 读回并已改 2.4 的 tex；2.4 落实稿 `s24f3`（https://claude.ai/artifact/CmzpwGUFp8tewh6QssjTEz）等作者点 ✔。细节见 `reviews/ch2-progress.md` 末节。
- **（最新 12-04 深夜，四）** `s26f2` 读回：F1 批注要求把「federation」换词（无出处）→ 已换，第 2 章不再有该词；落实稿 `s26f3`（https://claude.ai/artifact/D5oLzcVcHQmjGnJSu3hUYm）等作者点 ✔。细节见 `reviews/ch2-progress.md` 末节。
- （上一条） `s26f1` 读回：除 2.6.3（F2，批注质疑「in some federations」无出处）外全 ✔；2.6.3 末段已改，落实稿 `s26f2`（https://claude.ai/artifact/374EVBuU4uXzuh59NWQxpd）等作者点 ✔。细节见 `reviews/ch2-progress.md` 末节。
- （上一条） `s25f1` 全 ✔（**2.5 定稿**）；`s26a1` 读回（P3 被质疑 proxy 用法，查出确有错并改写）；**2.6.1–2.6.5 已写进 tex**，旧第 3 章「The Defence Landscape」已删；落实稿 `s26f1`（https://claude.ai/artifact/7VhZkYGi7W7hTq2RZqHvc8，块号 `s26f1`）等作者点 ✔，重点 F2。细节见 `reviews/ch2-progress.md` 末节。
- （上一条） 2.6.1–2.6.5 防御审读稿 `s26a1` 已发（https://claude.ai/artifact/WCJfUpsVGSVKaP8Fhx7sJi，块号 `s26a1`），tex 未改；等作者点 `s26a1` 与 `s25f1`（F1）。细节见 `reviews/ch2-progress.md` 末节。
- （上一条）`s24f3` 全 ✔（**2.4 定稿**）；`s25a1` 读回（P1 无状态；Q1 α = 混合比例、Q2 换「改动什么」、Q3 加学习型触发器）；**2.5 已写进 tex**，旧第 3 章 3.1 / 3.4 已删；落实稿 `s25f1`（https://claude.ai/artifact/HxE19Fa5GPYxEU2k8XvCc2）等作者点 ✔，其中 **F1 = 未点的 P1**。细节见 `reviews/ch2-progress.md` 末节。
- 下一步：2.6 防御审读稿（材料 `drafts/ch3-part-a-draft.md` 3.5 / 3.6）；2.6.6 / 2.6.7 要先补读文献（等 PDF）；符号明细等作者。

## 〇·零·零　2026-12-04 晚交接（**新会话从这里接；它取代下面所有关于「2.4 批归一化与对抗样本」与「2.1–2.3 已定稿」的说法**）

### 一、这一天发生了什么（按时间）
1. 2.1、2.2、2.3 逐节审读、改了 tex（`02_preliminaries_and_rw.tex`）。2.1、2.2 落实稿作者已点 ✔；2.3 审读页 8 张卡全部 ✔，落实稿 `s23f2` 作者还没点。
2. 作者指出：**审读页的「中文」栏必须是英文栏的逐句全译，不是概括**（此前一直写成概括）。已给 `reviews/tools/build_review_page.py` 加硬检查（中文栏长度 ≥ 0.28 倍、句数 ≥ 0.7 倍，否则拒绝生成）；写入下面「审读界面与流程」第 7 条。
3. 作者对 2.4（批归一化与对抗样本）不满意：两者不相干、太简略、放这里不合适 → **撤掉独立 2.4**，改为防御一节里两个完整小节（2.6.6 BN、2.6.7 对抗样本）：背景 → 联邦学习与后门攻防领域里针对它的工作 → 本文用它做什么。Bad-PFL 的对抗扰动在攻击一节里两三句先交代并指向 2.6.7。
4. 作者提出：**第 2 章底线 = 任意工程学学位读者读完就能读懂后文**，随后**明确更正：目标不是更高的门槛，而是对齐课题组往届论文的写作风格和习惯**。作者上传了 Hexu、LLM、Hugo 三篇的第二章（只在当时会话的 `/root/.claude/uploads/` 里，**不入库**）；我读了 Hexu 全章、LLM 全章、Hugo 前 15 页，归纳进 `STYLE.md` 9.7。
5. 作者在对话里已选定：**参数符号全书用 θ**；**撤掉 2.4、放进防御一节**；**不单独补「机器学习基础」一节**。
6. 我做了：`STYLE.md` 第九节（写作底线 + 更正 + 9.7）、`NOTATION.md`（全书符号表，10 处冲突，**待作者确认**）、`outlines/ch2-ch3-reorg.md` 〇·二、提纲审读页 `o2c1`、`reviews/tools/page_helpers.py`（写页面数据的小工具）。

### 二、**第一件事：读回 `o2c1`**（作者可能已审完）
- 页面：https://claude.ai/artifact/TJSFpjQxifrbrPJztDm6H2（slug `d4fcd044-9706-4250-aabf-e93b59ecc695`）。7 张卡：A 总览、B 新节号结构、C 2.6.6 BN 提纲、D 2.6.7 对抗样本提纲、E Bad-PFL 在攻击一节的交代、**F2**（按往届论文写法对 2.1–2.3 的审计，替代已撤回的 F；旧卡 F 的状态忽略）、G 符号冲突清单；3 个问题：Q1 符号冲突是否按建议处理（尤其 α 的去向：权衡系数 λ、投毒率 ρ、PGD 步长 α）；Q2 文献梳理怎么推进（我倾向先补读，标出只读摘要的）；Q3 先重写 2.1–2.3 还是先往后写（我倾向先重写）。
- 读回方法：`db_query`，`collection = "review"`，`where: [{field: "block", op: "==", value: "o2c1"}]`；文档 id 形如 `o2c1-A`、`o2c1-Q1`；`status = ok` 才算通过，问题的答案在 `choice`；**每张卡都要有状态，没点的不算通过**。

### 三、读回之后的顺序
1. 按作者答复更新 `outlines/ch2-ch3-reorg.md`（节号前移一位：2.4 HFL、2.5 后门攻击、2.6 防御〔2.6.6 BN、2.6.7 对抗样本新〕、2.7 个性化隐式防御、2.8 分层与个性化设定下的防御、2.9 研究空白与两个假设）；定稿 `NOTATION.md`，把符号填进模板的 `\nomenclature`（`\makenomenclature` / `\printnomenclature` 已接好，目前一条都没有）。
2. **重做 2.1–2.3**（按卡 F2，改动小）：w → θ（第三类的共享 / 私有写 θ^s、θ^p_i，与 3.2 的 θ^p_i 同一个符号）；2.1 式 (2.3) 的上下标含义、式 (2.2) 的期望符号；2.2 表 2.1 前一句交代 P_i(x)、P_i(y|x)；2.3 第一、二类关键词各一个从句、第三类分类头 / 表示 / 决策边界各一个从句、式 (2.7) 的 h_i ∘ φ 与嵌套 min 一句话讲清、FedBN 句里 BN 加指针；每节开头加一两句路线图；概念按「前一种做法的局限 → 新机制 → 公式 → 逐个交代变量 → 引出下一步」排。顺手修：`\gls{FedProx}` 等已改成普通方法名（Related Work 里的也改了）。一节一页：落实稿 + 下一节审读稿同一轮发出（作者要求加速）。
3. 之后写 2.4 HFL（原 2.5：HierFAVG 记号 κ₁/κ₂、η_k、ℓ vs l、「k | κ₁ ≠ 0」；2.5.2 改写成「可检验的前提」= H1）→ 2.5 后门攻击 → 2.6 防御（先补读文献再写 2.6.6、2.6.7；每个小节配一张总结表：做在哪一方、需要什么数据、对什么触发器有效、是否分层）→ 2.7 → 2.8 → 2.9（假设只 H1、H2）→ 章导读最后写 → 第 3 章 3.1（改 E / B / S / ỹ / α / τ / N_i / w(θ)，见 `NOTATION.md`）→ 第 1 章（`outlines/ch1-introduction.md`）。
4. 文献：写 2.6.6 / 2.6.7 前逐篇补读；**别人论文的描述只写读过原文的；只见摘要的明说**。候选与状态见 `o2c1` 的卡 C、D 与 `experiments/defense/edge-native/LITERATURE.md`。已读全文：SAU、AdvPurge、CCS、Bad-PFL；只读了代码：BNGuard；只见检索摘要：FedBN、BackdoorIndicator、混合 BN（arXiv:1906.03787）、Benz 等（ICCV 2021）、Dual BN 反驳（arXiv:2403.19150）、FLIP（arXiv:2210.12873）、MASA（arXiv:2411.01040）、Get Rid Of Your Trail（arXiv:2304.10638）、BadFU（arXiv:2508.15541）；凭记忆未核对：I-BAU、ANP、NAD、A3FL。`main.bib` 要补：Ioffe & Szegedy 2015（ICML，PMLR 37:448–456，页码未核）、Szegedy 等 2014、Goodfellow 等 2015，以及 SHIELD、RoHFL、DARCS、Al-Maslamani、Alqattan 2024 / 2025（He 2026 已删）。

### 四、页面与文件清单（谁还在用、谁作废）
| 东西 | 状态 |
|---|---|
| `o2c1`（提纲，3 轮）https://claude.ai/artifact/TJSFpjQxifrbrPJztDm6H2 | **待读回** |
| `s23f2`（2.3 落实稿，中文栏已全译）https://claude.ai/artifact/FEzzYguNKkVTD7sbKMPZtQ | 作者未点；2.3 要按 F2 再改，**会被取代** |
| `s2122c`（2.1–2.2 中文全译补全）https://claude.ai/artifact/AQMV7NLt76tuizvJxefkWX | 作者未点；2.1–2.2 因 F2 要小改，**会被取代**，但译文可复用 |
| `s24a2`（旧 2.4 第 2 版）slug `de94dd31-b8cc-4f40-9331-56edae0a0d34` | **作废**（2.4 已撤掉） |
| `s21f1`、`s22f1`、`s23a1` | 已通过；注意其中中文栏是旧的概括，英文栏与 tex 是对的 |
| `reviews/ch2-progress.md` | 每页记录与 12-04 两次更正 |
| `reviews/tools/page_helpers.py`、`build_review_page.py` | 写页面数据 / 生成页面（后者带全译检查） |
| `NOTATION.md`、`STYLE.md` 第九节与 9.7 | 符号表（待确认）与写作规范 |
| scratchpad 里的 gen.py | **不在仓库，会丢**；用 `page_helpers.py` 重写即可 |

### 五、最近的提交
`d5132e5`（分支 `claude/gallant-feynman-tu090c`，已推送）。编译基线：0 个错误、4 个未定义引用（`app:inconclusive`、`app:retraining`、`sec:adaptive`、`sec:ethics`）；`/opt/venv311/bin/python -m pytest tests/test_thesis*.py` → 46 passed / 1 skipped。

### 六、本会话的教训（别重犯）
1. **中文栏 = 英文栏的逐句全译**，不许概括（硬检查已加；从 2.1 起就写错了，被作者发现）。
2. **目标是对齐课题组往届论文的写法，不是更高的门槛**：术语一个从句就地解释；公式后「Here, … is …」逐个交代变量；通用机器学习词汇不解释；节首路线图；例子；总结表；相关工作每篇两三句加关键数字。我曾自作主张写成「要比它们解释得更多」，被纠正。
3. **没读过的论文不要替它们写结论**；页面里逐篇标「已读全文 / 只见摘要 / 凭记忆未核对」。
4. 新页面发布后一定 `declare_capabilities {"db": {}}`；同 slug 覆盖发布会保留声明。
5. 作者要的是**快**：每轮同时出「上一节落实稿 + 下一节审读稿」，卡片少、问题少（每页 ≤ 3 个，附白话背景与我的倾向）。
6. 上下文：作者想要 1M，会话内改不了；新会话在应用里选 1M 上下文的模型选项更稳。

### 七、仍欠作者的（沿用）
`s38f1` 的 S0 状态；`s39f1` 的 T4 与问题 1 冲突（决定 `sec:adaptive`）；GDPR、CCPA 两条 bib 的文号 / 卷号对照官方文本；之后第 6 章「Hypothesis 3」那一句、4.3.2 的 `sec:rw` → 2.8、图 4.1 的「Answers RQ」、`sec: NONIIDBAck` 改名、缩写表（`MTA` 删）。

---

> **2026-12-03 更新（本节取代下面所有「下一步 = 第 3 章 3.8 / 3.9 审读」的说法）。** 下面的 2026-12-02 内容保留作历史与细节，**以本节为准**。

## 〇·零·新　第 1、2、3 章重组（2026-12-03，提纲阶段，**tex 一字未改**）

### 作者已确认的四个决定
1. **文献全部进第 2 章**；第 3 章只留「对抗与系统模型」。
2. 后门的**形式化与指标的一般定义留在第 3 章开头一节**（3.1）；第 4 章 4.7 只讲「在哪个模型、哪份数据上怎么测」。
3. **假设放第 2 章末尾**（2.10，研究空白之后，一张表；12-03 改：只提 H1、H2，不列 H3、无结果列）；第 1 章只写研究问题。
4. **先出段落级提纲，作者审过才写正文**，之后一节一页审读页。

### 新结构（**12-03 版；其中 2.4 已被 12-04 撤掉，见上面「〇·零·零」**）
- 第 1 章（最后写）：1.1 背景 / 1.2 问题陈述 / 1.3 目的与目标 / 1.4 研究问题 / 1.5 研究方法 / 1.6 贡献 / 1.7 范围与局限 / 1.8 伦理与可持续性 / 1.9 生成式 AI（作者写）/ 1.10 论文结构。
- 第 2 章（22–25 页）：2.1 联邦学习 / 2.2 异质性 / 2.3 个性化 / **2.4 批归一化与对抗样本（新）** / 2.5 分层联邦学习（2.5.2 改写成「可检验的前提」）/ 2.6 后门攻击 / 2.7 防御（五类 + 两类新增 + 异质性与分层）/ 2.8 个性化作为隐式防御 / 2.9 分层与个性化设定下的防御 / 2.10 研究空白与假设。
- 第 3 章（约 8–9 页）：3.1 形式化与指标 / 3.2 系统模型（**已审定稿，只改号**）/ 3.3 威胁模型（**已审定稿，只改号**）。

### 文件
- `outlines/ch2-ch3-reorg.md`：搬迁对照表、会断的引用、第 2 章与 3.1 的段落级提纲、文献清单（哪些在 `main.bib`、哪些缺）、**需作者拍板的 5 个问题**。
- `outlines/ch1-introduction.md`：第 1 章 10 节提纲、**必须作者写的 5 项**、数字出处。
- 英文底稿仍是 `drafts/ch3-part-a-draft.md`，诊断表仍是 `outlines/ch3-adversarial-system-model.md`；两份开头已加「结构被取代、作底稿」的说明。

### 下一步
1. 作者审两份提纲（每段标 ✔ / ✘ / ✎；回答那 5 个问题）。
2. 然后按顺序：**第 2 章 2.1 → 2.10**（一节一页审读页，块号 `s2<节号><a|f><轮次>`，新建 `reviews/ch2-progress.md`）→ **第 3 章 3.1**（并回补 3.2 / 3.3 的节号与 `sec:adaptive`）→ **第 1 章**。
3. 写正文前先补文献：`main.bib` 缺 Ioffe & Szegedy（BatchNorm）、SHIELD、RoHFL、DARCS、Al-Maslamani、Alqattan 2024 / 2025、He 2026（**出处不明，先问作者**）；凡别人论文的描述必须对着原文核（`LITERATURE.md` 里 SHIELD / FoggyTrust / SURA / AdvPurge / Alqattan 已读全文，RoHFL / DARCS 等只有摘要）。
4. 要连带改的引用（见提纲第二节 2.3 表）：`04` 4.3.2 的 `sec:rw`、4.1 与图 4.1 的「Answers RQ」、`02` L8 / L283、`sec:ethics`（第 1 章 1.8 写完才消失）、`sec:adaptive`（视 T4 决定）。

### 仍欠作者的两个确认（沿用）
- `s38f1`（3.8 落实稿）的 S0 没有状态；`s39f1`（3.9 落实稿）的 T4 与问题 1 冲突、`sec:adaptive` 仍未定义。

### 本会话的教训
- **动手前先 `git fetch` 并合并**：本会话第一版提纲写在过期的本地副本上，缺第 3 章已审定稿与修订草稿，系统模型与威胁模型的描述有四处错（BN 运行统计量其实被边缘与云平均；训练时 ξ 在每个恶意客户端自己的模型上算；边缘内参与是随机抽；有效轮从 1 起）。已作废，提纲改成「照定稿，只改号」。
- 上下文上限（作者要求 1M）在会话内改不了；`get_session` 显示 `max_tokens = 400000`、自动压缩窗口 980000，实际哪个生效我不确定。写正文与逐节审读时建议新会话在应用里选 1M 上下文的模型选项（具体入口我不确定）。

---


> **新会话先读本文件**，再按需读：写作规范 `STYLE.md`、第 4 章提纲 `outlines/ch4-methodology.md`、5.1 提纲 `outlines/ch5-backdoor-dynamics.md`（文件名里写的是旧节号 5.2）、
> 事实核对表 `FACTCHECK.md`。旧的总纲 `OUTLINE.md`（8 章版）与图表方案 `FIGURES.md` / `FIGURE-NOTES.md` 仍有效，但**章节结构以本文件为准**（7 章）。
> 阶段三（实验）的交接在 `experiments/defense/edge-native/current-focus.md`，与本文件分开。
> **4 篇参考论文不入库**（作者 2026-12-01 决定，不再讨论）：原文只在当时会话的沙箱里；统计数字与范例句已在 `STYLE.md` 第八节，够用。要复量时请作者再传一次；`tests/test_thesis_style_profile.py` 的原文检查在缺原文时跳过。
> 写作风格的量化标尺在 `STYLE.md` 第八节（`harness/thesis_style_profile.py` 量出来的），审稿用 `REVIEW-CHECKLIST.md`。
> ⚠️ 用户要求：文档和回复里不用不加解释的缩写、编号、专有名词；用户偏好把前因后果讲清楚。
> ⚠️ 用户对上一轮「直接生成成段正文」的结果很不满意（叙述方式、段落组织都差）→ **一律先出段落级提纲，作者审过才写正文**（第一节）。

---

> **2026-12-02 深夜的更新：本节（「〇·新」）取代下面所有「下一步 = 第 5 章」的说法。** 下面「〇·零」以后的内容是 12-02 夜之前的状态，其中关于第 4 章 / 第 5 章的待办大多已完成，**以本节与 `reviews/ch5-progress.md`（逐节的作者意见与落实，最完整）为准**。

## 〇·新　检查点（2026-12-02 深夜；**新会话从这里接**）

### 一句话

第 5 章（导读、5.1–5.5）已逐节审读、改进 tex、做完落实稿；**除最后一页（5.4 / 5.5 落实稿，13 张卡）作者还没点 ✔ 外，全部 ✔**。tex 已全部写入、提交并推送到 `claude/gallant-feynman-tu090c`（未合 main）。
编译基线：`python3 harness/thesis_pdf.py build --out scratch/thesis.pdf` → **0 个错误、4 个未定义引用**（`app:inconclusive`、`app:retraining`、`sec:adaptive`、`sec:ethics`）；`/opt/venv311/bin/python -m pytest` 对 `tests/test_thesis*.py`、`test_defense_balance.py`、`test_supp_verdict.py` → 111 passed / 1 skipped。
**当前进度（2026-12-02 夜）：第 3 章 3.8 / 3.9 审读通过、tex 已改；落实稿等作者点 ✔**（3.8 = `s38f1`，`https://claude.ai/artifact/GteCEwq3NzCVikagjXo7rv`，S0 没有状态；3.9 = `s39f1`，`https://claude.ai/artifact/3G6qNnfYX67odGfrXmDwRU`，含 T4 与问题 1 冲突的再确认）。细节、第 4 章连带改动与待办见 `reviews/ch3-progress.md`。下面一行是原计划。

**下一个会话的任务：第 3 章「模型设定」部分的审读**（范围见下面「下一个会话：第 3 章审读计划」一节；开场先和作者确认范围含不含 3.9 威胁模型）。

### 第 3 章前半部分的修订草稿（2026-12-02 深夜，作者要求「先出草稿」；**已写，tex 没动，作者未审**）

作者开场说：先修订第 3 章（我出草稿），再接着修订后面的系统模型与威胁模型两节。草稿写在本交接的「下一个会话」计划之前，**范围是 3.1–3.7 加新增的综述一节与研究空白**：
- 诊断 + 新结构 + 三个待拍板的问题：`outlines/ch3-adversarial-system-model.md`（问题表 A1–A10 / B1–B8；第四节已预告系统 / 威胁模型的问题）。
- 英文修订草稿：`drafts/ch3-part-a-draft.md`（开头有中文对照表；文中 `[Check: …]` 是我没有证据的地方；`TODO-` 文献键不在 `main.bib`）。
- **节号会变**：草稿的新结构是 3.1 攻击面 / 3.2 形式化（现 3.2 + 3.3 合并）/ 3.3 评价指标（现 3.3.1 升为一节）/ 3.4 代表性攻击 / 3.5 防御版图 / 3.6 异质性与分层 / 3.7 隐式防御 / **3.8 分层与个性化设定下的防御（新）** / 3.9 系统模型 / 3.10 威胁模型 / 3.11 研究空白。
  下面「审读计划」里的 3.8 / 3.9 是**现行**节号；草稿被采纳后它们变成 3.9 / 3.10。第 4、5 章里 `\cref` 到持久性定义（现 3.3.1）与式 3.9 的地方会自动改号，但**文字里写死的节号要核**（我的草稿里引用的 4.6、4.7、5.2、5.3.3 取自当前 PDF 结构）。
- 要作者先答的三件事：章标题与综述放哪（保留一章、改名）、3.6 新增的两段「分层」、目标函数里 α → 投毒率。
- 连带：第 2 章 `\cref{chapter:adversary}` 指向「实证度量」（L283）要改成 4.6 / 5.2；`00_acronyms.tex` 删 MTA；FACTCHECK 补 Bad-PFL 原文的几个数。

### 开场步骤（照做）

1. 读本节、`STYLE.md`（**尤其 5.x「句式黑名单」**）、`reviews/ch5-progress.md` 末尾几节（工作流与教训）。
2. 查环境：`which xelatex latexdiff biber`、`/opt/venv311/bin/python -c 'import tensorflow, matplotlib'`；编译一次，核对「0 个错误 / 4 个未定义引用」。
3. 分支用 `claude/gallant-feynman-tu090c`（**不要从 main 分**，main 没有论文工作）；作者没要求合并。
4. 开始第 3 章前，**用 `ArtifactData` 读一下 5.4 / 5.5 落实稿页面（`s545f1`）有没有作者新留的意见**（页面链接在下表）。

### 第 5 章已完成的工作 → 页面（作者的意见与我的落实都存在页面的存储里，读回方法见下面「工作流与本轮的教训」）

| 内容 | 审读页（块号） | 落实稿页（块号） |
|---|---|---|
| 导读 + 5.1 上（导读、底线、植入） | `https://claude.ai/artifact/Wxt8cb5yac92B4GciFys32`（`s51a1`） | `…/8YpWBHHVZyxi5H4EnM2bZd`（`s51f1`） |
| 5.1 下（扩散、衰减、结尾） | `…/7sSaAnqfgmEWVALGbxqrvu`（`s51b1`） | 同上 |
| 5.2 可观测性（含 4.7 加的标准化） | `…/4og4ei324NH1eyG7pdv8WT`（第 1 轮 `s52r1`、重写提纲 `s52r2`） | `…/VcuhFNojozcjtrrXYApVDw`（`s52f1`） |
| 5.3 开头 + 5.3.1 边缘级共享块 | `…/9UKvBDtjvq6i1uRHE8j1Yn`（`s531a1`） | `…/MgKqAj1pKJbXpkTGQYTfx5`（`s531f1`） |
| 5.3.2 上传前加固 | `…/DYGUXTehtezEHgXJrx1NCc`（`s532a1`） | `…/5f34osnuaU2nPdw9LoWkzj`（`s532f1`） |
| 5.3.3 检测式对照 + 5.3.4 对抗训练 | `…/DnL8UsB3K5cp4pJKxXRK4Q`（`s533a1`） | `…/RGtEhWpMdfQNwJ5C4H54yY`（`s533f1`） |
| 5.4 基线 + 5.5 综合比较 | `…/67jaaqFMxCe5UfcBXpf7wK`（`s545a1`） | `…/3knE9NpNSkDovgxq3Fidfr`（`s545f1`，**等作者点 ✔**） |

链接前缀都是 `https://claude.ai/artifact/`。块号规则：`s<节号><a 审读 | f 落实稿><轮次>`。

### 本轮在第 4 章 / 其他文件里做的改动（审第 3 章时要知道）

- **4.7 节「检测指标」段**：加了「分数如何对照比较池标准化（减中位数、除中位数绝对偏差）、窗口 20 个有效轮、每台边缘约 50 个上传、两个视角的池各是什么」（原来整本论文没写这一步，是作者读不懂 5.2 的原因）。
- **4.7 节末尾「Goal of the defenses」一句话**：一个防御应把攻击成功率至少降 0.5、同时让当前个性化模型精度至多降 0.02，都与同一种子不设防运行比较。**不是「运行前定的」**（过滤与共享块当时预先定的数不是 0.5，统一标准是论文读结果用的）；其余数字（AUROC 0.75、相关 0.5、过滤 0.15 等）只在对应实验报事实，图里点线保留、图注只写数值。5.1.1 的底线判据 0.3 也是运行前定的目标，没放进去。
- 全书 `\subsubsection` = 0（5.3.3 的两个小节标题改成段首粗体小标题）。
- `STYLE.md` 加了 5.x「句式黑名单」。`FACTCHECK.md` 只同步了 5.1 相关的行（5.2-05、5.2-19、5.2-24、5.2-25、5.1-b）；5.3 / 5.5 的行**还没按本轮改动同步**（目标统一、5.3.1 去掉的 0.02、表 5.4 删列等）。
- 审读页面模板 `reviews/tools/review-page-template.html` 加了「图表区」（数据里给某段加 `extra`，放一段 HTML：图用 `<img src="figures/<名>.png">`，表用 `<table>`；发布时用 `Artifact` 的 `files` 带上图文件）。**页面生成脚本（`gen*.py`）在会话临时目录，不入库**；要做新页面就照 `reviews/tools/build_review_page.py` 的文件头写数据（`var PARAS` / `var QS`），或让作者看 `ch5-progress.md` 里的描述重写。

### 作者定下的写作规则（本轮新增，全书适用；老规则仍在下面的第二节与 `STYLE.md`）

1. **句式黑名单**（`STYLE.md` 5.x）：不用「规则 / 判定 / 分析流程」做主语谈论分析本身（「The pre-registered rule …」「which the rule requires us to report but which does not enter its verdicts」「the comparison is void」「the rule leaves …」）；不写元话语（「this reading」「we wrote this restriction after we had seen the data」）；一句里不塞规则定义加例外。写完每一段问：这句是在讲实验发现，还是在讲我们怎么处理发现？后者删。**预注册只在第 4 章交代一次**，结果章平白叙述，规则的事实照写、种子数照写。
2. **不能出现 4 级标题**（作者原话「绝对不能」）：没有 `\subsubsection`，用段首粗体小标题。**第 6 章（`06_conclusion.tex`）有几处 `\paragraph{…}`（RQ1、RQ2、RQ3、内部效度等）是带粗体的段落小标题，作者还没说算不算 4 级标题，审到第 6 章时问。**
3. 不用「arm」（臂）：写 defense / run；「B = 1」不要单独突兀地写，写成「edge-shared blocks with B = 1」，之后只写 edge-shared blocks。第 4 章里还有两处「arm」（4.3.6 的「defense arm」、设置表里的「comparator arm」），没动，审第 4 章回头时一起处理。
4. 图注只写标题与面板说明，**含义进正文**；每张图在正文里要有读图句（各面板、点与条是什么、线是什么）。点 = 均值、条 = 三个种子的最小到最大是全书统一画法。
5. 数字约定：一个结论注明几个种子成立；终值 = 最后 10 个评估点的均值；「窗口均值」= 连续十个评估点取平均（作者曾不懂，要讲清）；用同口径的量比较（如保留比例：全部良性客户端合起来、不减底线）。
6. 论证性段落、解释句由作者定；**红框草稿惯例**：作者对前三个红框选了「按草稿写进去，我最后看」（5.1.3 解释段、5.1 结尾段、5.5 结尾段），同类的照此办理并在落实稿里标明。
7. 作者读不懂实验逻辑时（5.2 的参照池、5.3.1 的白盒检验、5.3.3 的反馈循环），**先出一张「白话讲解卡」**（不进论文），确认读通了再写英文。

### 工作流与本轮的教训（新会话必读）

- 每节两个页面：**审读页**（中文 | 英文 | 审稿意见 | 我建议的改写，图表放在引用它们的段落上方）→ 作者填 → 读回（`ArtifactData` 的 `query`，`where: [["block","==","<块号>"]]`；一定核对每张卡都有状态，没点不能当通过）→ **改 tex → 编译 → 落实稿页**（英文栏从 `pdftotext -layout` 取编译后的最终文字，标出与改写不同的地方）→ 作者再点 ✔。
- **页面不会自动更新**：改了 tex 必须同时用同一个文件路径重发页面（作者曾刷新看不到变化）。
- **只做作者明确要求的改动**：批注里夹着建议、但那张卡已 ✔ 时，先问，不要自作主张（我曾缩短过一段、删过表的一列，被作者指出后已撤回）。
- **删段落前先备份，结束标记要选对**，改完用「未定义引用数（应为 4）与小节标题数」核对（我曾把删除范围选到了下一小节，一次删掉 5.3.3 / 5.3.4，靠未定义引用数 6 才发现并恢复）。
- **数字一律从判定文件重算**（`experiments/attack/hfl-mechanism/analysis/*.json`、`experiments/defense/edge-native/analysis/*.json`、`experiments/thesis/analysis/defense_balance.json`），**节号与图表号取自编译后的 PDF**（正文用 `\cref`），不要凭记忆（我曾错写基线是 4.3.5，实际 4.3.6）。
- 作者「头晕」时：告诉他剩余工作量（页数、卡片数）和哪些可以先点；把最短的先给他。作者回复里「都按你的建议」有时与页面存下来的选项矛盾，按存下来的选项写并再问一次。
- 每次提交带署名行；文档类改动直接提交推送；`git status` 干净再结束。

### 全局待办（别丢）

- **作者要点 ✔**：`s545f1`（5.4 / 5.5 落实稿，13 张卡，含 4.7 一句话目标）。
- **红框（等导师 / 作者）**：4.3.1 的 D3 后（是否补自适应攻击者实验）、4.5 的阶段一复现（官方代码复现值）、**5.4 末尾（是否增加基线：参与率 0.2 的边缘层中位数、较弱攻击 BadNets / Blended / DBA，都没跑）**。
- **附录 A 还没写**（重训探针、阳性对照、判定标准定义、阈值数值）：正文 3 处指向它（`app:retraining`、`app:inconclusive`），PDF 里是「??」。另 `sec:adaptive`、`sec:ethics` 也未定义（对应没写的小节）。
- **图里的旧文字标签要重画**：图 5.10、5.11、5.12、5.14 的 PNG 里还写着「criterion 0.5」「accuracy threshold」「feasibility threshold」（要改 `harness/thesis_figures.py` 重画，同步 `FIGURE-NOTES.md` 与 `tests/test_thesis_figures.py`）；`FIGURE-NOTES.md` 的图号还是旧的 6.x。
- **第 6 章待办（从第 5 章审读里记下的）**：洗掉量里混着触发器自身的变化（单种子旁证 0.02 对 0.17）；饱和时改看触发器间隔的依据（周期里掉 1.7–2.5、聚合涨回 1.9–3.0；R = 5 后半程 0.003 对 0.135，描述性）；图 5.3(b, c) 各周期覆盖的训练阶段不同；周期 20 两个格子靠近自清洁阈值（平均 0.0069 / 0.0055，随机分配那格种子 44 为 0.0049）；是否点名假设 2（5.1.2 作者说审到第 6 章再考虑）；「只依赖看过数据之后才写下的读法」的披露现在只剩第 5 章导读那句通用话。
- **全书统一**：第 1 章与摘要最后写（研究问题存 `outlines/ch1-material.md`；假设 1–3 只在第 4–6 章出现，第 1 章要定义它们）；粗体小标题（审稿 S5）；浮动体位置；5.3 / 5.5 的 `FACTCHECK` 行同步；`OUTLINE.md`、`outlines/ch4-methodology.md`、`REVIEW-CHECKLIST.md` 里的强 / 中 / 弱旧说法。

### 下一个会话：第 3 章审读计划（「模型设定」部分）

**范围（先向作者确认）**：`latex/Sections/03_adversary.tex`（全章 503 行，编译后第 3 章）里的
- **3.8 System Model（第 199–399 行，`sec:system-model`）**：Topology and Schedule（有效轮式 `eq:effective-round`）、Model and Parameter Partition（式 `eq:partition`、表 `tab:param-partition`）、Local Update（`sec:sys-local`、式 `eq:lr`）、Aggregation（边缘 / 云聚合式 `eq:edge-agg`、`eq:cloud-agg`）、Evaluated Model、图 `fig:system-model`；
- **（很可能也含）3.9 Threat Model（第 400–500 行，`sec:threat-model`）**：Goal、Capability（式 `eq:trigger`，第 5 章引用为「式 3.9」）、Knowledge、Placement、Defender、Out of scope、表 `tab:threat-model`；**两处 TODO**：第 435 行（ξ 用固定攻击者的 *current* 个性化模型 —— `experiments/attack/hfl-mechanism/REPORT.md` §3.6 已证实是 current 模型，可经作者同意后删 TODO）、第 469 行（「cloud follows the protocol」是不是有意的假设）。
- 章里其余节（3.1–3.7、3.10）这一轮不审，除非作者要求。

**要核对的重点**：
1. **术语与第 4 / 5 章一致**：effective round、cloud cycle、current personalized model（不是 evaluation personalized model）、attacker edge / victim edges、concentrated / dispersed placement、body（不是 backbone）、edge-shared blocks；第 5 章 / 4.7 引用的 3.3.1（持久性定义）与式 3.9（触发器）要对得上。
2. **事实对着实现和报告核**（不要替作者编理由）：拓扑（4 个边缘 × 25 个客户端、R = 5）、参数划分（body / head / BN 统计量私有）、局部更新与学习率日程（按有效轮衰减，A08）、聚合（样本加权、云层对边缘段的处理 S8）、评估模型（fresh personalized model）。依据：`CLAUDE.md` 的相应条、`experiments/attack/hfl-mechanism/AUDIT.md`、`REPORT.md`、`FACTCHECK.md` 的第 3 章相关行（若没有，补）。
3. **文字问题（早先记下的）**：「edge device」→「edge」；「this paper」→「this thesis」（第 3 章有 `this paper` 出现）；washing / washout 混用（统一 washing）；章题「Adversarial Model–Backdoor Attack in FL」与内容是否对得上（作者决定）。
4. 按 `STYLE.md` 的句式黑名单与「图注只写标题与面板、含义进正文」审；图 `fig:system-model`（TikZ 或 PDF，看一下源）要读图句。
5. 作者的读法：他读英文吃力、不记得实验细节；每张卡先给中文，数字带出处；逻辑绕的地方先出白话讲解卡。

**流程**：同第 5 章 —— 读 tex 与相关事实 → 出审读页（一节一页，图表同页）→ 作者填 → 改 tex → 落实稿 → 提交推送；每一轮更新 `reviews/ch3-progress.md`（新建，格式照 `reviews/ch5-progress.md`）与本文件。

---


## 〇·零　检查点（2026-12-02 夜；**新会话从这里接，本节取代下面「〇·一」里已过时的状态**）

### 一句话

第 4 章 11 块：**块 ①–⑥、⑧–⑪ 全部审完（F7 与 ⑪ 的 F1–F3 已于对话中批准）**；**块 ⑦（4.3.6 基线）作者决定先跳过**（与导师讨论后决定）。全书的图已统一风格并重画，**作者审阅了重画后的第三版，全部通过**（2026-12-02）。
下一步：**第 5 章逐节审读**（图与正文同页，见下「第 5 章接续」）。分支 `claude/gallant-feynman-tu090c`（未合 main，作者没要求合）。
编译基线：`python3 harness/thesis_pdf.py build --out scratch/thesis.pdf` → **0 个错误、4 个未定义引用**（`app:inconclusive`、`app:retraining`、`sec:adaptive`、`sec:ethics`，都指向还没写的内容）。PDF 里还有几个红色「需要作者输入」框（见下「待办」）。
绘图用 `/opt/venv311/bin/python`（系统 python 没有 matplotlib）；`python3 harness/thesis_figures.py` 重画全部 19 张图；`tests/test_thesis_figures.py` 29 项通过。

### 各块状态（详见 `reviews/ch4-progress.md`，每段意见与落实都在那里）

| 块 | 内容 | 状态 | 页面（`review` 集合，文档号 `b<块><轮>-<段>`） |
|---|---|---|---|
| ① | 章导读 + 4.1 研究方法 | ✔ | `https://claude.ai/artifact/BZ6bJjuNShB6XgVumg2xzH` |
| ② | 4.2 灌入—洗掉分解 | ✔ | `…/6447PaMeJqAWfm8dwqP9KJ` |
| ③ | 4.3 开头 + 4.3.1 设计要求 + 表 4.1 | ✔ | `…/UBpV5XFL1MQZ3Vz9hk7xMZ` |
| ④ | 4.3.2 边缘级共享块 | ✔ | `…/KC65FvksPt667TZZikwCTV` |
| ⑤ | 4.3.3 上传前加固 | ✔ | `…/YNDMyhcAwU7mBL5Sb6QHMh` |
| ⑥ | 4.3.4 检测式对照（含新 4.3.5 客户端对抗训练） | ✔ F1–F6 | 第 3 轮 `…/SWh6WyKHd5vYG9A7uUEEno`（`b6r3`） |
| ⑦ | 4.3.6 基线 | **跳过，等导师**；tex 不再动 | `…/5d9g531yZEvKgKAPwYw5oB`（`b7r1`，意见不用打） |
| ⑧ | 4.4 实验设置 + 独立的 4.5「与官方实现的对齐」 | F1–F5 ✔；F6 作者要求「单独写一节」→ 已恢复为 4.5 节，**F7 作者 2026-12-02 在对话里批准**（页面上没点，状态只记在文档里） | `…/KSEYipGzNPaBMAKe6dj2zf`（`b8r1`） |
| ⑨ | 4.6 数据划分 | ✔ F1–F4 | `…/8AjeU5gBMzSBcad4gZfFYS`（`b9r1`） |
| ⑩ | 4.7 评估口径与指标 | ✔ F1–F4 | `…/8TZL2NsokHXd3cvFKBmJd8`（`b10r1`） |
| ⑪ | 4.8 对模型快照的离线探针 | P1–P4、Q1–Q3 ✔；**F1–F3 作者 2026-12-02 在对话里批准**（页面上没点） | `https://claude.ai/artifact/6xddxdgZahFAtN4VowBw4c`（`b11r1`） |

全部页面的链接前缀是 `https://claude.ai/artifact/`。读回方法：`ArtifactData` 的 `query`，`where: [["block","==","b11r1"]]`；**一定核对每张卡都有状态**。
作者的回答里「没点」不等于通过；但 ⑧ 的 F7、⑪ 的 F1–F3 作者已在对话里明确批准，视为通过。

### 图（2026-12-02 全部重画并经作者确认）

- **风格**（作者在 `fig1-Q1…Q3` 选定）：风格 A（参照论文式：四边封闭框、浅灰网格、图例在框内带边框、衬线 Liberation Serif、MATLAB 色板）+ 多系列图的黑白保险（线型 / 标记形状不同）；「不设防」一律灰；**图注只写标题与面板说明，含义放正文**。
- **尺寸**：`TEXTWIDTH = 5.12 in`（模板 `\textwidth` 实测 369.886 pt），LaTeX 里一律 `width=\linewidth`，不再缩放（此前 5.9 in × 0.8，字号只有约 5.5 磅）。
- **代码**：`harness/thesis_style.py`（颜色、字号、面板字母；**画图代码不许直接写颜色值**）、`harness/thesis_figures.py`（19 张图，数据函数复用 `report_figures` / `defense_balance`）。产物 `experiments/thesis/figures/*.png|pdf`。
- **多种子的图统一画法**：圆点 = 均值，粗条 = 三个种子的最小到最大，隔行浅灰底（`_range_marker` / `_stripes` / `_pair_rows`）；图 6.9 总览是 2×3 网格；图 6.4(a) 放大并标出目标区域（「37 further points lie outside the axes」）；图 5.4 衰减只留两面板（b 为分层 vs 平面的攻击成功率，margin 不画，只在正文写数字）；图 5.1(b) 有逐档中位数折线 + 极差带；图 5.3 的周期一律写「effective rounds」。
- **作者批注（图册 `https://claude.ai/artifact/9NcDJxXR41Bpjiqscg8eed`，文档号 `fig2-<图名>`）**：重画前的批注已全部落实；作者审阅重画后的第三版，**全部通过**。图册是用 `scratchpad/gallery/build.py` 生成的（会话临时文件，不入库；要重做就照 `FIGURE-NOTES.md` 的逐图说明 + tex 图注重写）。
- **图注里已同步的**：5.1 / 5.3 / 5.4 / 6.1b / 6.3 / 6.4 / 6.9 的图注都写明「圆点 = 均值、条 = 最小到最大」；图 6.4 的图注定义了「注入削减」（reduction of the injection）= 加固去掉的、下一次注入受害 edge 的份额（在快照上量，云轮 6 与 15，**不是单个有效轮内部的统计**）。
- ⚠️ `FIGURE-NOTES.md` 的**图号是旧的**（6.x），图 4.3（划分柱状图）的说明也已过时：**以 tex 里的 `\label` 与图注为准**；改图时仍须同步该文件对应小节，否则 `test_every_figure_has_a_notes_section` 红。

### 第 5 章接续（**下一步**）

1. **审读顺序**：5.2 → 5.3.1 → 5.3.2 → 5.3.3 → 5.1 → 5.4/5.5（提纲 `outlines/ch5-evaluation.md` 第八节）。**一节一个页面**，卡片规则同第 4 章（三栏 + 「我建议的改写」+ 作者意见后落实稿 F 卡）；**图与正文同页**：每张图出现在引用它的那段旁边。
2. **「读图卡」（图表工作流第 3 步，还没做）**：每张图的「怎么读、关键结论」写进引用它的那段正文（图注不写含义）；`FIGURE-NOTES.md` 里每张图的「含义」「关键数字与出处」就是素材，`build.py` 当时也从那里取。每段落实时检查：正文里有没有说明图的各面板、圆点 / 条的含义、阈值线的意思。
3. **要在第 5 章落实的具体点**：
   - 5.4 的 margin 数字只在正文写（图 5.4 不画 margin 面板）；正文里「(b, c)」已改为「(b)」。
   - 5.3.2 正文要说明「注入削减」的算法与单位（图 6.4 作者曾问「是在单有效轮内部的统计吗」）。
   - 5.3.2 / 5.3 全节：离线筛选的 36 个候选**只来自种子 42（单种子）**，要写明；每个结论注明「几个种子符合规则」，不用强 / 中 / 弱。
   - 5.1.4 持久性指标 `harness/durability.py`；5.3.3.1 里「对抗训练作为消融」的取舍按第 ⑥ 块定稿核对（4.3.5 已单列）。
   - 三个红色 `\needsinput` 框（5.1.3 解释段、5.1 结尾段、5.5 结尾段）是**论证性段落，留给作者写**，框里有建议要点；描述性段落由我写。
   - 5.3.3.2 的「过滤 + 共享块」= 登记表里的 ERF 组（B = 1 的 t1 格），数：受害 0.184、攻击者边缘 0.800、分散 0.622；**同质划分下是冷启动死锁，不能当过滤本身的证据**；加固 + 共享块的组合**没做**，不要写。
   - 第 5 章里写「Section / Figure」号一律用 `\cref`；PDF 里的节号与起草时不同，落实稿要取自编译后的 PDF（`pdftotext -layout`）。
4. 第 5 章第一稿的详细状态在下面的「〇·二」；它写于 12-01 夜，其中「b6r2 的 Q1 作者尚未答」已过时（块 ⑥ 已审完，以进度表为准）。

### 待办（别丢）

- ~~块 ⑧ F7、块 ⑪ F1–F3~~：作者已在对话里批准（2026-12-02）；页面上的卡没点，不要再催。
- **4.5 的红框「阶段一复现」**：官方代码复现值、哪两个没复现、确认论文值 80.29% / 97.95% 是 CIFAR-10（我只写了论文值）。
- **导师**：块 ⑦（基线）怎么写；是否补一个自适应攻击者实验（4.3.1 的 D3 后有红框）。
- **附录 A 还没写**（也没有附录文件，要改 `main.tex`）：重训探针（`app:retraining`）+ 阳性对照结论 + 判定规则的定义与清单（规则确数逐条数，`FACTCHECK` 的「约 15」只是估计）+ 阈值数值（主划分 0.119039、隔离一块 0.120629、更同质变体 0.004079 / 0.003728）；`app:inconclusive` 也指向这里。
- `sec:adaptive`、`sec:ethics` 未定义（对应还没写的小节）。
- **第 2 章**：FLVaccin 与 FeatShield 没写；作者决定写不写。
- **图 4.1 与第 1 章**：图里写着 Answers RQ1/2/3，第 1 章定稿后改成指向第 1 章节号；研究问题存 `outlines/ch1-material.md`。
- **全书统一看一遍**：粗体小标题（审稿 S5，作者先保留）、浮动体位置（全书文字审完后调版面）、`FACTCHECK` 与 `FIGURE-NOTES` 里写「表 4.x」「图 6.x」的地方。
- **去掉强 / 中 / 弱后要同步的文档**：`OUTLINE.md`（第 135 行与「强度」列）、`outlines/ch4-methodology.md` ¶3、`FACTCHECK.md` 4-M2/M3/M4、`REVIEW-CHECKLIST.md` 2.3。
- **符号**：已改 ε→ε_SAU、p→u、β₁β₂→ω₁ω₂、λ→λ_cl λ_sh、f_ref→f_pre、R1–R3→D1–D3、α→α_D（4.6 节）、λ→μ（4.6 节）；Blended 的 α、BatchNorm 的 ε 保持。

### 审读界面与流程（2026-12-01 与作者定；**全部沿用**）

**为什么**：作者几十页读不下来、不记得全部实验细节、英文不是强项；一次只审一块，每块**中文、英文、审稿意见同屏**，用页面逐段打状态、写意见。作者只判断三件事：**中文意思对不对 / 这是不是他愿意在答辩时辩护的说法 / 读起来像不像他**；事实核对与英文由 Claude 负责。

**一块的流程**：
1. **读一块的 tex（只读那几十行）+ `reviews/ch4-review-1.md` 里相关的审稿意见**，对着 `FACTCHECK.md`、仓库代码与报告**逐句核对事实**。核不了的明说，不替作者编理由；**凡别人论文的描述、实验结论，必须对着原文或仓库核**（本会话曾凭网络搜索摘要错判了 FLVaccin，后来对着作者发来的 PDF 才更正）。网络取页被拦（`doi.org`、`www.preprints.org` 解析不了）；作者可发 PDF，用 `pdftotext` 转文字再检索。
2. **生成页面**：写本块数据（`var PARAS` + `var QS`，格式见 `reviews/tools/example-data-b6r2.js`）→ `python3 reviews/tools/build_review_page.py …`（参数见脚本文件头）→ 用 `node` 查脚本语法 → `Artifact` 发布（`capabilities: {"db": {}}`、`icon: "review"`；新块新页面，同一块的后续轮次用同一 `file_path` 更新）→ `Artifact` 的 `open` 给作者看。每段一张卡：**中文原文 | 英文原文 | 审稿意见与我的处理**，下面一栏是**「我建议的改写」（英文与中文并排）**——作者一次看到改前、改后、理由；每段 ✔ 通过 / ✎ 要改 / ✘ 删掉 + 中文意见框；页面底部**最多 3 个问题**（单选 + 补充框），每个附白话背景、我的倾向、出处。**大改（作者说要重组）先出段落级提纲，审过才写正文**（本会话块 ⑥ 的教训）。
3. **读回**：`ArtifactData` 的 `query`，`where: [["block","==","<文档号前缀>"]]`（`list` 不支持 `where`；文档号 = `b<块号>r<轮次>-<段号>`，如 `b7r1-P3`，问题是 `-Q1`，落实稿是 `-F1`）。一定**核对每一张卡都有状态**（曾漏过落实稿 F1，作者没点；没点就不能当它通过）。
4. **改 tex → 编译 → 落实稿**：作者打 ✔ 之后改 `04_methodology.tex`（先备份到临时目录），`python3 harness/thesis_pdf.py build --out scratch/thesis.pdf`，**用 `pdftotext -layout` 从编译出的 PDF 取最终文字**（节号、图表号、公式号是自动生成的，会和起草时写的不同——曾发现 4.1 里的「Sections 5.2, 5.3」实际是 5.1、5.2、5.3）。**⚠️ 作者明确要求：即使他选「通过」，也必须把写进论文的最终文字再给他看一遍**，且**不能用「……逐字相同」省略**——给完整文字，并标出与他审过的稿不同的地方和 Claude 自己新加的任何一句话。把它做成同一页面下方的「落实稿」F 卡，作者再逐张点 ✔ 才算审完。
5. **审完一块**：更新 `reviews/ch4-progress.md`（每段一行：作者意见 → 落实；连带待办），提交并推送（Stop 钩子会要求提交未提交的文件，文档类改动直接提交推送；提交信息末尾带本会话的署名行）。
6. **页面里的写法约定**：中文；**不用不加解释的缩写、编号、专有名词**（审稿编号 M / S / C 在页面「怎么用」里解释过）；讲清前因后果；数字要带出处；改写里不用 every / so that / that is / 分号（见 `STYLE.md` 第八节）；作者保留了「段首粗体小标题」格式（审稿 S5 先不动，全章审完再统一看一遍）。
7. **中文栏 = 英文栏的逐句全译（硬规则，2026-12-04 作者指出）**：审读页的「中文」栏（`zh`，改写的 `rw_zh` 同理）必须是对应英文栏的**逐句全译**，不许写成概括或要点。起因：2.1–2.3 的页面里这一栏被越写越短（字数只有英文的 0.03–0.3 倍，真译文约 0.3–0.5 倍），作者无法据此核对。`build_review_page.py` 现在有硬检查：英文栏 ≥ 150 字符时，中文栏长度须 ≥ 0.28 倍、句数须 ≥ 0.7 倍，否则拒绝生成。概括性的说明卡（英文栏为空或很短）不受影响；确有例外在卡里写 `"nolint": true` 并向作者说明。别绕过它。

**技术坑**：① 数据 `.js` 里的字符串换行必须写 `\n`（反斜杠 n），写成真实换行会让整页脚本报错、页面空白；② 浮动体（表、算法）位置会漂，全书文字审完后统一调版面；③ 同一页面里作者的状态存在 `ArtifactData` 里，重新发布页面不会清掉；换轮次就换文档号前缀（`b6r2`）以免旧状态混进来；④ `build_review_page.py` 只拼模板与数据，不查事实。

### 已审完各块的页面（**旧表，只有 ①–⑥；新表见上面「各块状态」**）

| 块 | 内容 | 页面 |
|---|---|---|
| ① | 章导读 + 4.1 研究方法 | `https://claude.ai/artifact/BZ6bJjuNShB6XgVumg2xzH`（`b1r2-…`；第 1 轮 `b1-…`） |
| ② | 4.2 灌入—洗掉分解 | `https://claude.ai/artifact/6447PaMeJqAWfm8dwqP9KJ`（`b2r1-…`） |
| ③ | 4.3 开头 + 4.3.1 设计要求 + 表 4.1 | `https://claude.ai/artifact/UBpV5XFL1MQZ3Vz9hk7xMZ`（`b3r1-…`） |
| ④ | 4.3.2 边缘共享块 | `https://claude.ai/artifact/KC65FvksPt667TZZikwCTV`（`b4r1-…`） |
| ⑤ | 4.3.3 上传前加固 | `https://claude.ai/artifact/YNDMyhcAwU7mBL5Sb6QHMh`（`b5r1-…`） |
| ⑥ | 4.3.4 检测式对照 | 第 1 轮 `https://claude.ai/artifact/FPJ19uFV4Bhox1ajCPj2x9`（`b6r1-…`）；**第 2 轮提纲** `https://claude.ai/artifact/THjhfmZm9C61y3Uwutzzp5`（`b6r2-…`，作者未答） |

### 全部连带待办（**2026-12-01 版，已部分过时；以上面「待办」为准，这里只作补充查阅**）

1. **附录 A（还没写，也没有附录文件）**：判定规则的定义 + 全部规则清单（规则的确数写附录时逐条数，`FACTCHECK` 的「约 15」只是估计）+ 阈值数值（主划分 0.119039、隔离一块 0.120629、更同质变体 0.004079 / 0.003728）。要改 `main.tex`。`app:inconclusive` 那个未定义引用也指向附录。
2. **向导师申请**：是否补一个自适应攻击者实验（检验能否零成本伪造上传的 BN 统计量范数）。论文 4.3.1 的 D3 后有红色「需要作者输入」框，处理完要删，并视结果改 D3 最后两句。
3. **第 2 章**：FLVaccin（分层个性化联邦学习的投毒防御，基于 FedPer，100 客户端、25 聚合节点）与 FeatShield 都没在第 2 章里；4.3.2 压短后把详细描述放第 2 章（作者同意），由作者决定写不写。
4. **去掉「强 / 中 / 弱」后要同步的文档**：`OUTLINE.md`（第 135 行与「论点—证据对照表」的「强度」列）、`outlines/ch4-methodology.md` ¶3、`FACTCHECK.md` 4-M2/M3/M4、`REVIEW-CHECKLIST.md` 2.3。
5. **图 4.1 与第 1 章**：图里写着 Answers RQ1 / RQ2 / RQ3；研究问题已存 `outlines/ch1-material.md`，第 1 章定稿后改成指向第 1 章的节号。4.1 里指向第 5 章的节号（5.1、5.2、5.3）是自动生成的，第 5 章重写后核对「哪一节回答什么」。
6. **第 5 章写作时**：离线筛选的 36 个候选**只来自种子 42（单种子）**，要写明；CCS 各变体种子数不同；按作者的措辞，每个结论注明「几个种子符合规则」，不再用强弱分级。
7. **符号**：不做全书符号表，就地定义；已改：ε→ε_SAU、p→u、β₁β₂→ω₁ω₂、λ→λ_cl λ_sh、f_ref→f_pre、R1–R3→D1–D3、CCS 的 β γ→κ（块 ⑥ 提纲里 CCS 客户端那一半不写，则不需要）；**还没改**：α（Blended 的混合比例 vs Dirichlet 参数）、λ（更同质划分变体的 0.4，建议改 μ）、p（翻转概率 / 边缘类分布）、ε（BatchNorm 的 epsilon，写成文字）——到 ⑧ ⑨ 块遇到时落实。
8. **表号与版面**：新加表 4.2、4.3、4.4（若 CCS 做表则 +1），后面的表号都变了；`FACTCHECK` 与 `FIGURE-NOTES` 里写「表 4.x」的地方最后统一核对。表 4.1、算法 1、表 4.4 等浮动体位置偏后，全书文字审完后统一调版面。
9. **作者说的「写进交接文档」之外的小事**：4.3.4 开头原有的「阶段 2 没用过 BN 统计量」矛盾，块 ⑥ 重组时一并消除（新提纲已不含）。
10. **粗体小标题（审稿 S5）**：作者先保留，块 ⑪ 之后全章统一看一遍再请他定。

### 作者的偏好与习惯（合并）

用中文交流；英文由 Claude 负责、作者不改英文；不加解释的缩写、编号、专有名词不要；喜欢把前因后果讲清楚；每块最多 3 个问题，要附白话解释和出处，不要让他回忆实验细节；**不要替他编理由**；他很在意文字是不是「像他」「读得懂」，对「读起来像技术报告 / 看不懂指代」很敏感，说「完全读不懂」时多半是缺铺垫而不是缺细节；他会主动提出让 Claude 对照参考论文（原文在 `/root/.claude/uploads/<会话 id>/`，不入库；前 4 篇参考论文的检索结果在 `reviews/ch4-progress.md` 末尾）。

## 〇·二　第 5 章第一稿（2026-12-01 夜；**新增，接在「〇·一」之后**）

**状态**：作者要求「先把第五章也写出来」→ 先出全章段落级提纲（`outlines/ch5-evaluation.md`，提交 `944149a`）→ 作者回复「都按你的建议」，并确认 **MEDF（公平的边缘内中位数）与较弱攻击（BadNets / Blended / DBA）都没跑，5.4 只写已有的** →
**英文正文第一稿已写进 `latex/Sections/05_evaluation.tex`**（整章重写；原稿备份不入库）。编译：**0 个错误、4 个未定义引用**（原 3 个 + `app:retraining`，指向还没写的附录 A）；第 5 章约 22 页（PDF 第 54 页起）。
**结构**：5.1 Backdoor Dynamics（底线 / 植入 / 扩散 / 衰减，表 5.1–5.2）· 5.2 Observability（表 5.3）· 5.3 Edge-Side Defenses（共享块 / 上传前加固 / 检测式对照两个小节）· 5.4 Baselines（只有已有的逐坐标中位数）· **5.5 Comparison（新增；表 5.5 + 图 6.9 / 6.10）**。

**作者还没看**：整章正文。按约定描述性段落由我写，**论证性段落留给作者：文中有三个红色「需要作者输入」框**（5.1.3 解释段、5.1 结尾段、5.5 结尾段，框里写了建议要点）。审读方式沿用第 4 章：一节一个页面（中文 / 英文 / 意见并排）；**建议顺序 5.2 → 5.3.1 → 5.3.2 → 5.3.3 → 5.1 → 5.4/5.5**（提纲第八节）。
**核对**：每个新数字在 `FACTCHECK.md` 末尾「第 5 章正文」一节有出处；5.1 的数沿用 5.2-xx 行。**已核实**：现稿原有的「0.331 / 0.197 / 0.315」= 主划分共享块逐种子值（`defense_balance.json`）；旧划分表的降幅与代价由表内数相减一致，但**没对着旧划分的判定文件复核**。
**本会话顺带做的**：`harness/durability.py` + `tests/test_durability.py`（持久性指标，5.1.4 用；6 个数与 FACTCHECK 5.2-25 一致）；第 4 章 4.3.5 的「公平中位数」「较弱攻击」两段改 / 删（记在 `reviews/ch4-progress.md` 的块 ⑦ 预先改动）。
**依赖作者答复的**：5.3.3.1 里「对抗训练作为消融在第 5 章报告」按我的推荐（`b6r2` 的 Q1 (a)）写了，**作者尚未答该问题**；若选 (b) 不报告，删 5.3.3.1 的「只开对抗训练 / 两个都开」那一段；5.3.3 的小节标题与第 4 章 4.3.4 是否拆成「统计量聚类 / 参照过滤」两节要一起定。
**还没做**：附录 A（含 `app:retraining` 的重训探针与判定规则清单）；图 5.x 的编号随结构变了，逐图说明 `FIGURE-NOTES.md` 仍用旧编号 6.x（里面写着对应关系，最后统一核对）；第 4 章 4.1 里「第 5.1、5.2、5.3 节回答什么」已与新结构一致（5.1 动态、5.2 可观测性、5.3 防御）。
**修订对照 PDF**：本章整章重写，没有做对照；全文与第 5 章单独 PDF 在 `scratch/`（不入库）。

## 〇、新会话开场

1. **分支**：本线的全部工作在 `claude/eloquent-faraday-b9kmop`（到本交接提交为止）。`origin/main` 现在是 `e2dfe16`（作者合并了 PR #10，只到本分支的 `9c4ec06`），**不含**论文导入（`6a9291b`）之后的任何东西。
   新会话被分配了别的分支名时，先从 `origin/claude/eloquent-faraday-b9kmop` 拉，**不要从 main 分**（否则丢掉本线的工作）；
   `CLAUDE.md` 要求「叠在别的分支上」须用户明确同意 —— 开场先问用户一句。是否把这条分支合进 main 由用户定（`CLAUDE.md` 有「阶段三做完前不合并」的旧规则，但 main 之前已被快进过一次）。
2. **环境**：2026-11-30 已存为用户的个人云环境 **`tf-dpfl`**（安装脚本自动装 XeLaTeX / biber / latexdiff / 字体，并在 `/opt/venv311` 建带 TensorFlow 的测试 venv）。
   **2026-11-30 第二个会话在全新容器上验证过：脚本生效**（xelatex / latexdiff / biber / STIX 字体 / `/opt/venv311` 的 TensorFlow 2.15.1 都在）。以后新会话仍建议开场先查 `which xelatex latexdiff` 与 `/opt/venv311/bin/python -c 'import tensorflow'`，
   缺什么就按第六节手动装，并告诉用户脚本哪一步没生效。会话没跑在 `tf-dpfl` 环境上时，同样按第六节手搭（约 15 分钟）。
3. **测试基线**（Python 3.11 venv + tensorflow-cpu 2.15.1 + wandb，`TFDPFL_PY=/opt/venv311/bin/python bash run_l1.sh`）：
   **2752 passed / 2 failed / 31 skipped / 3 xfailed**（2026-11-30 交接提交前实测；2 条 = 陷阱 #4 `test_neurotoxin_mask`，一直存在；含 `test_thesis_pdf.py` 里一次真编译的冒烟测试）。
   不装 TF 时是 2411 passed / 63 skipped / 3 xfailed（不含 `test_thesis_pdf.py`、`test_supp_verdict.py` 新加的 3 条）。
4. **LaTeX 编译**：`python3 harness/thesis_pdf.py build --out scratch/thesis.pdf` → 111 页、0 个错误、0 个未定义文献、3 个未定义交叉引用（第五节第 1 条；2026-11-30 第二个会话后实测，原 88 页 / 6 个）。

## 一、定下来的工作流程

### 1.1 每一节的改写流程（作者 2026-11-30 同意）

1. **段落级提纲**（中文，放 `outlines/<章>-<节>.md`）：每段一个论点 + 数字（带 `FACTCHECK.md` 编号）+ 图表 + 文献 + 篇幅 + 必须写出的限定条件；
   末尾列「需要作者提供的材料」「需要作者拍板的问题」。作者逐段标 ✔ 保留 / ✘ 删掉 / ✎ 改。
   **`drafts/` 只放英文正文草稿**：分隔线 `---` 以下不许有中文与内部名词（`tests/test_thesis_figures.py::test_drafts_have_no_internal_names_below_the_separator`）。提纲放进 drafts 会让这条测试红。
2. **正文**：论证性的部分（第 1 章、4.1 研究方法、4.3.1 设计要求、Discussion、结论、贡献陈述）**作者写、我审**；
   描述性的部分（实验设置、数据划分、评估口径、结果描述）**可以由我按提纲起草、作者改写**。具体到每一节，按提纲末尾作者的选择。
   我审稿时只做：事实核对、逻辑断点、术语一致、语法错误；不改作者的行文，每处修改附理由。
3. **检查**：XeLaTeX 编译无错误；正文每个数字在 `FACTCHECK.md` 里有出处（找不到就不写）；术语与 `STYLE.md` 术语表一致；没有内部名词（组名、F- / D- / N- 编号、配置键）。
4. 按 `CLAUDE.md`：作者说「开始改」之前只出方案；不跑测试不提交。

### 1.2 和作者的交互（作者的 Overleaf **没有** GitHub / Git 同步，2026-11-30 确认）

- **作者看稿**：每改完一轮，发两份 PDF（`SendUserFile`，`display: render`）：
  - 全文：`python3 harness/thesis_pdf.py build --out scratch/thesis.pdf`；
  - 修订对照：`python3 harness/thesis_pdf.py diff --since <作者手上的版本> --out scratch/thesis-diff.pdf`（删掉的红色删除线、新加的蓝色波浪线；只对 `Sections/01–06` 做对照）。
- **Overleaf 只用一个项目**：作者已用最新 zip 新建项目。之后每一轮**告诉作者这次改了哪几个文件、把这些文件发过去**，作者在 Overleaf 文件栏「Upload」覆盖同名文件；不要每次发整包让他新建项目。
  图改了就发 `figures/<名>.pdf`（Overleaf 项目里图在 `figures/`，见 1.4）。
- **作者在 Overleaf 里写的东西**：作者告诉我改了哪些文件并发过来（单个文件或 Menu → Download → Source 的整包）。我以「作者手上的版本」为基准做三方合并、核对数字，再发回两份 PDF。
- **同一章不两边同时改**：作者要在 Overleaf 里写哪一章会先说，那段时间我不碰那一章。
- **作者的反馈方式**：直接打字（用 PDF 页码或节号定位），或在 PDF 上加批注后发回（`pypdf` 读批注文字与页码 —— **还没拿作者的 PDF 实测过**，第一次用时确认）。
- 作者发来的附件在 `/root/.claude/uploads/<会话 id>/`（新会话的路径会不同，看附件提示）；附件不进 git。

### 1.3 作者手上的版本（每发一轮就在这里加一行）

| 日期 | 作者手上的版本 | 内容 |
|---|---|---|
| 2026-11-30 | `6a9291b` | 作者最初上传的 Overleaf 源码（原样导入） |
| 2026-11-30 | `00a1431` | 阶段 A 机械修复 + 上云比例修正后的整包（作者已用它新建 Overleaf 项目） |
| 2026-12-01 | `ba6e44a` | 第 4 章第一稿：发了全文与对照 PDF；让作者覆盖上传 `Sections/04_methodology.tex`、`05_evaluation.tex`、`00_preamble.tex`、`00_acronyms.tex`、`main.bib`，并在 Overleaf 删掉 `Tab 1 widget.png` —— **下一次修订对照用 `--since ba6e44a`**（作者确认上传后） |

### 1.4 两个工具（都只在临时目录编译，不碰仓库源码）

- `harness/thesis_export.py --out <zip>`：打 Overleaf 可直接导入的 zip（只带正文引用到的图，放在 zip 里的 `figures/`）。守卫 `tests/test_thesis_export.py`。
- `harness/thesis_pdf.py build|diff`：见 1.2。本机没有 Arial（封面字体）时只在临时副本里换成 Liberation Sans。守卫 `tests/test_thesis_pdf.py`。
- 仓库里图只有一份：`experiments/thesis/figures/`（`harness/thesis_figures.py` 生成）；LaTeX 用 `\graphicspath{{figures/}{../figures/}{Figures/}}`，`\includegraphics` 不带扩展名 → 用 PDF 矢量版。

## 二、写作规范（详见 `STYLE.md`；来源 = 作者给的 4 篇往届论文，同一课题组，考官都是 Panos Papadimitratos）

- **已定**：编译器 XeLaTeX；**7 章** = 6 章骨架（课题组惯例）+ Discussion：
  1 Introduction · 2 Preliminaries and Related Work · 3 Adversarial and System Model（现稿名待定）· 4 Methodology · 5 Performance Evaluation · 6 Discussion · 7 Conclusions and Future Work。
- **已定（作者确认）自称**：做了什么用 "we / our"；论文本身叫 "this thesis"；"I / my" 只在致谢；不用 "this paper"（现稿 11 处），"this work / study" 也统一成 "this thesis"。
- 第 1 章小节（4 篇的交集）：Background and Motivation → Problem Statement → Purpose / Objectives → Research Questions → Research Methodology → Scope and Delimitations
  → **Ethics and Sustainability（4 篇都放第 1 章）** → Use of Generative AI → Thesis Outline。**第 1 章与摘要最后写**。
- 结果段落骨架：先指向图表（"Figure 5.3 shows …"）→ 观察 + 数字 → 对比（"In contrast, …"）→ 一句解释（"This indicates …"）；一段一个观察；每张图表正文先引用、至少一段讨论。
- 图注短：标题 + 各面板是什么；逐种子数字、阈值、「预注册」都放正文。表注在表上方。交叉引用一律 `\cref`（已设 `capitalise,noabbrev`）。
- 数字：攻击成功率 / 精度一般 2 位小数；范围用 en dash；多种子写「均值（范围）」。
- 术语表（`STYLE.md` 第六节）按**第 3 章已有用语**锁定：attacker edge（不是 compromised edge —— 第 3 章那个词指边缘服务器作恶）、victim edges、concentrated / dispersed placement、
  effective round、cloud cycle、trigger floor、trigger margin、injection / washing（不用 washout）、evaluation personalized model、institution-style partition 等。

## 三、提纲与状态

| 文件 | 状态 | 等作者的 |
|---|---|---|
| `outlines/ch4-methodology.md`（33 段，7 节） | 作者已回复（提纲开头记了回答）→ **正文第一稿已写进 `latex/Sections/04_methodology.tex`** | 作者改写 / 反馈；三项材料（正文里三个红色占位框） |
| `REVIEW-CHECKLIST.md` + `reviews/ch4-review-1.md`（2026-12-01） | 以 4 篇参考论文为标尺的审稿检查表；第 4 章第 1 轮审稿意见（必改 5 / 应改 10 / 可改 6；正文没改） | 作者看意见，决定改哪些；**必改 M1**（上传前加固在灌入—洗掉框架里的位置与定义、代码、数据都不符）要作者拍板怎么重组 4.2 末段 |
| `outlines/ch5-backdoor-dynamics.md`（5.2 节试点，12 段） | 已发给作者，暂停（先做第 4 章） | ① 持久性指标报不报（新算的数在 `FACTCHECK.md` 5.2-25）② margin 的定义放哪（第 4 章提纲建议放 4.6，这一问基本被它取代）③ 分不分小节 ⑤ 正文写法 |

**第 4 章第一稿（2026-11-30 第二个会话）**：约 5 700 词、PDF 第 33–53 页（21 页，比提纲目标 14–18 页长；可删的候选：4.3.4 的 CCS 实现细节、4.7、偏离表的理由列）。
结构 = 提纲第一节 + 三处增补：4.3.1 末尾的防御一览表；4.4.1 与官方实现的对齐（`sec:alignment`）+ 10 项有意偏离表；4.5 的「划分 → 用在哪」表（`tab:split-map`）。新画竖排研究流程图（TikZ，图 4.1）；删掉截图 `Tab 1 widget.png`；第 5 章的空节 Evaluation Protocol 挪成 4.6。
用语按第 3 章锁定：**current personalized model**（不是 evaluation personalized model，`STYLE.md` 已改）、body（不是 backbone）。
**等作者的**：① 4.1 与 4.3.1 是论证性的段落（按作者要求也由我起草了），请重点改写；② 三个占位框：阶段一复现的数字与没复现的两处（4.4.1）、静态三种攻击是否已跑（4.3.5）、公平的边缘内中位数是否已跑（4.3.5）。

**第 4 章作者回复前的问题（已全部回复，留档）**（提纲第五、六节）：
- 材料：① 阶段一（官方代码、不分层）复现的数字或图（仓库里只记着「复现了，两处没复现」）；② 攻击基线（BadNets / Blended / DBA）在集群上跑了没有；③ 公平的边缘内中位数（参与率 0.2 的两跑包）跑了没有。
- 拍板：① 评估口径从第 5 章挪到 4.6（建议挪）② 节的顺序保留「先设计、后设置」（建议保留）③ 要不要新画研究流程图 ④ 「协议重建的教训」放第 6 章有效性威胁 + 附录（建议）
  ⑤ 4.3.2 的截图 `Tab 1 widget.png` 换成正式示意图还是删 ⑥ 正文写法（建议 4.4–4.7 我起草、4.1 和 4.3.1 作者写）。
  上一轮最后告诉作者：前 5 个都同意就回「都按你的建议」，第 6 个说选哪种。

## 四、本会话做过的事（2026-11-30）

| 提交 | 内容 |
|---|---|
| `9c4ec06` | 合并 `dazzling-fermi`（阶段三报告 11-24 更新 + 项目知识库）与 `exciting-lovelace`（MEDF 登记）进本分支 |
| `6a9291b` | 原样导入作者的 Overleaf 源码 → `experiments/thesis/latex/`（34 个文件；删掉了模板的 `README_notes/` 和实验图）；`.gitignore` 放行 `experiments/thesis/latex/lib/` |
| `1f9de5a` | 阶段 A 机械修复：补 7 条缺失文献（在线核过）+ 5 个别名键 + 重复条目；交叉引用（重复标签、断引用、光秃 `\ref` → `\cref`）；未定义宏、`\boldsymbol` / unicode-math、TikZ 箭头；`\graphicspath`；`thesis_export.py` |
| `1f8ef5d` `fa36690` | `STYLE.md`、`FACTCHECK.md`（5.2 部分）、5.2 提纲；自称定为写法一 |
| `cba2cb9` | 第 4 章提纲 + `FACTCHECK.md` 第 4 章 58 条 |
| `00a1431` | **上云比例更正**（`E/FINDINGS.md` F-140）：25.1% / 6.4% / 0.14% → 25.0% / 6.3% / 0.04%（旧算法把私有分类头算成上云）；`harness/supp_verdict.py`、判定输出（标签不变）、图 6.2、报告、逐图说明、第 3 / 4 章正文 |
| `142ca39` | `harness/thesis_pdf.py`（全文 / 修订对照 PDF） |
| `ba6e44a` | **第 4 章正文第一稿**：`04_methodology.tex` 整章重写；第 5 章删空节 Evaluation Protocol；前言加 `\needsinput` 占位宏；8 条文献；6 个缩写；删截图；`FACTCHECK.md` 第 4 章新增 14 行；`STYLE.md` 术语表；提纲记作者回答 |

## 五、已知问题与待办（没有做的）

1. **未定义交叉引用 3 个**（2026-11-30 第二个会话后；原 6 个）：`app:inconclusive`、`sec:adaptive`、`sec:ethics` 指向还没写的内容。
   `sec:alignment`、`tab:split-map` 已由第 4 章提供；第 4 章开头空的 `\ref{}` 已改成指向 4.3.5 Baselines。
2. **文献**：RaSA 的作者顺序与页码查不到（现写「Wang et al.」，DOI 10.1109/TIFS.2025.3559411，请作者在 IEEE Xplore 核对）；
   `main.bib` 里还有模板的示例条目（einstein2016、heisenberg2015 等）与 32 条从没被引用的条目；
   第 4 章的 8 条已补（2026-11-30，在线核过）：SAU、Madry、TRADES、HDBSCAN、CCS、BNGuard、BackdoorBench、PFLlib。**两处没核实**：CCS 作者的名（只有姓 Cui / Wang / Chen / Wang / Fu，题目、页码 1061–1065 与 DOI 已核）；
   BNGuard 的 MobiHoc 2025 会议身份查不到 → 按 arXiv:2509.13219 引（题目 *On the Out-of-Distribution Backdoor Attack for Federated Learning*）。请作者在 IEEE Xplore / ACM DL 核对。写攻击基线再补 CerP、IBA。
3. **现稿内容层面**：第 3 章第 435 行的 TODO（ξ 用固定攻击者的 *current* 个性化模型）—— `E/REPORT.md` §3.6 证实是 current（新鲜）模型，可以删掉那条 TODO（第 3 章没动，等作者）；第 1 章空；题目 / 作者 / 导师 / 考官 / 学位 / 合作公司 / 致谢都是模板占位；前置部分还显示模板说明（`\engExpl` / `\sweExpl`）和 List of Listings；
   「this paper」11 处；washing / washout 混用；设置表里 "edge device"；第 4 章截图图。
4. **分支整理**（与论文无关，作者知道）：8 条已合并的旧分支要删，但本会话推送权限只限本分支、删不了 → 作者在 GitHub 网页上删（列表见本会话记录：
   federated-learning-experiment-review-pt5j1b、exp3-topology-configs-q4m8x2、bad-pfl-attack-continue-rescd5、bad-pfl-attack-roadmap-7dt5ng、attack-pfl-orthogonalization-e3c3dd、repo-hub-refactor、serene-babbage-elJtx、old-main）；
   `gallant-pascal-bybvaj`（6 项零 GPU 探索性检查）作者决定**先不合**（它的 F-087…F-092 与阶段三的编号撞车，要合须先改号）；`iba-attack-integration-vt3jjm` 与 `trojan` 留作档案；
   `dazzling-fermi` / `exciting-lovelace` 已并入本分支，也可删。
5. 阶段三交接里「IBA 分支与本分支没有共同历史」是浅克隆造成的误判（本提交已更正那一行）：实际共同祖先 `cf40b13`（2026-08-26），但落后约 225 个提交，结论「不合、照官方代码重写」不变。

## 六、环境（本会话的搭法；每步都实际跑过；云环境 `tf-dpfl` 的安装脚本就是这些命令）

```bash
apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends texlive-xetex texlive-luatex texlive-latex-extra texlive-bibtex-extra texlive-fonts-extra texlive-science texlive-lang-european texlive-plain-generic biber latexmk latexdiff fonts-noto-core fonts-noto-cjk fonts-stix fonts-liberation fonts-texgyre fonts-texgyre-math poppler-utils
```

- 字体：XeLaTeX 按字体名找字体，要让 fontconfig 看见 TeX 自带的 OpenType 字体（STIX Two Text 等）：写 `/etc/fonts/conf.d/09-texlive-local.conf`，
  内容 = `<dir>/usr/share/texlive/texmf-dist/fonts/opentype</dir>` + 一条 Arial → Liberation Sans 的 alias，然后 `fc-cache -f`。
  （fontspec 不认 alias，Arial 仍会报错 → 这就是 `thesis_pdf.py` 在临时副本里换字体的原因；Overleaf 上有 Arial，不用管。）
- `minted` 要 `-shell-escape`（脚本已带）。
- 测试用 venv：`python3.11 -m venv /opt/venv311` → `pip install pytest pyyaml numpy scipy scikit-learn matplotlib pandas pypdf "tensorflow-cpu==2.15.1" wandb`（本地 Python 3.12 / 3.13 会多出与代码无关的红，F-089）。
- 参考论文 PDF 的文字：用 venv 里的 `pypdf` 抽成文本再统计（`STYLE.md` 的数字就是这么来的）；看版式直接用 Read 工具读 PDF 页。
