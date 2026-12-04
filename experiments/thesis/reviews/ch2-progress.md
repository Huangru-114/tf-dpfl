# 第 2、3、1 章提纲审读进度（2026-12-03 起）

> 审读对象是**提纲**（`outlines/ch2-ch3-reorg.md`、`outlines/ch1-introduction.md`），不是正文。页面块号：`o2a1`（2.1–2.5）、`o2b1`（2.6–2.10）、`o3a1`（3.1 与改号）、`o1a1`（第 1 章）。
> 提纲审完后，正文阶段的块号沿用 `s<节号><a|f><轮次>`，进度继续写在本文件。

## `o2a1`：第 2 章 2.1–2.5（页面 https://claude.ai/artifact/W4b3hqE7kE7KG1J2TWfzgK）

23 张卡全部 ✔。

| 卡 | 内容 | 作者意见 | 处理 |
|---|---|---|---|
| A、I0 | 总览、章导读 | ✔ | 正文阶段重写导读（≤ 4 句，不再说「攻防留给第 3 章」） |
| 1a–1d | 2.1 联邦学习四段 | ✔ | 保留 |
| 2a–2c | 2.2 异质性三段 | ✔ | 2a 写正文时对着 4.6 核「特征分布偏斜」是否只写标签偏斜 |
| 3a、3c–3f | 2.3 分类、第三类、FedPer / FedRep、FedBN、副作用 | ✔ | FedPer 残句补完（以原文摘要为准）；FedBN 一句与 3.2 保持一致（统计量上传、边缘和云平均，客户端换回自己那份） |
| 3b | 第一、二类方法 | ✔ + 批注「这是原来的方向遗存，可删减」 | 两类合并一段，只留方法名与一句话 |
| 4a–4d | 2.4 批归一化与对抗样本 | ✔ | Q1 选 (a)：新增 2.4；4d 对抗遗忘并入 2.7.6；补 Ioffe & Szegedy 条目 |
| 5a–5d | 2.5 分层联邦学习 | ✔ | 公式记号统一（κ₁ / κ₂、η_k、ℓ）；2.5.2 结尾改成可检验的前提 |

问题：Q1 = (a) 新增 2.4、对抗遗忘并入 2.7.6；Q2 = (a) 去公式；Q3 = (a) 改写成可检验的前提。

## `o2b1`：第 2 章 2.6–2.10（页面 https://claude.ai/artifact/QAfe6Eq2BhSVCHtN6TPRmC）

读回（12-04 复查）：33 份记录（30 张卡 + 3 个问题）全部有状态，**6a、6b 已补点 ✔**；此前（12-03）缺的两张现已补齐。

| 卡 | 内容 | 作者意见 | 处理 |
|---|---|---|---|
| A | 总览 | ✔ | — |
| 6a、6b | 攻击面；BadNets 与 Blended | ✔（12-04 补点） | 提醒：Blended 的 α 与 Dirichlet 的 α 撞符号，写 2.6 时处理 |
| 6c–6f | 模型替换与边缘案例；DBA、CerP、Neurotoxin；Bad-PFL 位置；攻击表 | ✔ | DBA 无原文，写正文前请作者给 PDF，否则保留 [Check]；Bad-PFL「共用生成器」格写成本文威胁模型的设定 |
| 7a–7g | 2.7 组织方式与 2.7.1–2.7.6 | ✔ | 7e 末尾新加的一句（本文每个边缘有 500 张干净图）作者没有写意见，按 ✔ 保留，如要删请说；AdvPurge 补进 main.bib |
| 7h | 2.7.7 四条机制 | ✔ | — |
| 7i | 2.7.7 两段「分层」 | ✔；Q1 = (a) | 缩成一段保留 |
| 8a–8d | 2.8 四段 | ✔ | Bad-PFL 原文数字补进事实核对表 |
| 9a、9b、9d、9e、9f | 2.9 | ✔ | RoHFL、DARCS 只有摘要，正文只写摘要明说的内容 |
| 9c | FLVaccin 与 He 2026 | ✔ + 批注「删掉这一句」（拼音） | 理解为删 He 等 2026 那一句；FLVaccin 与 4.3.2 搬迁保留 |
| 10a–10d | 2.10 | ✔ | — |

问题：Q1 = (a) 缩成一段；Q2 = (b) **不列 H3**；Q3 = (a) **不放结果列**。
连带：2.10 只提 H1、H2；第 6 章约第 28 行关于 Hypothesis 3 的句子要改（不依赖 H3 编号）；第 1 章提纲与 current-focus 里「三个假设」已改成两个。

## `s21a1` / `s21f1`：2.1 联邦学习 正文（2026-12-04）

审读页 https://claude.ai/artifact/RSzy4Ua59aMUUNocAPaB5Z（`s21a1`）：7 张卡全部 ✔；Q1 = (a) 符号统一成 N 与 i；Q2 = (a) 删物联网段与「最受关注的研究方向之一」（物联网叙事挪到第 1 章 1.1）；Q3 = (a) 加 GDPR、CCPA 正式引用。

| 卡 | 作者意见 | 落实 |
|---|---|---|
| A、B–G | ✔ | tex 已改（`02_preliminaries_and_rw.tex` 2.1）：动机三段压成两段；FL 提出；形式化（N、i；修了 F_k → F；首句补谓语；第三个式子编号）；FedAvg 去掉 E、B 符号；末段指向 `sec:attack-surface` 与 `sec:threat-model`；删了没人引用的 `eq:fl-localloss` 标签；`main.bib` 加 `GDPR2016`、`CCPA2018`（文号与卷号我没有联网核对，请作者对照官方文本） |

落实稿页面（`s21f1`）：https://claude.ai/artifact/WcNw5CgGQUGCU6KZ6ryCJW，等作者逐张点 ✔。
编译：0 个错误，4 个未定义引用（与基线相同）。
连带待办：2.2 里仍用 E 表示本地 epoch 数，2.2、2.3、2.5 里的 K / k 在各自的审读里统一；1.1 要接住物联网叙事；GDPR、CCPA 条目请对照官方文本。

落实稿 `s21f1`（12-04 读回）：7 张卡全部 ✔，2.1 定稿。

## `s22a1` / `s22f1`：2.2 数据异质性 正文（2026-12-04）

审读页 https://claude.ai/artifact/5e86mqtzkFX2wMEn8ygc5U（`s22a1`）：6 张卡全部 ✔；Q1 = (a) 加「本文用到哪几类」（标签分布偏斜为主，一种划分另带数量偏斜）；Q2 = (a) 客户端漂移引用 SCAFFOLD；Q3 = (a) 软化为「一个主要难点」。

| 卡 | 作者意见 | 落实 |
|---|---|---|
| A–F | ✔ | tex 已改：开头两段合并并用 \cref 引表；表挪到第一段之后；新增「本文用到哪几类」一段（落实时去掉了 “only”，与「另带数量差异」矛盾）；客户端漂移去掉 E、引用 `karimireddy2020scaffold`、「根本张力」改「张力」；第二个后果一段软化并指向 `sec: NONIIDBAck`（现标签含空格，2.7.7 写好后改规范）与 `sec:observability`；表标题引用前补空格 |

落实稿页面（`s22f1`）：https://claude.ai/artifact/FSLNA37kFA7cyWKrDXYbe9，等作者逐张点 ✔。编译：0 个错误，4 个未定义引用（与基线相同）。
连带待办：2.3 里 FedProx 一段仍写「FedProx (FedProx)」且用 F_k、E；第 3 章搬迁后 `sec: NONIIDBAck` 改名。

落实稿 `s22f1`（12-04 读回）：6 张卡全部 ✔，2.2 定稿。

## `s23a1` / `s23f1`：2.3 个性化联邦学习 正文（2026-12-04）

审读页 https://claude.ai/artifact/CUAvRLhZcX8Rhsa8ZgcBLb（`s23a1`）：8 张卡全部 ✔；Q1 = 删掉 FedPer 的两句评价（「不保证收敛」「噪声梯度」，没有出处）；Q2 = FedRep 只写定性的线性收敛（样本复杂度式子我没有原文可核）。

