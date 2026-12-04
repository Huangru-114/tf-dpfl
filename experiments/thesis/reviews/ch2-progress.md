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
