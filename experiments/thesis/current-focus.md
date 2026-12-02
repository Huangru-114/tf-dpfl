# 交接 —— 论文写作（2026-12-01 夜）：**第 4 章逐块审读，块 ①–⑤ 已审完，块 ⑥（4.3.4）卡在作者答提纲问题；接续方法见下面「〇·一」**

> **新会话先读本文件**，再按需读：写作规范 `STYLE.md`、第 4 章提纲 `outlines/ch4-methodology.md`、5.2 提纲 `outlines/ch5-backdoor-dynamics.md`、
> 事实核对表 `FACTCHECK.md`。旧的总纲 `OUTLINE.md`（8 章版）与图表方案 `FIGURES.md` / `FIGURE-NOTES.md` 仍有效，但**章节结构以本文件为准**（7 章）。
> 阶段三（实验）的交接在 `experiments/defense/edge-native/current-focus.md`，与本文件分开。
> **4 篇参考论文不入库**（作者 2026-12-01 决定，不再讨论）：原文只在当时会话的沙箱里；统计数字与范例句已在 `STYLE.md` 第八节，够用。要复量时请作者再传一次；`tests/test_thesis_style_profile.py` 的原文检查在缺原文时跳过。
> 写作风格的量化标尺在 `STYLE.md` 第八节（`harness/thesis_style_profile.py` 量出来的），审稿用 `REVIEW-CHECKLIST.md`。
> ⚠️ 用户要求：文档和回复里不用不加解释的缩写、编号、专有名词；用户偏好把前因后果讲清楚。
> ⚠️ 用户对上一轮「直接生成成段正文」的结果很不满意（叙述方式、段落组织都差）→ **一律先出段落级提纲，作者审过才写正文**（第一节）。

---

## 〇·一　检查点（2026-12-01 夜，第 4 章逐块审读；**新会话从这里接**）

### 状态一句话

第 4 章共 11 块。**块 ①–⑥ 已审完**（2026-12-02 块 ⑥ 审完：4.3.4 重写、新增 4.3.5 客户端对抗训练、基线顺延为 4.3.6；详见 `reviews/ch4-progress.md`）。
**块 ⑦（4.3.6 基线）**：第 1 轮页面 `https://claude.ai/artifact/5d9g531yZEvKgKAPwYw5oB`（`b7r1-…`）已发，等作者打状态。块 ⑧–⑪ 没开始。
> ⚠️ 下面「开场第一步」「块 ⑥ 的提纲与三个待答问题」两小节是块 ⑥ 审完之前的写法，**已过时**，保留只为查来龙去脉；以 `reviews/ch4-progress.md` 为准。**页面规则再强调一遍**：每张卡三栏下面必须有「我建议的改写」栏（通过后会变成的文字）；作者给意见后改 tex、编译，把最终文字做成 F 卡放在同一页面最下面，并标出与审过稿的不同和我新加的句子；作者逐张点 ✔ 才算审完。
分支 `claude/gallant-feynman-tu090c`（未合 main，作者没要求合）。编译基线：`python3 harness/thesis_pdf.py build --out scratch/thesis.pdf` → **0 个错误、3 个未定义引用**（`app:inconclusive`、`sec:adaptive`、`sec:ethics`，指向还没写的内容）；PDF 里有几个红色「需要作者输入」框（4.3.1 的 D3 之后新加了一个，其余是第一稿的占位框）。本会话只跑过仓库卫生与 thesis 相关的几个测试，没跑全套 L1。

### 开场第一步（按顺序）

1. 读本节、`reviews/ch4-progress.md`（每块每段的作者意见与落实）。
2. 读块 ⑥ 第 2 轮页面的回答：`ArtifactData` 的 `query`，页面 `https://claude.ai/artifact/THjhfmZm9C61y3Uwutzzp5`，集合 `review`，条件 `where: [["block","==","b6r2"]]`（文档号 `b6r2-A` `-B` `-O1` `-S1`…；问题是 `b6r2-Q1`…）。第 1 轮的意见在 `https://claude.ai/artifact/FPJ19uFV4Bhox1ajCPj2x9`（`b6r1-…`），已摘要进进度表。
3. 作者答了 → 按答案写英文正文（先给作者看，规则见下）；没答 → 提醒作者去页面上答。**不要在作者没答 Q1–Q3 前写正文。**