| 卡 | 作者意见 | 落实 |
|---|---|---|
| A–H、Q1、Q2 | ✔ | tex 已改（2.3）：第一、二类去公式各压成一段（删 FedProx / pFedMe / Ditto 公式与评语）；第三类总述并用 N、i；FedPer 补完残句、去 E；FedRep 去维度与样本复杂度；FedBN 去 BN 公式与「<1%」，指向 3.2；`\gls{FedProx}` / `\gls{FedNova}` / `\gls{Ditto}` 改普通方法名（缩写与全称相同导致「FedProx (FedProx)」）；表 2.2 第一类加 SCAFFOLD、第三类开销格加标点；删无人引用的 `bf:cate II` |

落实稿页面（`s23f1`）：https://claude.ai/artifact/FEzzYguNKkVTD7sbKMPZtQ，等作者逐张点 ✔。编译：0 个错误，4 个未定义引用（与基线相同）；测试 46 passed / 1 skipped。
同时发出 2.4 审阅稿 `s24a1`：https://claude.ai/artifact/UV9bJbAKwSp6mG5GUZFyoR（5 张卡 + 1 个问题；要补 3 条 bib，页码没核对）。
连带待办：Related Work 里仍有 `\gls{...}` 以外的 FedProx 等描述，等该节并入 2.x 时处理；2.3 里 BN 的全称展开出现在 2.4 之前，2.4 写好后核对先后顺序。

## 12-04 纠正：中文栏必须是逐句全译

作者指出审读页的「中文（原文）」栏不是原文而是概括。核对数据：2.1–2.3 的所有页面都如此（中文栏字数是英文的 0.03–0.3 倍，真译文约 0.3–0.5 倍；2.1 落实稿 F4 一张卡 31 字对应 991 字符的英文）。处理：
- `reviews/tools/build_review_page.py` 加硬检查（中文栏长度 ≥ 0.28 倍、句数 ≥ 0.7 倍，否则拒绝生成），写进 `current-focus.md`「审读界面与流程」第 7 条；旧的 2.3 页面数据被它拒绝，是反向锚点。
- 重做：2.3 落实稿 `s23f2`（同一链接）、2.1–2.2 全译补全页 `s2122c`（不改 tex、不改英文）、2.4 第 2 版 `s24a2`（同一链接，重新组织为「引言 + 2.4.1 批归一化 + 2.4.2 对抗样本与 PGD」，2 个问题）。
- 2.3 的 tex 内容没有变。`s23a1` 的审读状态（8 张卡 ✔、Q1 删、Q2 定性）仍有效。

## 12-04 晚：作者对 2.4 与第 2 章写作底线的意见 → 第 2 章提纲第 3 轮 `o2c1`

作者意见：(1) 2.4 的 BN 与对抗样本互不相干、太简略，放在这里不合适，应在引入攻防之后再展开，并梳理这两个方向上针对它们的攻防工作；(2) 本章底线 = 任意工程学学位的读者读完就能读懂后文，每个概念、每个公式都要讲清楚，符号一致。
作者在对话里的选择：参数符号全书用 θ；撤掉 2.4、放进防御一节；不单独补「机器学习基础」一节（可参考往届论文写法——原文不在容器里，需要作者重传）。
我做的：`STYLE.md` 第九节（写作底线）、`NOTATION.md`（符号表与 10 处冲突）、`outlines/ch2-ch3-reorg.md` 〇·二、提纲页 https://claude.ai/artifact/TJSFpjQxifrbrPJztDm6H2（`o2c1`，7 张卡 + 3 个问题）。
文献检索（只见摘要，未读全文，页面里逐篇标注）：BNGuard / SoDa（arXiv:2509.13219）、BackdoorIndicator（arXiv:2405.20862）、FedBN（arXiv:2102.07623）、混合 BN（arXiv:1906.03787）、Benz 等 ICCV 2021、Dual BN 反驳（arXiv:2403.19150）、FLIP（arXiv:2210.12873）、MASA（arXiv:2411.01040）、Get Rid Of Your Trail（arXiv:2304.10638）、BadFU（arXiv:2508.15541）。
待办：作者审完 `o2c1` 后读回；先重写 2.1–2.3（θ、就地解释、公式逐个交代）；再写 2.4 HFL（原 2.5）起。
旧 `s24a2`（撤掉的 2.4）作废：BN 机制与 PGD 的材料并入 2.6.6 / 2.6.7，bib 要补的三条（Ioffe & Szegedy 2015、Szegedy 等 2014、Goodfellow 等 2015）照旧。

## 12-04 更正：目标是对齐课题组往届论文的写法，不是更高的门槛

作者上传 Hexu、LLM、Hugo 三篇的第二章后，我归纳了写法（`STYLE.md` 9.7），并错误地写了「我们要比它们解释得更多（如 softmax）」。作者纠正：要的是**对齐往届论文的写作风格和习惯**。
已改：`STYLE.md` 第九节开头加更正说明、9.7 第 3 条撤回；`o2c1` 页面的卡 F 换成更正版卡 F2（只列往届论文水平下真正要补的 9 处，撤掉「损失、梯度、epoch」等通用词汇），Q3 背景同步缩小。
往届论文的做法（采用）：术语用一个从句就地解释；每个公式后「Here, … is …」逐个交代变量；通用机器学习词汇不解释；每节开头有路线图；概念配例子；并列方法用总结表；相关工作每篇两三句加一个关键数字，章末定位。

## 12-04 夜（新会话）：`o2c1` 读回 + 2.1–2.3 按卡 F2 重做（tex 已改，未发落实稿页）

- `o2c1` 读回：数据库里只有总览卡 A 一条记录，无状态、批注为空 → 7 张卡没点。三个问题作者在对话里答复：
  Q1 符号冲突 = **逐条改**（作者还没说明细，等他列；θ 已定）；Q2 文献 = **先补读**（等作者发 FedBN / BackdoorIndicator / FLIP / MASA 等 PDF）；Q3 = **先重写 2.1–2.3**。
- 已改 `02_preliminaries_and_rw.tex` 的 2.1–2.3（只做卡 F2 列的项）：w → θ（第三类写 θ^s、θ^p_i，与 3.2 同一符号）；2.1 节首路线图 + 两个子节 label（`subsec:fl-problem`、`subsec:fedavg`）；式 (2.1) 与 (2.2) 后逐个交代变量与期望符号；式 (2.3) 的上标 / 下标 / τ 含义；2.2 节首路线图、IID 一个从句、表前交代 P_i(x,y)、P_i(x)、P_i(y)、P_i(y|x)、P_i(x|y) 与 P̂_i 的关系；客户端漂移加例子；
  2.3 路线图、第一类各方法一个从句（近端项、控制变量、FedNova）、第二类 Moreau 包络一个从句、第三类式 (2.7) 后「Here」、分类头 / 决策边界 / 表示 / 头各一个从句、FedRep 的 h_i∘φ 与嵌套 min 一句话、φ 与 θ^s 的对应、FedBN 句里加 BN 一个从句（指向 2.6.6 的 `\cref` 留了 TODO 注释，等该节写出）。
- ⚠ **我没有对着原文核的地方**（凭熟知的方法描述写，作者审时请重点看）：SCAFFOLD 的「控制变量 = 估计客户端更新方向偏离服务器的修正项」、FedNova 的「按本地步数归一化更新」、pFedMe 的「Moreau 包络 = 局部损失的平滑形式」。
- 编译：0 个错误、4 个未定义引用（基线不变）。2.4 起（分层联邦学习）的 `\mathbf{w}` 还没改，等 2.4 重写时一并改。
- 待办：2.1–2.3 落实稿审读页（中文栏全译）+ 2.4 HFL 审读稿同一轮发出。

## 12-04 夜：发出 2.1–2.3 落实稿 `s2123f3` 与 2.4 审读稿 `s24a3`

