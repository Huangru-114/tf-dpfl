# 交接 —— 论文写作（2026-12-01）：**下一步 = 第 4 章逐小节审读（见下面「〇·一」），第 ① 块已审完，从第 ② 块（4.2 灌入—洗掉分解）开始；进度在 `reviews/ch4-progress.md`**

> **新会话先读本文件**，再按需读：写作规范 `STYLE.md`、第 4 章提纲 `outlines/ch4-methodology.md`、5.2 提纲 `outlines/ch5-backdoor-dynamics.md`、
> 事实核对表 `FACTCHECK.md`。旧的总纲 `OUTLINE.md`（8 章版）与图表方案 `FIGURES.md` / `FIGURE-NOTES.md` 仍有效，但**章节结构以本文件为准**（7 章）。
> 阶段三（实验）的交接在 `experiments/defense/edge-native/current-focus.md`，与本文件分开。
> **4 篇参考论文不入库**（作者 2026-12-01 决定，不再讨论）：原文只在当时会话的沙箱里；统计数字与范例句已在 `STYLE.md` 第八节，够用。要复量时请作者再传一次；`tests/test_thesis_style_profile.py` 的原文检查在缺原文时跳过。
> 写作风格的量化标尺在 `STYLE.md` 第八节（`harness/thesis_style_profile.py` 量出来的），审稿用 `REVIEW-CHECKLIST.md`。
> ⚠️ 用户要求：文档和回复里不用不加解释的缩写、编号、专有名词；用户偏好把前因后果讲清楚。
> ⚠️ 用户对上一轮「直接生成成段正文」的结果很不满意（叙述方式、段落组织都差）→ **一律先出段落级提纲，作者审过才写正文**（第一节）。

---

## 〇·一　下一步：第 4 章逐小节审读（2026-12-01 与作者定）

**为什么这样做**：作者觉得几十页一次读不下来；也不记得全部实验细节，英文写作不是强项。所以一次只审一小块，每块先给中文。
作者只判断只有他能判断的事；事实核对与英文由 Claude 负责。

**顺序（11 块，按小节切）**：①章导读 + 4.1 研究方法 ②4.2 灌入—洗掉分解 ③4.3 开头 + 4.3.1 设计要求 + 表 4.1 ④4.3.2 边缘级共享块 ⑤4.3.3 上传前加固
⑥4.3.4 检测式对照 ⑦4.3.5 基线 ⑧4.4 实验设置（含三张表）⑨4.5 数据划分 ⑩4.6 评估口径 ⑪4.7 离线探针。

**审读界面（2026-12-01 改）**：不再发长消息，每块做成一个私有页面（Artifact，三栏并排：中文 / 英文 / 审稿意见与我的处理，每段可选 ✔ ✎ ✘ 并写意见，存在页面数据库里，用 ArtifactData 读回）。第 ① 块的页面是 `reviews/ch4-progress.md` 里的链接；后面的块继续往同一个页面加或新建页面都可以。
**每块内容**依次是：
1. 逐段中文译文（段号 P1、P2 …）；
2. 英文原文（同样的段号）；
3. 这一块对应的审稿意见（引 `reviews/ch4-review-1.md` 的编号，如 M1、S5），以及 Claude 建议怎么改；
4. 只有作者能答的问题，最多 3 个。事实类问题要附上白话解释和出处，作者不需要记得实验细节。

作者回复（中文即可）→ Claude 改这一块 → 给出改后的英文 + 中文对照 → 作者每段打 ✔ 才算审过。
**⚠️ 即使作者选「通过」，改完后也必须把写进论文的最终文字再给他看一遍（2026-12-01 作者明确）**：「通过」只表示内容与方向认可，不表示可以不看落实稿。落实稿的文字一律**从编译出的 PDF 里取**（节号、交叉引用是自动生成的，会和起草时写的不同），并逐处标出与他审过的稿不同的地方、以及 Claude 自己新加的任何一句话。作者对落实稿再确认之后，这一块才算审完。
进度记在 `reviews/ch4-progress.md`（每段一行：段号、状态、作者意见），每块审完提交一次。

**作者的角色**（每段只问三件事）：
- 中文意思对不对；
- 这是不是他愿意在答辩时辩护的说法；
- 读起来像不像他。

数字与出处已对 `FACTCHECK.md` 核过；只把「仓库里查不到的」和「有疑问的」拿出来问。英文由 Claude 按 `STYLE.md` 第八节的标尺改，作者不用改英文。
**要作者拍板的大事**：M1（上传前加固该归到灌入而不是洗掉）在第②、⑤块问；M2 符号表在第①块先给一张总表。

**省用量**：每块只读需要的那几十行 tex 与审稿意见，不重读整章；一块一条消息。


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