### 块 ⑥ 的提纲与三个待答问题（作者还没答）

**作者第 1 轮的判断（原话要点）**：P1 读不懂（没说测了什么指标、「两个对照」被代词引用、「边缘视角没有检测优势」的依据没写、缺图表指向）；对抗训练和 BN 聚类是两回事，不该照 CCS 论文的结构写；官方代码跑不起来、MMD 没出处这类内容该不该放正文；小节题是「统计量聚类」就不该大讲 CCS 与对抗训练；参照过滤那几段「完全没写明白」，以「The second comparator」作主语没人看得懂；「对抗训练不在本章真正的框架里、实验结果也不理想，两个变体明显不该同节」。问题 3 选了「各变体种子数随结果放第 5 章」。

**新结构提纲（页面上有每段的中文提纲 + 英文主题句草稿）**：
- **4.3.4 开头**（共用铺垫，约 4 句）：检测式防御 = 在上传进入边缘模型之前剔除；阶段 2 测了三个信号——**更新的范数**（可训练权重部分 `norm_w`、BN 统计量部分 `norm_s`）、**余弦相似度**（对本边缘 / 全体其他更新）、**功能分数 c_k**（该更新训练出的特征提取器，在边缘干净图上做小扰动、定向攻击类 k 的失败比例，越小越容易被推向 k），用 AUROC 衡量；结果（第 5 章图 5.5）：余弦与 c_k 接近瞎猜（0.50–0.65），范数能分开（0.74–0.91）但主要来自 BN 统计量，边缘视角不比「全体边缘随机抽同样多个」好（AUROC 之差 ≤ 0.031）；所以两个对照问：用阶段 2 没用过的信息（BN 统计量整体、边缘干净集）能否做得更好；给它们命名「统计量聚类」「参照过滤」，之后只用名字。
- **统计量聚类**：想问什么 → 前人（BNGuard、CCS 在平面联邦学习里已做，不是本文贡献）→ 我们用的是 CCS 里服务器端聚类这一步（HDBSCAN、余弦距离、最小簇 ⌊n/2⌋+2、最小样本数 1、多数簇之外剔除、每轮 10 个上传最多剔 3 个、其余不加权平均）→ 设定（CCS 论文的平面设定，一台服务器 100 个客户端，BN 统计量共享）→ 变体（缓存上聚类：把每个其他客户端最近一次上传加进来，缓存不足 5 个不剔）→ 官方代码跑不起来只留一句。**客户端那一半（多边形补丁、对抗样本、KL / MMD 项、κ 系数）不写**，于是审稿 M2（β γ 撞车）与 M4（MMD 没出处）自动消失。
- **对抗训练**：方法章只留一句（CCS 还含对抗训练，当作单独组件做消融，见第 5 章），详细实现放附录或不写。
- **参照过滤**：先用大白话讲想法（上传的统计量是客户端在自己训练批上累积的，含被投毒的批；边缘可以把上传权重放到自己的 500 张干净图上跑一遍，得到「这套权重在干净数据上产生的统计量」= **参照**）→ 怎么算参照（草稿模型、500 张一整批、训练模式、每个 BN 层输入的逐样本逐通道一二阶矩）→ 两个分数（逐客户端参照散度；类混合残差），每个一句定义一句直觉 → 零分布（每个边缘轮 8 个模拟客户端，每个从干净集**有放回抽 375 张**，类比例遵循划分的客户端规则，用下发的模型打分）→ 阈值与丢弃规则（τ = 不投毒开发 run、种子 41 上分数的 90% 分位数、评估前定；严格大于 τ 才丢；全丢则边缘模型不变；数值放附录）→ 两个评估阶段（先只打分全接纳，由预注册规则选分数；再过滤）。
- **拆节建议**（不是问题，作者可改）：4.3.4 统计量聚类、4.3.5 参照过滤，原基线顺延 4.3.6。