- **`s2123f3`**（2.1–2.3 落实稿，卡 A + F1–F11；英文栏是编译后的最终文字，黄色底 = 本轮新加的句子；中文栏逐句全译）：
  https://claude.ai/artifact/JSoDkvYzsGSU8e3MGc2RHa（slug `8d456f7e-c617-4cba-a07b-a96e891217d9`）。已 `declare_capabilities {"db": {}}`。读回：`collection = "review"`，`block == "s2123f3"`，文档 id `s2123f3-A`、`-F1`…`-F11`。
- **`s24a3`**（2.4 分层联邦学习审读稿，卡 A + P1–P4 + 3 个问题 Q1–Q3）：
  https://claude.ai/artifact/1ZvwP79v7tvddXSGEe3UEx（slug `04990a76-7fb9-4c23-8fd4-601a4a1c88f5`）。读回同上，`block == "s24a3"`，文档 id `s24a3-A`、`-P1`…`-P4`、`-Q1`…`-Q3`。
  要点：训练日程公式换记号（边缘 e、𝒞_e、本地步 s、κ₁ κ₂、先定义 θ̃_i(s)）；2.4.2 改成「可检验的前提」（式 (2.9) 的 ≪ 改成 <，d 举总变差距离，不剧透结果）；删「通信比计算高几个数量级」（Konečný 原文没核到）。
  **未对原文核**：Liu 等人（2020）的 κ₁ κ₂ 描述（来自现稿的公式）。
- 页面数据生成脚本：`reviews/pages/gen_s2123f3.py`、`gen_s24a3.py`（用 `page_helpers.py`，输出目录自填；生成命令见 `build_review_page.py` 头）。
- 下一步：读回两页；按作者意见改 `02_preliminaries_and_rw.tex` 的 2.4（`\mathbf{w}` 也在这一节改成 θ）→ 编译 → 2.4 落实稿 + 2.5 后门攻击审读稿。2.1–2.3 要等 `s2123f3` 的 ✔。

## 12-04 深夜：读回 `s2123f3`、`s24a3`；2.4 tex 已改；落实稿 `s24f3` 已发

- **`s2123f3` 读回**：12 张卡（A、F1–F11）全部 ✔ → **2.1–2.3 定稿**。
- **`s24a3` 读回**：A、P1、P2、P4 ✔；**P3 标「要改」**，批注「our systems 的有关内容应该写在下一章里而不是这里，不是吗？」→ 删去「本文系统沿用同样嵌套……R 起 κ₂ 的作用」那一段（第 3 章 3.2 已写「聚合沿用 HierFAVG」并 `\cref{sec:hierfavg}` 引回）。
  Q1 = (a) 公式照原论文记号（κ₁、κ₂、本地步 s；注意：(a) 的「再加一段说明本文系统」与 P3 批注冲突，按批注办，已在落实稿卡 A 说明）；Q2 = (a) 删去「几个数量级」；Q3 = (a) 2.4.2 里点名「假设 1」。
- **tex 已改**：`02_preliminaries_and_rw.tex` 的整节 2.4 换成审过的改写（P1、P2、P3 去掉末段、P4）；新标签 `sec:edge-statistical`、`eq:hier-step`、`eq:hier-schedule`；`eq:edge-homogeneity` 把 ≪ 改成 <。编译 0 错误 / 4 个未定义引用（基线）。式号：θ̃ 定义 (2.8)、日程 (2.9)、同质性 (2.10)。2.4 里不再有 `\mathbf{w}`。
- **落实稿 `s24f3`**（卡 A、F1–F3）：https://claude.ai/artifact/CmzpwGUFp8tewh6QssjTEz（slug `5f5ce352-24fe-4dee-84f8-26cbb9fbce03`），**等作者点 ✔**。生成脚本 `reviews/pages/gen_s24f3.py`。
- 向前引用：2.4.2 的「本章末尾的相关工作」「本章末尾陈述假设 1」指向还没写的 2.5 相关工作与假设一节。
- 下一步：2.5 后门攻击（原提纲 2.6；材料 `drafts/ch3-part-a-draft.md` 3.1、3.4，`outlines/ch2-ch3-reorg.md`）审读稿。

## 12-04 深夜：2.5 联邦学习中的后门攻击 审读稿 `s25a1` 已发（tex 未改）

- 页面：https://claude.ai/artifact/HuAXHxupgmxHgyxbCWknxj（slug `88dac34e-75a7-4f3a-8f62-9c3a8c6d855c`）。读回：`block == "s25a1"`，文档 id `s25a1-A`、`-P1`…`-P5`、`-Q1`…`-Q3`。生成脚本 `reviews/pages/gen_s25a1.py`。
- 材料：旧第 3 章 3.1（攻击面）与 3.4（代表性攻击），底稿 `drafts/ch3-part-a-draft.md` 3.1、3.4。改写要点：节首路线图；先用「停车标志加贴纸」讲清什么是后门攻击；两条轴写成完整句子加例子；Blended 公式后加「Here」；**新补** 模型替换与边缘案例（联邦场景的「更新被稀释」）；DBA 的论点按摘要更正（现稿把 CerP 的论点安在 DBA 上）；表里「阶段 1/2/3」改成「改动什么：样本 / 触发器 / 更新」，加 Bad-PFL 一行。
- **没有原文核的**：DBA、CerP、Neurotoxin 三篇（摘要记忆）；模型替换的放大倍数「随被平均客户端数增长」；表里 Bad-PFL「共用一个生成器」（依据本文 3.3，官方代码未核）。
- 三个问题：Q1 α 冲突（我倾向 α = 混合比例、PGD 步长写 η_PGD；**这是 NOTATION.md 里那批「逐条改」冲突中的一条**）；Q2 表的「阶段」列（倾向换成「改动什么」）；Q3 要不要加 IBA / PFedBA（倾向不加）。
- 下一步：读回 → 把 2.5 写进 tex（要搬出旧第 3 章 3.1 / 3.4 并改 `\cref`，节编号核对）→ 落实稿 + 2.6 防御审读稿（2.6.6、2.6.7 先补读文献）。

## 12-04 深夜：读回 `s24f3`、`s25a1`；2.5 已写进 tex；落实稿 `s25f1` 已发

- **`s24f3` 读回**：A、F1–F3 全部 ✔ → **2.4 定稿**。
- **`s25a1` 读回**：A、P2、P3、P4、P5 ✔；**P1（2.5 开头与攻击面）没有状态**（没点，不算通过）；Q1 = α 留给混合比例（PGD 步长写 η_PGD，已记进 `NOTATION.md`）；Q2 = 表里「阶段」换成「改动什么」；Q3 = 加学习型触发器一段（IBA、PFedBA，只用 LITERATURE.md 已核查的内容）。
- **tex 已改**：新 2.5「Backdoor Attacks in Federated Learning」（2.5.1 攻击面、2.5.2 代表性攻击，表 2.3）插在 2.4 与 Related Work 之间（Related Work 暂成 2.6，等整章重排）；**旧第 3 章的「攻击面」与「代表性攻击」两节已删**（标签 `sec:attack-surface`、`sec:attack-baselines`、`eq:blend`、`tab:attacks` 搬到 2.5，引用仍有效）。`main.bib` 加 `nguyen2023iba`、`lyu2024lurking`（⚠ 作者名单来自记忆，只写第一作者 + others，bib 里有核对注释）。BadNets / Blended / Neurotoxin 在 2.5 里用普通名字（`\gls` 会打出「BADNET (BADNET)」）。编译 0 错误 / 4 个未定义引用；`pytest tests/test_thesis*.py` 46 passed / 1 skipped。
- 与审过改写的差别：增加两个小节标题；「RFA 与 FoolsGold 的防御」「Bad-PFL」写「在本章后面描述」（防御与个性化两节没写，不写死节号；tex 里 `% TODO` 留了位置）；新增学习型触发器一段；表没有加 IBA / PFedBA 行（没有核实过的「共谋」「被攻击的假设」）。
- ⚠ 第 3 章开头导读（`03_adversary.tex` 约第 4 行）还写着「Section 3.1 定义攻击类别、3.4 回顾代表性攻击」，现在这两个 `\cref` 指向第 2 章；等第 3 章重写时改（编译不报错，文字已不准）。表 2.3 浮到了 2.6 标题之后一页，版面留到最后调。
- **落实稿 `s25f1`**（A、F1–F4）：https://claude.ai/artifact/HxE19Fa5GPYxEU2k8XvCc2（slug `89482392-9fe0-48e9-91c2-50d70316ba43`），**等作者点 ✔；F1 = 上一页没点的 P1，需要他这次点**。生成脚本 `reviews/pages/gen_s25f1.py`。
- 下一步：2.6 防御审读稿（2.6.1–2.6.5 五类防御：材料 `drafts/ch3-part-a-draft.md` 3.5；2.6.6 BN、2.6.7 对抗样本要先补读文献，等作者发 PDF）。

## 12-04 深夜：2.6.1–2.6.5 防御审读稿 `s26a1` 已发（tex 未改）

- 页面：https://claude.ai/artifact/WCJfUpsVGSVKaP8Fhx7sJi（slug `ec6d168d-5037-4e81-b3dc-6f8a07da2a6b`）。已 `declare_capabilities {"db": {}}`。读回：`collection = "review"`，`block == "s26a1"`，文档 id `s26a1-A`、`-P1`…`-P6`、`-Q1`…`-Q3`。生成脚本 `reviews/pages/gen_s26a1.py`（参数 = 输出 data.js 路径）。
- 卡：A；P1 = 2.6 开头 + 2.6.1 范数边界；P2 = 2.6.2 拜占庭鲁棒（加 Krum 得分式；末句「坐标中位数是第 4 章基线」）；P3 = 2.6.3 相似度与聚类；P4 = 2.6.4 参照式与符号式；P5 = 2.6.5 聚合后修复；P6 = 表 2.4 一览。
- 现稿问题（已在卡里标出）：positive→benign；Multi-Krum「得分最高」方向写反；truncated→trimmed mean；FoolsGold 与 Krum 的假设写成同一句（自相矛盾）；`subsection{…}` 残句混进正文（03_adversary.tex 约第 83 行）；symbol→sign；Post-remittance→post-aggregation repair；「凸包」与「Neurotoxin 结构上不可区分」无证据，已弱化/删除。
- **未对原文核**：本页全部十余篇防御论文（尤其 DeepSight 三个量、FoolsGold pardoning、Krum 条件 K ≥ 2f+3、Sun 等 norm difference clipping）。
- 三个问题：Q1 2.6.2 末尾写不写「坐标中位数是基线」（倾向只一句）；Q2 2.6.4 末尾「边缘服务器持有干净集」那句（倾向删，依 2.4 批注）；Q3 表 2.4 放不放、几列（倾向四列）。
- 下一步：作者点完 `s25f1`（尤其 F1）与 `s26a1` → 读回 → 把 2.6.1–2.6.5 写进 tex（搬出旧第 3 章 The Defence Landscape，改 `\cref`，标签 `subsec:norm/robust-agg/similarity/reference/posthoc` 保持有效）→ 落实稿。2.6.6 / 2.6.7 等作者发 PDF。

## 12-04 深夜：读回 `s25f1`、`s26a1`；2.6.1–2.6.5 已写进 tex；落实稿 `s26f1` 已发

- **`s25f1` 读回**：A、F1–F4 全部 ✔ → **2.5 定稿**（含上一轮漏点的 P1）。
- **`s26a1` 读回**：P1、P2、P4、P5、P6 ✔（A 是说明卡，无状态）；**P3 标「要改」**，批注：质疑「各自是一个二者都没有度量的量的代理（proxy）……」是否正确、proxy 用法是否准确。Q1 = (c) 2.6.2 不写「坐标中位数是基线」；Q2 = 删「边缘服务器持有干净集」那句；Q3 = 放表 2.4、四列。
- **对 P3 批注的结论**：作者质疑成立。(1) proxy 词不达意（Krum / FoolsGold 并不测量异质性，是**预设**其水平）；(2)「文献里不矛盾」「描述同一群体」不稳（两者为不同场景设计，只有用到同一联邦才冲突）；(3) 自查另发现：类别假设句「良性彼此不同、共谋者相像」只适用 FoolsGold，FLAME / DeepSight 的假设（良性占多数成簇）更接近 Krum → 类别假设改为「相似结构暴露恶意更新」，对立收窄为「FoolsGold 对 Krum」。
- **tex 已改**：`02_preliminaries_and_rw.tex` 在 Related Work 之前新增 `\section{Defenses in Federated Learning}`（新 2.6；标签 `sec:defence-landscape`、`subsec:norm/robust-agg/similarity/reference/posthoc`、`tab:defenses`、式 `eq:norm-clip`、`eq:krum-score`）；`03_adversary.tex` 旧「The Defence Landscape」整节已删（第 3 章引用仍有效）。Related Work 暂成 2.7。编译 0 错误 / 4 个未定义引用（基线）；`pytest tests/test_thesis*.py` 46 passed。2.6 开头留了 `% TODO(2.6.6/2.6.7)`，写那两节时补一句路线图。
- ⚠ 术语表长展开：`\gls{Krum}` 等第一次出现会打出「Krum Byzantine-robust aggregation rule (Krum)」之类（`00_acronyms.tex` 决定，旧稿同样）；已在假设句里用普通名字避开一处，其余待作者决定。
- ⚠ `NOTATION.md` 还没加 Δ_i（客户端更新）、M（裁剪边界）、s(i)（Krum 得分）、𝒩_i、f、K 的行；定稿时补。
- **落实稿 `s26f1`**（A、F1–F4）：https://claude.ai/artifact/7VhZkYGi7W7hTq2RZqHvc8（slug `3498a808-c977-40de-bb93-072be0823e69`），**等作者点 ✔；F2 = 被质疑的 P3，需重点看**。生成脚本 `reviews/pages/gen_s26f1.py`（参数 = 输出 data.js 路径）。读回：`block == "s26f1"`，文档 id `s26f1-A`、`-F1`…`-F4`。
- 下一步：读回 `s26f1` → 2.6.1–2.6.5 定稿；2.6.6 批归一化、2.6.7 对抗样本等作者发 PDF；之后异质性 / 分层如何破坏假设一节（原 2.7.7）、2.7 隐式防御与 Bad-PFL 等。

## 12-04 深夜：读回 `s26f1`；2.6.3 末段再改；落实稿 `s26f2` 已发

- **`s26f1` 读回**：F1、F3、F4 ✔（2.6 开头、2.6.1、2.6.2、2.6.4、2.6.5、表 2.4 定稿）；**F2（2.6.3）标「要改」**，批注：「“in some federations”是真实存在的说法吗？」。
- **结论**：不是文献说法，是我加的、无出处；同句「两种防御都没有度量它们所预设的异质性」也站不稳（FoolsGold 本身算两两余弦相似度）→ 两句都删，只留字面可推的：「这是关于良性客户端的相反陈述，不能同时描述同一个联邦」。tex 已改，编译 0 错误 / 4 个未定义引用（基线）。
- **落实稿 `s26f2`**（A、F1，只含 2.6.3 末段）：https://claude.ai/artifact/374EVBuU4uXzuh59NWQxpd（slug `110abb67-98c1-431d-b0ef-4643f5bf380e`），**等作者点 ✔**。生成脚本 `reviews/pages/gen_s26f2.py`。读回：`block == "s26f2"`，文档 id `s26f2-A`、`-F1`。
- 教训：我在 P3 的第一轮改写里又加了没有出处的概括（「某些联邦里成立」）——**写文献综述时，凡不是从引用或定义推出来的一般性断言一律不加**。
- 下一步：读回 `s26f2` → 2.6.1–2.6.5 定稿；2.6.6、2.6.7 等作者发 PDF。

## 12-04 深夜：读回 `s26f2`；「federation」换词；落实稿 `s26f3` 已发