**三个待答问题**：
1. **对抗训练怎么处理**：(a) 方法章留一句 + 第 5 章作消融（我倾向）；(b) 方法章不提、第 5 章也不报告；(c) 方法章留一小段。
2. **为什么统计量聚类要用「BN 统计量共享」的设定**：项目记录（F-113）的原因针对带对抗训练的版本，只做聚类时是否仍需共享**我没有证据**；作者可 (a) 自己写原因，(b) 只写事实不写原因（我倾向），(c) 先标【待核】。
3. **三个信号的三句话说明放哪里**：(a) 4.3.4 开头（我倾向）；(b) 4.3.1 的 D3（作者已确认的段落，要改）；(c) 方法章只指向第 5 章。

**核对出的事实（写正文、答作者时用；出处 `E/FINDINGS.md` F-115、F-117–F-120）**：只开对抗训练——攻击成功率降到 0.09–0.13，但主任务精度崩到 0.42 / 0.62 / 0.84（种子 42 / 43 / 44，对照 0.89），训练不稳定随机崩溃，是「毁精度」不是「没效果」；完整 CCS 精度降 0.11 / 0.43 / 0.50；**只开聚类**——精度代价小而稳（降 0.011，范围 0.008–0.015），**防御效果随种子变**（5 个种子攻击成功率降幅 0.614 / 0.139 / 0.762 / 0.753 / 0.345，均值 0.523，种子 43、46 基本失守；规则判「单独就够」是刚过线）；缓存上聚类——修好这两个种子的防御，精度降 0.026 / 0.028（超 0.02，规则判 no_fix，作者看数据后接受）。登记表种子数：完整防御 3、只开对抗训练 3、只开聚类 5（42–46）、缓存上聚类 2（43、46）。作者说过「BN 聚类初步表现良好」，我已在页面里把更精确的说法告诉他（精度代价小而稳，防御不稳）。

### 审读界面与流程（2026-12-01 与作者定；**全部沿用**）

**为什么**：作者几十页读不下来、不记得全部实验细节、英文不是强项；一次只审一块，每块**中文、英文、审稿意见同屏**，用页面逐段打状态、写意见。作者只判断三件事：**中文意思对不对 / 这是不是他愿意在答辩时辩护的说法 / 读起来像不像他**；事实核对与英文由 Claude 负责。

**一块的流程**：
1. **读一块的 tex（只读那几十行）+ `reviews/ch4-review-1.md` 里相关的审稿意见**，对着 `FACTCHECK.md`、仓库代码与报告**逐句核对事实**。核不了的明说，不替作者编理由；**凡别人论文的描述、实验结论，必须对着原文或仓库核**（本会话曾凭网络搜索摘要错判了 FLVaccin，后来对着作者发来的 PDF 才更正）。网络取页被拦（`doi.org`、`www.preprints.org` 解析不了）；作者可发 PDF，用 `pdftotext` 转文字再检索。
2. **生成页面**：写本块数据（`var PARAS` + `var QS`，格式见 `reviews/tools/example-data-b6r2.js`）→ `python3 reviews/tools/build_review_page.py …`（参数见脚本文件头）→ 用 `node` 查脚本语法 → `Artifact` 发布（`capabilities: {"db": {}}`、`icon: "review"`；新块新页面，同一块的后续轮次用同一 `file_path` 更新）→ `Artifact` 的 `open` 给作者看。每段一张卡：**中文原文 | 英文原文 | 审稿意见与我的处理**，下面一栏是**「我建议的改写」（英文与中文并排）**——作者一次看到改前、改后、理由；每段 ✔ 通过 / ✎ 要改 / ✘ 删掉 + 中文意见框；页面底部**最多 3 个问题**（单选 + 补充框），每个附白话背景、我的倾向、出处。**大改（作者说要重组）先出段落级提纲，审过才写正文**（本会话块 ⑥ 的教训）。
3. **读回**：`ArtifactData` 的 `query`，`where: [["block","==","<文档号前缀>"]]`（`list` 不支持 `where`；文档号 = `b<块号>r<轮次>-<段号>`，如 `b7r1-P3`，问题是 `-Q1`，落实稿是 `-F1`）。一定**核对每一张卡都有状态**（曾漏过落实稿 F1，作者没点；没点就不能当它通过）。
4. **改 tex → 编译 → 落实稿**：作者打 ✔ 之后改 `04_methodology.tex`（先备份到临时目录），`python3 harness/thesis_pdf.py build --out scratch/thesis.pdf`，**用 `pdftotext -layout` 从编译出的 PDF 取最终文字**（节号、图表号、公式号是自动生成的，会和起草时写的不同——曾发现 4.1 里的「Sections 5.2, 5.3」实际是 5.1、5.2、5.3）。**⚠️ 作者明确要求：即使他选「通过」，也必须把写进论文的最终文字再给他看一遍**，且**不能用「……逐字相同」省略**——给完整文字，并标出与他审过的稿不同的地方和 Claude 自己新加的任何一句话。把它做成同一页面下方的「落实稿」F 卡，作者再逐张点 ✔ 才算审完。
5. **审完一块**：更新 `reviews/ch4-progress.md`（每段一行：作者意见 → 落实；连带待办），提交并推送（Stop 钩子会要求提交未提交的文件，文档类改动直接提交推送；提交信息末尾带本会话的署名行）。
6. **页面里的写法约定**：中文；**不用不加解释的缩写、编号、专有名词**（审稿编号 M / S / C 在页面「怎么用」里解释过）；讲清前因后果；数字要带出处；改写里不用 every / so that / that is / 分号（见 `STYLE.md` 第八节）；作者保留了「段首粗体小标题」格式（审稿 S5 先不动，全章审完再统一看一遍）。