- **`s26f2` 读回**：F1 标「要改」，批注：「把 federation 这个词换掉，除非你能给我找到证据有人这样使用过」。我没有证据 → 换掉：2.6.2「represent the federation」→「represent all clients」；2.6.3「the same federation」→「the same set of benign clients」。第 2 章现在没有「federation」一词。`03_adversary.tex` 第 70 行旧文字还有「heterogeneous federations」，第 3 章重写时再换。编译 0 错误 / 4 个未定义引用（基线）。
- **落实稿 `s26f3`**（A、F1、F2，两处单词替换）：https://claude.ai/artifact/D5oLzcVcHQmjGnJSu3hUYm（slug `61d9332f-8082-4840-938c-6ee5f111389e`），**等作者点 ✔**。生成脚本 `reviews/pages/gen_s26f3.py`。读回：`block == "s26f3"`，文档 id `s26f3-A`、`-F1`、`-F2`。
- 写作规则（本轮两次教训）：不用没有出处的一般性断言，也不用没有出处的名词用法（如「federation」当客户端集合用）；用 clients / population 等已有词。
- 下一步：读回 `s26f3` → 2.6.1–2.6.5 定稿；2.6.6、2.6.7 等作者发 PDF。

## 12-04 深夜：作者口头「同意」`s26f3`；2.6.6 / 2.6.7 文献清单已做

- 作者在对话里说「同意」；`s26f3` 页面上**没有勾选记录**（db 无文档）。按口头同意处理，进度里注明；如他其实是针对别的，以他说明为准。
- 文献检索结果与要他发的 PDF 清单：`reviews/ch2-reading-list-2.6.6-2.6.7.md`（A 类 8 篇、B 类 3 篇、C 类 4 篇）。检索只核到书目与摘要级，没读全文。
- 下一步：作者发 PDF → 我读并核 → 2.6.6 / 2.6.7 审读稿。

## 12-04 深夜：第 1 批 PDF 已读（5 个文件）

- 详见 `reviews/ch2-reading-list-2.6.6-2.6.7.md` 末节。Szegedy 2014、Goodfellow 2015 全文已读；Neural Cleanse 读到第 8 页。
- **两个文件传错**：`PGD.pdf` 实为 Ilyas 等 2019（黑盒攻击），不是 Madry 2018；`BNGuard.pdf` 实为硬件容错的 BN-Guard（Qian 等，ICIC 2026），不是联邦学习的 BNGuard（Xu 等，arXiv:2509.13219）。
- 提纲「触发器可看作朝目标类的定向扰动」按 Neural Cleanse §II 需加限定（后门通用且需注入模型，对抗样本针对单图）。
- 仍需：Madry 2018、BNGuard（Xu 等）、Ioffe & Szegedy、Hsieh 等、CCS；B 类按需。

## 12-04 深夜：第 2 批 PDF 已读（5 个文件，全部对）

- Hsieh 等 2020、Ioffe & Szegedy 2015、CCS、BNGuard（MobiHoc 2025 版）、Madry 等 2018 都是对的；第 1 批传错的两个已被替换。详见 `ch2-reading-list-2.6.6-2.6.7.md` 末节。
- 要点：BNGuard 与 CCS 都不是触发器型后门的检测，评估设定不同（BNGuard 非个性化 + OOD 毒样本；CCS 个性化 + 对抗训练 + 全部 BN 层 + HDBSCAN）；Hsieh 的「BN 在非 IID 下出问题」是标签偏斜下的精度问题，与后门无关，不能写成联邦学习里的后门结论。
- CCS 引言有一句与 2.6.3 的「良性更新紧凑」预设直接对应（可作后文「异质性决定前提」一节的出处）。
- bib 待改：`cui2026ccs` 作者补全名；`xu2025bnguard` 改 MobiHoc 2025；另补 Ioffe & Szegedy、Szegedy 2014、Goodfellow 2015、Hsieh 2020、Neural Cleanse。
- 下一步：写 2.6.6 / 2.6.7 审读稿（B 类 I-BAU、Weng 等可选发；不发则标明摘要级）。

## 12-04 深夜：2.6.6 / 2.6.7 审读稿 `s266a1` 已发

- 页面：https://claude.ai/artifact/Jzj82rqGffyc55gh2kXNDy（slug `91bab5d2-cb0a-409d-a31a-1350bff21a64`，文档号前缀 `s266a1`）；生成脚本 `reviews/pages/gen_s266a1.py`。
- 8 张卡：A 说明；P1–P3 = 2.6.6（BN 怎么工作 / 非 IID 下的 BN（Hsieh）/ BNGuard 与 CCS）；P4–P6 = 2.6.7（对抗样本、FGSM、PGD / 对抗训练与「后门 ≠ 对抗样本」（Madry、Neural Cleanse）/ CCS 与 SAU 怎么用对抗样本）；P7 = 表 2.5。
- 三个问题：Q1 每小节要不要一句「本文怎么用」（倾向 a 一句指路）；Q2 对抗训练的反面证据（Weng、FAT/CalFAT）要不要写（倾向 a 不写）；Q3 要不要表 2.5（倾向 a 放）。
- 未读原文而单独标出的：SAU 的描述（来自 LITERATURE.md 笔记与 `hardening/core.py` 文档字符串）；FedBN 只回指 2.3。
- 符号：BN 稳定常数 ε_BN、PGD 步长 η_PGD、扰动 r（δ 已是触发器生成部分，η 是学习率）；式号 2.14–2.17、表 2.5 预估。
- 待办（作者通过后）：写进 tex；术语表加 FGSM；bib 补 Ioffe & Szegedy、Szegedy 2014、Goodfellow 2015、Hsieh 2020、Neural Cleanse，改 `cui2026ccs`（全名）与 `xu2025bnguard`（MobiHoc 2025）；补 2.6 开头的 TODO 与 2.3 FedBN 段的 \cref。

## 12-04 深夜：`s266a1` 读回 → 2.6.6 / 2.6.7 写进 tex，落实稿 `s266f1` 已发

- 读回：P1–P7 全部 ✔；Q1 = (a) 每小节一句指路；Q2 = (b) 写一句、标明据摘要；Q3 = (a) 放表 2.5。无 ✎ 批注。
- 写进 `02_preliminaries_and_rw.tex`：2.6.6（标签 `subsec:bn`，式 2.14，表 `tab:bn-defenses` = 表 2.5）、2.6.7（`subsec:adversarial`，式 2.15–2.17）；插在表 2.4 之后、Related Work 之前。末句指路：2.6.6 → `\cref{sec:Detection-based-comparators}`（4.3.4），2.6.7 → `\cref{sec:Pre-upload-hardening}`（4.3.3）。
- Q2：只写了 Weng 等一句（核了 NeurIPS 摘要页：Weng、Lee、Wu；摘要说提高对抗鲁棒性使网络更易受后门攻击）；FAT / CalFAT 没写（摘要没核）。
- 两个 TODO 已清：2.6 开头加了一句；FedBN 段加了 `(\cref{subsec:bn})`。
- 术语表加 FGSM；bib 加 ioffe2015batch / hsieh2020non / szegedy2014intriguing / goodfellow2015explaining / wang2019neural / weng2020tradeoff，改 cui2026ccs（全名）、xu2025bnguard（MobiHoc 2025）。Hsieh、Weng 页码未核，没写；Neural Cleanse 作者表已对 PDF 首页。
- 编译：0 错误、4 个未定义引用（`app:inconclusive`、`app:retraining`、`sec:adaptive`、`sec:ethics`）、0 个未定义文献；`pytest tests/test_thesis*.py` 46 passed / 1 skipped。
- 落实稿页面：https://claude.ai/artifact/UDmjTj9aYTD6gcNB9ceBWd（slug `dc6f3c76-a2bf-413c-8f76-a634a0c87016`，前缀 `s266f1`）；生成脚本 `reviews/pages/gen_s266f1.py`。5 张卡：A、F1（2.6 开头与 FedBN 的补丁）、F2（2.6.6）、F3（2.6.7）、F4（表 2.5）、F5（术语表与 bib）。
- 版面遗留：表 2.4、2.5 都漂到本章末（第 28–29 页），留到全章版面统一处理。
- 下一步：等作者点 `s266f1`；然后 2.7（个性化的隐式防御 / Bad-PFL）、2.8–2.9、章导读最后写。