**技术坑**：① 数据 `.js` 里的字符串换行必须写 `\n`（反斜杠 n），写成真实换行会让整页脚本报错、页面空白；② 浮动体（表、算法）位置会漂，全书文字审完后统一调版面；③ 同一页面里作者的状态存在 `ArtifactData` 里，重新发布页面不会清掉；换轮次就换文档号前缀（`b6r2`）以免旧状态混进来；④ `build_review_page.py` 只拼模板与数据，不查事实。

### 已审完各块的页面（文档号前缀；回答都在各页的 `review` 集合里，已摘要进进度表）

| 块 | 内容 | 页面 |
|---|---|---|
| ① | 章导读 + 4.1 研究方法 | `https://claude.ai/artifact/BZ6bJjuNShB6XgVumg2xzH`（`b1r2-…`；第 1 轮 `b1-…`） |
| ② | 4.2 灌入—洗掉分解 | `https://claude.ai/artifact/6447PaMeJqAWfm8dwqP9KJ`（`b2r1-…`） |
| ③ | 4.3 开头 + 4.3.1 设计要求 + 表 4.1 | `https://claude.ai/artifact/UBpV5XFL1MQZ3Vz9hk7xMZ`（`b3r1-…`） |
| ④ | 4.3.2 边缘共享块 | `https://claude.ai/artifact/KC65FvksPt667TZZikwCTV`（`b4r1-…`） |
| ⑤ | 4.3.3 上传前加固 | `https://claude.ai/artifact/YNDMyhcAwU7mBL5Sb6QHMh`（`b5r1-…`） |
| ⑥ | 4.3.4 检测式对照 | 第 1 轮 `https://claude.ai/artifact/FPJ19uFV4Bhox1ajCPj2x9`（`b6r1-…`）；**第 2 轮提纲** `https://claude.ai/artifact/THjhfmZm9C61y3Uwutzzp5`（`b6r2-…`，作者未答） |

### 还没审的块（按这个顺序）：⑦ 4.3.5 基线 ⑧ 4.4 实验设置（含三张表）⑨ 4.5 数据划分 ⑩ 4.6 评估口径 ⑪ 4.7 离线探针

各块要先对 `reviews/ch4-review-1.md` 的相应条目：⑦ 粗体定义列表按审稿 S5 保留；红色占位框「静态三种攻击是否已跑」「公平的边缘内中位数是否已跑」等作者的材料（`FACTCHECK`、`E/current-focus.md` 里有结果状态）；⑧ 审稿 M4②（「mostly by changing our implementation」给数：14 处里几处改成与官方一致、几处另修）、M5⑤（表里「终值 = 末 10 个评估点」没说只算云轮末的全量点，要与 4.6 一致）、C4（配置生成细节）、C6（预处理理由是事后读数）、S2（长句）、与官方对齐一节的 10 项偏离表；⑨ ⑩（审稿 S8：攻击成功率、干净精度、margin 三个指标各给公式；M3 里 4.6 的「reference」）⑪（S10：压成一段；C2 修辞句）。

### 全部连带待办（别丢；多数也记在进度表各块下）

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