## 2.7 异质性与分层（项目 A）审读稿（2026-12-04）
- 页面 `s27a1`（slug `0e839255-ea3b-45d0-a356-83a2cc968be3`，https://claude.ai/artifact/2nx7S9Ym93aVgML7BeUD7G）：A 说明 + P1–P5 + Q1–Q3；生成脚本 `reviews/pages/gen_s27a1.py`。
- 材料：旧 `03_adversary.tex` 第 55–76 行（label `sec: NONIIDBAck`）+ 草稿 3.6 的分层一段。
- 核对：5.3 的「被错误过滤的良性客户端」是**图**（`05_evaluation.tex` 第 705–709 行，图注写明经验分布），不是表；第 3 章指标节没有「报告为分布」一句。
- 外部引用仅 CCS、Zawad、Edge-case、Kairouz；Zawad / Kairouz 只到摘要级（Q1）。
- 待用户勾选后：读回 `{"block":"s27a1"}` → 改 tex（新 2.7 节，旧稿删除，`sec: NONIIDBAck` 引用同步，02 第 ~105 行）→ 编译 → 落实稿。

## 2.7 落实 + 2.8 审读稿（2026-12-04）
- `s27a1` 读回：P1–P5 全 ✔；Q1 = abstract（据摘要，补 Zawad「攻击效率降低」一半）、Q2 = soften（2.6 两处承诺改成「检验是否仍成立」）、Q3 = cut（分层一段删「边缘上传少」半句）。
- tex 已写：`02_preliminaries_and_rw.tex` 新 `\section{Heterogeneity and Hierarchy Under the Defense Assumptions}`（`sec:hetero-defense`，现编号 2.7，原 Related Work 顺延 2.8）；小标题用 `\textbf`；03 旧 `sec: NONIIDBAck` 节已删；02 第 105 行与 03 引言的引用同步。编译 errors=0 / undefined_refs=4 / undefined_citations=0；test_thesis* 46 passed。
- 页面 `s27b1`（slug `e11d3451-e8d0-41d6-84e8-aa7a2abdecd5`）：F1–F2 = 落实稿，B1–B4 + Q1–Q3 = 2.8 审读稿；生成脚本 `reviews/pages/gen_s27b1.py`。
- 更正：Qin 等摘要核到「4 种攻击 × 6 种 pFL 方法、FEMNIST + CIFAR-10、600 次实验」，此前「没有证据」的说法错误；「ASR 低于 30%」仍无出处。Qin 等原文、Bad-PFL 原 PDF 本会话读不到（容器连不上 arxiv）；Bad-PFL 数字取自 `defense/edge-native/LITERATURE.md` 2.1。
- `s266f1`-F1 在库里仍是旧批注（「…」），页面当时已用完整段重发，等用户重勾。

## 2.8 审读稿读回（2026-12-04 深夜）——暂停，等 Qin 与 Bad-PFL 原文
- `s27b1`：F1 F2 ✔（2.7 定稿）；B1 ✔；B2 ✎「我给你上传 qin 的原文，你读了之后再说」；B3 ✎「我给你 bad-pfl 全文后你再核对，我感觉你给出的几组数字很可疑」；B4 ✔（数字部分依赖 B3，待核）；Q1 = send；Q2 = 备注「看了原文后再说」；Q3 = full（前提：数字核对过）。
- **2.8 未写进 tex**；旧 `sec:def-pfl` 节原样保留。
- **不可信的数字**：B3 全部数字（取自早先会话对原文的摘录 `LITERATURE.md` 2.1，数据集未记录）；`04_methodology.tex` 第 653–655 行已写的 80.29% / 97.95%（自带 `\needsinput`，要核是不是 CIFAR-10、FedRep、无防御）；「ASR 低于 30%」无出处已删；Simple-Tuning 做法未核。
- 已核（摘要级）：Qin 等 4 攻击 × 6 方法、FEMNIST + CIFAR-10、部分共享更稳（FedBN、FedRep）；Bad-PFL 摘要三条。
- 原文到了以后的逐项核对清单与产出顺序见 `current-focus.md`「〇〇　2026-12-04 深夜交接」。

## `s28a1`：2.8 个性化作为隐式防御，对照原文重审（2026-12-04 夜）

作者发来 Qin 等（KDD 2023）与 Bad-PFL（ICLR 2025）原文，要求重做 2.8 的审查。读了 Qin 全文与 Bad-PFL 正文 + 附录 B，逐条对现稿。页面 https://claude.ai/artifact/NaVCuCnCBpvaxZLoNEYoh4（slug `aebcd69c-7ece-4ddc-8a38-1263295c9953`）：卡 A、P1、P2、P3、P3b、P4 + 问题 Q1–Q3，**作者未审**。
发现：错 2（删错「四种攻击、六种方法」；「ASR < 30%」归属错）、说过头 4、该补 3；详见 `outlines/ch2-s28-audit.md`（含建议英文稿）；数字已入 `FACTCHECK.md`「2.8」分区（2.8-1 … 2.8-17）。
**tex 未改**（2.8 正文尚未写入 `02_preliminaries_and_rw.tex`）。作者审过后：按答复写入、编译、出落实稿。

### `s28a1` 读回与落实（2026-12-04 深夜）
读回（`db_query`，slug `aebcd69c-7ece-4ddc-8a38-1263295c9953`）：P1 ✔、P3b ✔、P4 ✔；**P2 ✎、P3 ✎**（批注：不要用「the authors」，统一写 Qin et al. / Fan et al.；引用 Bad-PFL 时写法与引用 Qin 时一致）；卡 A 无状态（说明卡）；Q1 = (b) 不写 BN 那句，留到 4.3.2；Q2 = (b) 数字全写在文字里；Q3 = (a) 稳健聚合那两句留在 2.8。
落实：tex 写入 `02_preliminaries_and_rw.tex` 新节 2.8「Personalization as an Implicit Defense」（`sec:def-pfl`，印刷页 26–28；节首路线图一句是 Claude 新加）；`03_adversary.tex` 里旧同名节删除（原文备份不在仓库）；`00_acronyms.tex` 里 ASR 全称改小写（否则句中展开成大写）。编译 0 错误、4 个未定义引用（基线）。
落实稿页面 `s28f1`：https://claude.ai/artifact/CwighiwcGjkpLBwDXiam3h（slug `60b860b9-f847-437a-bb30-066677f03044`；卡 F0–F6 + Q1，**作者未点**）。

## `s29a1`：2.9 分层与个性化设定下的防御 英文初稿（2026-12-04 深夜）
页面 https://claude.ai/artifact/DHPU4TCZUHu2pFfgwiFyn8（slug `637768e4-a9cf-4292-847c-7993d0761a59`）：卡 A、I、P1–P6 + Q1–Q3，**作者未审**。
**限制**：本会话没有读过 2.9 涉及的任何论文原文；细节来自作者审过的文字、`LITERATURE.md` 旧记录与摘要，逐条标了 [待核]。Q1 = 没读过原文的怎么办（倾向：先落实、PDF 后补核）；Q2 = FoggyTrust 放哪；Q3 = 4.3.2 何时压缩。bib 缺 SHIELD、RoHFL、DARCS、Al-Maslamani、Alqattan 条目（正文用 TODO- 占位）。tex 未改。

## `o3a1` 与 `o1a1`：第 3 章 3.1 与第 1 章的审读页（2026-12-04 夜，新会话）
- 先把本地分支快进到远端（落后 23 个提交），再读交接。**tex 未改。**
- `o3a1`（第 3 章；slug `99bd2603-982e-4f8c-8b59-acb55dfcfb8d`，https://claude.ai/artifact/Kz6Hbhe2zzi57yhdyGGpje）：卡 A、I（章导读）、P1–P5（3.1 的五段**英文拟写稿** + 中文全译）、H（3.2 / 3.3 的改号与杂项清单）+ Q1–Q3（α → ρ；持久性阈值符号；章标题）。生成脚本 `reviews/pages/gen_o3a1.py`。
  要点：持久性旧定义（「仍高于 τ 的通信轮数」）与 `harness/durability.py` 的实际口径不一致（零点 = 最后投毒云轮末尾，单位有效轮，取第一个低于 τ 的云轮末评估点）→ 新稿按实际口径写；「τ = 0.5 由 Neurotoxin 提出」无出处，不写；SoK 与 Neurotoxin 我都没读过原文。
- `o1a1`（第 1 章提纲；slug `a2ae062e-2929-4924-83b1-af46c99f0538`，https://claude.ai/artifact/M68MY1gnmky1kCyGbKcdt3）：卡 A、1.1–1.10 + Q1–Q3（是否单列贡献；6 章还是 7 章；伦理写第 1 章还是只留第 6 章）。生成脚本 `reviews/pages/gen_o1a1.py`。
  要点：第 6 章还写着 Hypothesis 1/2/3，而第 2 章只剩 H1、H2；GPU 小时三处来源口径不同，需重算；`sec:ethics`、`sec:adaptive` 仍未定义。
- 读回：`db_query`，collection `review`，`where: [{field:"block", op:"==", value:"o3a1"}]`（或 `o1a1`）；每张卡都要有状态。

## `s29a1` 读回与落实（2026-12-04 深夜）
读回：卡 A、I、P1–P6 全部 ✔；Q1 = (a) 先落实、PDF 之后补核（备注「给我出个名单」）；Q2 = both（¶1 加 FoggyTrust 两句，2.10 再引用）；Q3 = later（4.3.2 暂不动）。
落实：tex 写入 `02_preliminaries_and_rw.tex` 的 2.9「Related Work」（`sec:rw` 保留，4.3.2 的引用仍指向它；旧稿里与 2.1–2.4 重复的通用综述删除，Hier-pFedMe / PHE-FL 压缩并入 ¶5；章导读第 7 行的 `sec:rw` 句未动，章导读最后写）。印刷页 28–29；节号：系统模型 3.3、威胁模型 3.4、检测式对照 4.3.4。编译 0 错误、4 个未定义引用（基线）、**6 个未定义文献（TODO- 占位键：SHIELD、RoHFL、DARCS、Al-Maslamani、Alqattan、FoggyTrust）**；`pytest tests/test_thesis*.py` 46 passed / 1 skipped。
文献清单：`reviews/ch2-s29-literature-todo.md`；事实核对表 `FACTCHECK.md`「2.9」分区（2.9-1 … 2.9-9，全部待核）。
落实稿页面 `s29f1`：https://claude.ai/artifact/Sy9TkTCW2CCQxGtRzQAduc（slug `d24b54fe-ed8e-49a5-9617-3522f0e8e3f3`；卡 F0、L、F1–F7 + Q1，**作者未点**）。生成脚本 `reviews/pages/gen_s29a1.py`、`gen_s29f1.py`。
注：`s29f1` 里 Alqattan 一条写「没有原文证据」，实际 LITERATURE 记录里有 40 / 120 的具体数，只是本会话没核原文；以 `FACTCHECK` 2.9-5 与清单为准。

## `s210a1`：2.10 研究空白与假设 + 章导读 英文初稿（2026-12-04 深夜）
第 2 章只剩这两处。页面 https://claude.ai/artifact/HQzq8ZhTME93ypryF7qMXt（slug `84ebf6d3-f4d5-4963-876f-a3acb56189ef`，块号 `s210a1`）：卡 A、P1（三点观察）、T（对照表 7 行）、P2（新颖性表述）、P3（措辞底线）、P4（H1、H2 与假设表）、I（章导读）+ Q1（SHFL 要不要进 2.9）/ Q2（表几行）/ Q3（新颖性写到什么程度），**作者未审**。生成脚本 `reviews/pages/gen_s210a1.py`。
要点：草稿 3.11 末句「没有找到把边缘层当作防御作用位置的工作」与 2.9（SHIELD、FoggyTrust）矛盾，已改成「中间层防御有，但没为个性化设计、没用优化型触发器检验」；同时删「没有让边缘对离开机构的东西采取行动」半句。12-04 重新网页检索 3 次（只读摘要）：没找到同时占「分层、个性化、优化型触发器」的工作；新见 SHFL（未写进 2.9）、Sensors 2023 边缘—云协同防御、BDpFL（arXiv 已撤稿，不引）。
**tex 未改**。作者审过后：写入 2.10（标签 `sec:research-gap` 保留；`03_adversary.tex` 里残留的半句「Research Gap」节删除，其标签由 2.10 接管，第 3 章导读第 4 行的引用自动有效）、重写章导读（`02` 第 3–8 行）、编译、出落实稿、按 Q1 补 SHFL 的 bib。

## `o1a2`：第 1 章提纲第 2 版（2026-12-04 夜）
作者上传四篇参考论文的第 1 章（LLM-网络安全、Hexu、Hugo、Zainab；**不入库**，只在会话沙箱）。逐篇读完后对照第 1 版：小节顺序大体对；不同处 = 单列「贡献」（四篇都没有）、生成式 AI（只有 1 篇有，STYLE.md 的「四篇都有」是错的）、伦理放得太靠后且写得太长、研究方法与范围可合并、SDG（四篇都没提）。
同一个页面链接（slug `a2ae062e-2929-4924-83b1-af46c99f0538`）已换成第 2 版，块号 `o1a2`（第 1 版 `o1a1` 作者没点过，作废）；生成脚本 `reviews/pages/gen_o1a2.py`。9 张提纲卡 + 对照表 + Q1（贡献不单列？）+ Q2（6 还是 7 章）。`STYLE.md` 第一节已更正。
`o3a1` 作者已点 A、I 两张，其余未点。

## `s29c1`：用作者发来的摘要核对 2.9（2026-12-04 深夜）
作者发来五篇摘要（SHIELD、SCHFL 101055、Al-Maslamani、Alqattan 2024、FoggyTrust）。结果：Alqattan 描述漏了「非定向攻击下分层更稳健」且把平面系统当成两层分层 → 已改，「混杂」一句被证实（20 云轮；三层 40 / 四层 120 次边缘聚合）；SHIELD 规模写错（250 客户端 / 25 网络是四层；CIFAR-10 用 100 客户端三层）→ 已改；**101055 是秘密共享 + 差分隐私的安全聚合，不是投毒防御**，旧记录的「DARCS：信誉分 + 余弦 + 高斯噪声」对不上（很可能是另一篇）→ 已从 ¶1 撤掉，该文移入 ¶6；FoggyTrust、Al-Maslamani 基本证实；SHIELD 与 Al-Maslamani 明说假设中间聚合器诚实 → 新增到 ¶6 作为「边缘可信」假设的先例（待作者确认）。
tex：`02_preliminaries_and_rw.tex` 2.9 的 ¶1、¶2、¶6；`main.bib` 新增 5 条（作者首字母 / 页码标在 `% TO VERIFY` 注释）。编译 0 错误、4 个未定义引用、1 个未定义文献（`TODO-RoHFL2023`）。
页面 https://claude.ai/artifact/4MZqsPkFo7oAHETUhgGUCs（slug `1b2a8805-4556-4a7d-99ee-8fa0689a0704`，块号 `s29c1`：卡 A、C1–C3、L2 + Q1（DARCS）/ Q2（¶6 新句）），**作者未审**；它取代 `s29f1` 里 F2（¶1）、F3（¶2）、F7（¶6）三张卡的文字，其余卡不变。生成脚本 `reviews/pages/gen_s29c1.py`。

## `s1a1`：第 1 章文字审议稿（2026-12-04 夜）
作者要求「先出第一章的文字审议稿」。页面 https://claude.ai/artifact/BHAkb7RTrBYUKdZ5tmnXJC（slug `533d4be7-e46a-4f03-a391-b93690b8f9c5`，块号 `s1a1`）；生成脚本 `reviews/pages/gen_s1a1.py`；英文稿同时落盘 `drafts/ch1-draft.md`（约 1460 词，平均句长 18.5 词，无分号）。**tex 未改。**
- 按提纲第 2 版的默认写（作者没点 `o1a2`）：不单列贡献（1.3 末一句）、6 章、研究方法与范围合并为 1.5、伦理与可持续合并为 1.6 且不写 SDG、不放实验数字。
- 三处【作者】只给草稿（写进 tex 时加红框）：1.1 ¶3 的真实场景例子、1.3 的受益方、1.6 的伦理立场与 GPU 小时；1.7 生成式 AI 一字未写。1.2 的检索日期留空。
- 卡 1.4、1.8 按规则加了 `nolint`：1.4 的 RQ1./RQ2. 编号被当成句子，1.8 中文天然紧凑（0.26 倍），译文完整。
- 问题：Q1 三处【作者】怎么处理；Q2 1.2「没有找到」的写法；Q3 1.1 要不要示意图。

## 第 1 章落实（2026-12-04 夜）
- 读回：`s1a1` 16 条记录全有状态（卡全 ✔；Q1 = draft、Q2 = search、Q3 = later）；`o1a2` 全 ✔（Q1 = sentence、Q2 = six）。
- 作者批注：1.1c 给了例子（Gupta 等 2021，IEEE CIC，pp. 16–25，doi 10.1109/CIC52973.2021.00013；键 `gupta2021hierarchical`）；1.2 日期「2026 年 12 月」；1.6 两处占位「去掉吧」；1.7 给了声明（对话式 AI 参与：提纲与段落结构建议、对照仓库与原文事实核对、实验代码库构建）。
- **tex 已写**：`01_introduction.tex`（1.1–1.8；删模板占位 `ioannidis_coherent_1991` 与孤 `\gls{IoT}`）；`main.bib` 加 Gupta 条目（来自作者给的信息，**未读原文**，条目内有注释）；标签 `sec:background / problem / goals / rqs / method-scope / ethics / genai / outline`。编译 errors=0、undefined_refs 4 → 3（剩 `app:inconclusive`、`app:retraining`、`sec:adaptive`）、undefined_citations 6（都是 2.9 的 `TODO-` 占位）；`pytest tests/test_thesis*.py` 46 passed / 1 skipped（中途 `drafts/ch1-draft.md` 缺「---」分隔线让守卫红过，已修）。
- 落实稿 `s1f1`：https://claude.ai/artifact/BzYskkhR2QgsyofyVv3ivr（slug `59046cda-1aa7-4a92-9ffc-00b985a74817`；卡 A、F1–F8 + Q1），与审议稿不同的 5 处：F2 例子、F3 日期、F4 红框、F6 删占位、F7 声明（英文是 Claude 译的；Claude 提醒作者清单未含「起草英文段落与逐句中文翻译」）。F7、F5、F8 加了 `nolint`（中文 0.27 倍 / 编号被当成句子）。
- 待作者：F4 红框（1.3 受益方与合作机构）；Q1。
- 连带待办：第 4 章 4.1 与图 4.1 的「Answers RQ」可加指向 `sec:rqs`；第 6 章仍有 Hypothesis 1/2/3 与「pending execution」；2.9 的研究空白与假设节还没写（1.4、1.8 已指向它）；GDPR / CCPA 两条 bib 要对官方文本。

## 2.9 / 2.10 读回与落实（2026-12-04 深夜）——**第 2 章文字全部写完**
读回：`s210a1` 全部 ✔（A、I、P1–P4、T）；Q1 = add（2.9 ¶1 加 SHFL 一句）、Q2 = seven（表 7 行）、Q3 = date（写检索日期）。`s29c1` 全部 ✔（A、C1–C3、L2）；Q1 = never（不写「DARCS 那一类」，不再找那一篇）、Q2 = keep（¶6 保留「SHIELD 与 Al-Maslamani 也假设边缘可信」）。`s29f1` 在库里**没有任何状态**（作者没点；未改动的段落按 `s29a1` 的 ✔ 处理，文字相同；已在落实稿说明）。
落实：tex 写入 2.10「Research Gap and Hypotheses」（`sec:research-gap`；表 2.6 对照表 7 行 `tab:position`、表 2.7 假设表 `tab:hypotheses`）、章导读重写 4 句、2.9 ¶1 加 SHFL 一句；`03_adversary.tex` 残留的半句 Research Gap 节删除；`main.bib` 加 SHFL（作者取自 arXiv 列表）。编译 0 错误、4 个未定义引用（基线）、1 个未定义文献（`TODO-RoHFL2023`）；`pytest tests/test_thesis*.py` 通过。
落实稿 `s210f1`：https://claude.ai/artifact/LPWmKvukVNW6njF6TRtnqS（slug `9d025721-2032-491f-91ff-1aad3d8d1645`；卡 F0–F7 + Q1，**作者未点**）；生成脚本 `reviews/pages/gen_s210f1.py`。
第 2 章遗留：RoHFL 摘要（占位引用）；2.9 里 FLVaccin / FeatShield / RaSA / Hier-pFedMe / PHE-FL / SHFL 的待核；全章表格版面（表 2.3–2.7 都漂到章末）；**投稿前自己再查一次文献并改 2.10 的检索日期**。

## 第 2 章定稿（2026-12-04 深夜）
读回 `s210f1`：F0–F7 全 ✔，Q1 = ok；作者说「通过第二章」→ 第 2 章文字定稿（`s29f1` 无状态记录，按作者通过第二章处理）。tex 里已是最终版本（2.1–2.10 + 章导读）；另清掉 2.5.2 DBA 段一条过期的 `% TODO`，补成 `(\cref{subsec:robust-agg,subsec:similarity})`（输出「Sections 2.6.2 and 2.6.3」）。编译 0 错误、4 个未定义引用（基线）、1 个未定义文献（`TODO-RoHFL2023`）。给作者上传 Overleaf 的文件：`00_acronyms.tex`、`02_preliminaries_and_rw.tex`、`03_adversary.tex`、`main.bib`（作者的 Overleaf 无 Git 同步，要覆盖上传）+ `thesis.pdf`。
遗留：RoHFL 摘要；2.9 待核（FLVaccin / FeatShield / RaSA / Hier-pFedMe / PHE-FL / SHFL）；全章表格版面；投稿前再查文献并改 2.10 的检索日期。

## 第 3 章落实（2026-12-04）

- `o3a1` 读回：A、H、I、P1–P4 ✔；P5 删（作者：后面没有报告这个）；Q1 = ρ，Q2 = τ_ASR，Q3 = 章标题 “System and Threat Model”。
- tex：`03_adversary.tex` 开头换成新 3.1（`sec:backdoor-formal`；小节 3.1.1 `subsec:metrics`），旧「形式化 / 工作流 / MTA·TPR·FPR」三块已去掉；P5 不进第 3 章。
  `00_acronyms.tex` 删 MTA（TPR / FPR 保留，4.7 就地定义并使用）；`04_methodology.tex` 第 93 行 “aggregation periods R” → “cloud-cycle lengths R”。
  第 3 章里没有空的 Research Gap 节与 `sec:sys-local`（合并后已不存在）。
- 编译 errors=0、undefined_refs=3（`app:inconclusive` / `app:retraining` / `sec:adaptive`）、undefined_citations=1（另一会话的）；主题测试 46 passed / 1 skipped。
- 落实稿 `s31f1`：https://claude.ai/artifact/WzVFDWDvV8qB3EURkeA3Lc（slug `f2dfd29b-ba60-43f7-8911-65b7c4dfb9d1`；卡 A、I、P1–P4、D）；生成脚本 `reviews/pages/gen_s31f1.py`。
- 未决：`sec:adaptive`（`s39f1` T4）；3.3 的冻结特征提取器 F 与 2.1 的 F_i 重名（等作者符号明细）；4.3 的 `\needsinput`（80.29% / 97.95% 核过，但框里还要官方代码复现结果，没删）。
- `s1f1` 读回（12-04）：F1–F8 全 ✔；F4 意见「没有！删除红框」、Q1 = drop → 已从 `01_introduction.tex` 1.3 删掉 `\needsinput`。第 1、3 章都已是最新版写进 tex（`s31f1` 7 张卡全 ✔）。
