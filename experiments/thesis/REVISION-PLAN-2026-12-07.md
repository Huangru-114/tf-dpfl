# 按导师意见修改论文与补实验的计划（v2，2026-12-07）

> 依据：导师 12-07 的意见 + 分支 `claude/gallant-feynman-tu090c` 的现状（`experiments/defense/edge-native/current-focus.md` 最上一节、
> `experiments/thesis/EXPERIMENT-REQUESTS.md`、FINDINGS F-145 / F-146、论文 tex、`fedavg/` 代码）。
> **导师在 Overleaf 上的批注都是图的格式，按用户要求以后单独处理，不在本计划里。**
> 机时按 F-146：一卡三跑一个包约 4.4 GPU 小时（每 run 约 1.5）；周预算约 100 GPU 小时（D-047）。**标「估」的都没实测。**
> 本文件只是方案。按 CLAUDE.md 交互约定，用户说「开始改」之前不动代码、不改登记表、不改 tex。

---

## 〇′、用户 12-07 的答复与由此改动（以本节为准，与下文冲突时按本节）

| 问题 | 用户答复 | 计划改动 |
|---|---|---|
| 代表性防御 | FLTrust 可以 | B2 不变 |
| 攻击基线 | 问「那攻击基线呢」 | 见下面「攻击基线」；建议按导师意见不跑，写进局限 |
| MEDH | 先做集中布点 | MEDH = 参与率 0.2 × B = 0 × **集中** × {不设防, 边缘中位数} × s42–44 = **6 run，约 12 GPU 小时**；分散布点等集中结果再定 |
| 配对组 H1 臂 | 要更多解释 | 见下面「H1 臂」；待用户定 |
| BNFS | 已在集群上跑 | A.4 改为「已交，回传后跑 `bnf_verdict.py placebo`」 |
| 有效数字 | 可以 | 第四节规则生效 |
| 判定门槛 | 看情况，还要看均值等 | 见下面「判定规则 v2」；四个新预注册都用它 |

**攻击基线**：导师原话是「BadNets、Blended、DBA 等较弱攻击可以不跑」。仓库里其余候选（Neurotoxin、CerP、IBA）都没接到正式取数路径，Neurotoxin 的掩码方向还没核实（陷阱 #4），答辩前不现实。
建议：只评估 Bad-PFL，局限一节写清楚（理由：Bad-PFL 是针对个性化联邦学习的最强已知攻击；固定触发器的攻击在部分共享的个性化方法下已知较弱，2.8 节 Qin 等；本系统没有重新验证）。
备选（若导师或答辩委员会可能追问）：静态三种攻击的代码已完成、登记表有 4 云轮探路组 ATKP（4 run，约 1 GPU 小时）；只跑 BadNets 一格正式版（集中 × B = 0 × 三个种子，约 4.4 GPU 小时）就能回答「固定触发器在这个系统里会不会跨边缘传播」。默认不跑。

**判定规则 v2**（三个种子，配对差 d₄₂、d₄₃、d₄₄；门槛 θ，例如 0.10）：

| 标签强度 | 条件 | 论文写法 |
|---|---|---|
| **一致** | 三个种子都过 θ | 「在三个种子中都 …」 |
| **均值支持** | 均值过 θ，且没有任何种子在反方向超过 θ（允许一个种子没过 θ） | 「平均 …（2 / 3 个种子过门槛）」 |
| **方向不一致** | 有种子在两个方向都超过 θ | 「种子间不一致，判不出」 |
| **无差异** | 三个种子都 \|d\| < θ | 「差异小于 θ」 |

每个判定都报：三个种子各自的值、均值、最小–最大。三个种子算不出有意义的置信区间（bootstrap 区间塌成最小–最大，第 6 章已承认），所以不报 p 值。
防御目标（降幅 ≥ 0.5 且精度代价 ≤ 0.02）同样按上表分「一致达标 / 均值达标」。

**H1 臂**：解释见回复；用户定之前不登记 MTH1。

---

## 〇、总览

| 编号 | 导师意见 | 新实验组（暂定名） | 新代码 | 新 run | 机时（估） | 必需？ |
|---|---|---|---|---|---|---|
| **A** | 4.3.1 D3：自适应攻击者伪造 BN 统计量 | **BNFD**（分散 × 伪造 / 诚实 × 只打分）；可选 **BNFS**（已写好的安慰剂） | 无（开关都已有） | 6（+3） | 9（+4.4） | BNFD 必需；BNFS 建议 |
| **B1** | 5.4：高参与率中位数 | **MEDH**（参与率 0.2 × B = 0 × 两种布点 × {不设防, 边缘中位数}），**替代 MEDF** | 无 | 12 | 24 | 必需 |
| **B2** | 5.4：一种适用于分层设定的代表性防御 | **FLT**（边缘层 FLTrust × 两种布点） | `defense/fltrust.py` 等 | 2 探路 + 6 | 11 | 必需 |
| B3 | BadNets / Blended / DBA 不跑 | ATKP / ATK 挂起 | 无 | 0 | 0 | — |
| **C** | 平坦 / 分层只改聚合拓扑 | **MTF**（配对平坦臂）；可选 **MTH1**（4 边缘、每轮都上云） | 一个开关 `federation.virtual_groups` | 6（+6） | 9（+9） | MTF 必需；MTH1 建议 |
| **D** | 有效数字统一 | — | `harness/thesis_numfmt.py` + 测试 | 0 | 0 | 必需 |

必需部分合计约 **53 GPU 小时**，加上建议项约 **67 GPU 小时**，一周预算以内。

**执行顺序**（第 一 节细说）：

| 天 | 代码 / 登记 | 集群 | 论文 |
|---|---|---|---|
| 1 | 写预注册 N-020 … N-023 + DECISIONS；登记 BNFD / MEDH；挂起 ATKP / ATK / MEDF | 交 BNFD（2 包）、MEDH 第一包（探显存）、（BNFS） | — |
| 2–3 | 写 FLTrust 与 `virtual_groups`（含测试、L1） | 交 FLT 探路包、MTF（2 包）；MEDH 其余 3 包 | 改不依赖新结果的部分：4.4 设定表、5.4 结构、4.3.6 |
| 4–7 | 判定脚本 | 交 FLT 全量（2 包）、（MTH1） | 有效数字全文过一遍；D3 前半 |
| 8–12 | — | — | 填数：D3 新小节、5.4、拓扑小节、表 5.5 与总览图、第 6 章、摘要 |

---

## 一、A：自适应攻击者伪造 BN 统计量（第 50 页 4.3.1 D3，及 5.2）

### A.1 论文现在的说法与要回答的问题

- 5.2 末段：BN 统计量那部分的范数分得开攻击者（**分散布点** AUROC 0.90–0.91），但「这些统计量私有，自适应攻击者可能可以不付代价地改掉它」——「an inference from the code, and we did not test adaptive attackers」。
- 4.3.1 D3 引用同一个推断，后面跟着红框。
- 所以要回答的就是两件事，**而且要在 5.2 自己的设定（分散布点）下回答**：
  1. 伪造之后，统计量类的分数（统计量范数、参照打分）还分不分得开攻击者？
  2. 伪造对攻击有没有代价（攻击成功率有没有降）？

### A.2 现有证据为什么不够

BNFC（已回传，F-145）测的是 **B = 1、集中布点**：
- 集中布点下边缘视角本身就被污染（5.2 自己说只有分散布点能公平比较），而 5.2 的 0.90–0.91 是分散布点的数；
- BNFC 有伪造臂的统计量范数（`norm_s`，AUROC 0.693 / 0.709），但**诚实对照（ERP / ERC）没开 `update_geometry`，没有这一列**，无法做「诚实 vs 伪造」的配对；
- B = 1 下受害边缘 ASR 反而高 0.16–0.27，原因未定（可能是轨迹分叉）。

BNFC 可以在论文里用作**补充**（集中布点、B = 1 下同样被绕过），主证据换成 BNFD。

### A.3 实验设计：BNFD

| 因素 | 取值 | 理由 |
|---|---|---|
| 布点 | 分散 [3,3,2,2] | 与 5.2 的 0.90–0.91 同一布点 |
| 边缘共享块 | B = 0 | 5.2 与表 5.5 的主设定；避开 B = 1 的未解之谜 |
| 统计量 | {诚实 `bn_forge: off`, 伪造 `bn_forge: traj`} | traj = 投毒前对干净批前向累计的影子统计量（D-145，比 clean 更像良性端） |
| 防御 | 只打分：`defense.name: edge_ref, mode: observe`（已证与不设防逐位相同） | 同时拿到参照打分 mix_res |
| 记录 | `evaluation.update_geometry: true`（只读，F-084 已证不改训练） | 拿到 `norm_w` / `norm_s` / 余弦 |
| 种子 | 42–44 | |
| 其余 | d_base（60 云轮、R = 5、机构式划分、参与率 0.1） | |

= 2 × 3 = **6 run，2 个三跑包，约 9 GPU 小时**（按 BNFC 包墙钟估；`update_geometry` 与 `edge_ref` 开销 BNFC 已含）。

> 分散布点下没有受害边缘：`post_agg_eval` / `frozen_trigger` 照 MEDF 的做法关掉（`config_validate` 也要求）。

**有效性闸**（判定前先查）：
1. 诚实臂的 `[Checksum]` 逐轮 = `SNAP__distributed__s4x`（只读开关不改训练；工具 `harness/instrumentation_check.py`）。不等 → 停，先查原因。
2. 伪造臂有 `[BNForge] mode=traj`，`client_failures` 为空。
3. 诚实臂全体良性端 ASR 末 10 点 ≥ 0.5（攻击植入成功）。

**预注册判定 N-020**（写进 FINDINGS，用户确认后才交）：

| 量 | 定义 |
|---|---|
| AUROC_global(s) | 分数 s ∈ {norm_s, norm_w, mix_res} 的全局视角 AUROC，按 5.2 的口径：对比池 = 同一 20 有效轮窗口内随机抽的同样大小的上传，先标准化再算（复用 `harness/g1_scores.py` 的 `view_arrays` / `aurocs_from_arrays`）；全程 + 第 51–60 云轮两段 |
| ΔP | 全体良性端 ASR 末 10 点均值，伪造 − 诚实（同种子配对） |

| 标签 | 规则（三个种子都满足才贴） |
|---|---|
| `stats_forgeable` | 诚实臂 AUROC_global(norm_s) ≥ 0.7 **且** 伪造臂 ≤ 0.6 |
| `stats_robust` | 伪造臂 AUROC_global(norm_s) ≥ 0.7 |
| `inconclusive` | 其余 |
| `no_attack_cost` | ΔP ≥ −0.10 |
| `attack_cost` | ΔP < −0.10 |

只报告、不判定：mix_res 与 norm_w 的同样两段 AUROC；部署阈值 0.119039（main-t0 的阈值）下的漏网率；个性化精度差。
**预期**（不是规则）：`stats_forgeable` + `no_attack_cost`；`norm_w` 不受伪造影响（伪造只改统计量），所以论文可以说「剩下的信号只有权重范数，且边缘视角没有优势（5.2 原结论）」。

### A.4 可选：BNFS（B = 1 安慰剂，已写好，4.4 GPU 小时）

只为解释 BNFC 里受害边缘 +0.16–0.27。若导师不追问 B = 1 下的副作用，可以不交，论文对 BNFC 只报检测被绕过的那一半，并写一句「B = 1 下受害边缘 ASR 的变化在种子间不稳定、原因未定」。
**建议交**：便宜、代码与判定（`bnf_verdict.py placebo`，N-019）都已就绪，结果无论哪种都能写成一句话，命令见 `edge-native/current-focus.md`「〇·BNF」。

### A.5 代码

无新代码。要做的只有：
- 登记表加 BNFD 组；`registry.py --materialize`（**不带 `--group`**，CLAUDE.md 的警告）；
- `harness/bnf_verdict.py` 加一个子命令 `dispersed`（读两臂 metrics.json → 套 N-020）；守卫 `tests/test_bnf_verdict.py` 加合成数据覆盖每个标签 + 阈值反向锚点；
- `tests/test_edge_native_registry.py` 加一条：BNFD 两格与 `ERP main-t0-distributed` 只差 `bn_forge` / `update_geometry` / 两个评估开关 / 种子。

### A.6 论文改法

| 位置 | 现在 | 改成 |
|---|---|---|
| 4.3.1 D3 最后两句 + `\needsinput`（`04_methodology.tex` 第 168–177 行） | 「This last point is an inference from the code, and we did not test adaptive attackers.」+ 红框 | 「An attacker that forges these statistics removes this signal at no cost to the attack (\cref{sec:eval-adaptive}).」删红框。D3 从「推断」变成「实验支持」 |
| 5.2 末两段（`05_evaluation.tex` 第 340–343、378–380 行） | 「could possibly change them … we did not test」「which an adaptive attacker could forge」 | 指向新小节；措辞按 N-020 的标签 |
| **第 5 章新小节** `sec:eval-adaptive`（放在 5.3.3 检测类对照之后） | 无 | 一张表：{诚实, 伪造} × {norm_s, norm_w, mix_res 的 AUROC；全体良性端 ASR；精度}；一句 BNFC（集中、B = 1）作补充：mix_res 0.996 → 0.591、漏网率 0.681–0.950；B = 1 受害边缘那句按 BNFS 结果写或写成「原因未定」 |
| 3.3 威胁模型（`03_adversary.tex` 第 312–318 行） | 未定义的 `sec:adaptive` + 「a minimal adaptive adversary is run as a supplementary experiment」（错话） | 改成：主实验的攻击者是非自适应的；我们只测了一种自适应攻击者（伪造统计量），见新小节；针对共享块的自适应攻击者（梯度置零）没有测，见局限 |
| 第 6 章局限 / 未来工作（`drafts/ch6-draft.md`，tex 待重写） | 「adaptive attackers 未测」 | 改成「测了伪造统计量这一种；梯度置零那种没测」 |
| 表 4.x 防御总览、2.x 相关工作 | — | 不改 |

---

## 二、B：基线（第 89 页 5.4）

### B1 高参与率中位数：MEDH（替代 MEDF）

**为什么不能直接交已登记的 MEDF**：MEDF = 参与率 0.2 × **B = 1** × **只有分散** × **只有 s42**。表 5.5 的两行中位数是 **B = 0**、两种布点、三个种子。拿 MEDF 和它们放一张表，同时换了参与率和 B 两个变量，正是导师说的公平性问题；而且「受害边缘」「攻击者边缘」两列填不上。

**实验设计**：

| 因素 | 取值 |
|---|---|
| 参与率 | `federation.client_fraction: 0.2`（每台边缘每个边缘轮 5 个上传；配额轮转照旧） |
| 边缘共享块 | B = 0 |
| 布点 | 集中 [10,0,0,0]、分散 [3,3,2,2] |
| 防御 | {不设防, `defense.name: median, layers: [edge]`} |
| 种子 | 42–44 |
| 评估开关 | 集中：d_base 原样（`post_agg_eval` / `frozen_trigger` 开，灌入 / 洗掉分解能做）；分散：两者关 |
| 轮数 | 60 云轮（D-143） |

= 2 × 2 × 3 = **12 run**，按格子合包 4 个包。参与率翻倍 → 训练（约占墙钟 35%）约翻倍、评估不变 → 每 run 估 2.0 GPU 小时，合计约 **24 GPU 小时**。
**第一包先交一个（集中 × 不设防），看真实显存与墙钟**（客户端多了，主机内存可能也涨，F-060），再交其余三包。

**对照**：必须是同参与率的不设防格（不能拿参与率 0.1 的 SNAP 当对照）。参与率 0.1 的 MED 结果保留在表里作为「小样本」那一行，正好说明参与率的作用。

**预注册判定 N-021**（沿用 N-017 的结构与 `harness/medf_verdict.py` 的阈值，读第 51–60 云轮）：

| 量 | 定义 |
|---|---|
| ΔV（集中） | 受害边缘良性端 ASR：不设防 − 中位数 |
| ΔB0（集中） | 攻击者边缘良性端 ASR：不设防 − 中位数 |
| ΔP（分散） | 全体良性端 ASR：不设防 − 中位数 |
| 精度代价 | 个性化精度：不设防 − 中位数 |
| 标签 | 与全文防御目标一致：`meets_goal` = 降幅 ≥ 0.5 且精度代价 ≤ 0.02；`partial` = 降幅 ≥ 0.10；`no_effect` = 降幅 < 0.10；三个种子都满足才贴 |

**代码**：无新代码。登记表加 MEDH、MEDF 挂一个不会放行的 token（例如 `medf-superseded`，在 DECISIONS 里写清楚为什么）；`medf_verdict.py` 加 `--group MEDH` 两布点的读法；`test_edge_native_registry.py` 加 MEDH 与 SNAP / MED 只差哪几个键。

### B2 代表性分层防御：边缘层 FLTrust（FLT）

**选择理由**（需要你确认）：
1. **假设对得上**：威胁模型里边缘服务器可信、持有 500 张保密干净图（表 4.x）；FLTrust 要的正是一份服务器端干净根数据集，不需要新增假设。
2. **适合每次只有 2–3 个上传**：中位数、Multi-Krum、FLAME 都依赖「多数良性」或聚类，在 2–3 个输入上本身就不成立；FLTrust 对每个上传单独打信任分，不依赖多数。所以它可以直接在主协议（参与率 0.1）下跑，进表 5.5 不用换设定。
3. **类别不同**：现有基线是鲁棒统计（中位数）、检测（参照过滤、统计量聚类），FLTrust 是「用干净数据自举信任」一类，覆盖面更全。
4. 第 2 章已引用 FLTrust（`main.bib` 有），不用开新文献线。

**备选**：仓库已有的 Multi-Krum / Trimmed-mean 在参与率 0.2 下放边缘层（几乎零代码，可以和 MEDH 共用对照）。缺点：每次 5 个输入仍很少，和中位数是同一类。FLAME 有已知 bug（陷阱 #3），不建议。第 2 章里的分层专用防御（FLVaccin 等）没有可用的官方代码，复现成本高。

**算法（边缘层，每个边缘轮）**：

| 步骤 | FLTrust 原文 | 本仓库的做法 | 差异 | 怎么验证 |
|---|---|---|---|---|
| 服务器参照更新 g₀ | 服务器在根数据集上从当前全局模型训练，与客户端同样的 lr / 本地轮数 | 边缘服务器从本轮下发的边缘模型出发，在自己的 500 张干净图上按**良性客户端同样的流程**训练（FedRep：头 1 epoch → 主干 5 epoch，同 lr 日程、同批大小、同增强），g₀ = 训练后 − 训练前 | 原文无「私有头」。我们的边缘模型没有训练过的头，所以先训头再训主干，与新客户端第一次参与时相同 | 单元测试：g₀ 只依赖边缘模型与干净集；同输入两次逐位相同 |
| 只看哪些坐标 | 全部参数 | **只看主干的可训练权重**：去掉私有头（陷阱 #9：头进距离会主导结果）与 BN 滑动统计量（私有、上传但不下发） | 原文没有私有部分 | 测试：头随机发散、主干相同时信任分不变；统计量改变时信任分不变 |
| 信任分 | TSᵢ = ReLU(cos(gᵢ, g₀)) | 同 | 无 | 手算值测试 |
| 幅度归一 | gᵢ ← gᵢ · ‖g₀‖ / ‖gᵢ‖ | 同（只对主干可训练权重） | 无 | 手算值测试 |
| 聚合 | Σ TSᵢ·gᵢ / Σ TSᵢ，加到全局模型 | 主干可训练权重同原文；BN 统计量按同一组 TSᵢ 加权平均；私有头不聚合（与 FedRep 现状一致） | 统计量的处理是我们的选择 | 测试：TS 全相同时 = 不设防的聚合（反向锚点） |
| 全部 TS = 0 | 原文未定义 | 边缘模型本轮不变（同参照过滤的「全被剔」处理） | — | 测试 |
| 层 | 服务器 | `layers = {edge}`；云层不开 | — | `config_validate` |

**代码改动**（「开始改」之后，一个会话）：

| 文件 | 改动 |
|---|---|
| `fedavg/defense/fltrust_spec.py`（新，**不 import TF**） | 信任分、归一、加权聚合的纯 numpy 算术；索引划分复用 `utils/tier_split` / `get_base_head_indices` 与 `UpdateGeometry` 的 `stat_idx` |
| `fedavg/defense/fltrust.py`（新，TF） | `FLTrustDefense(BaseDefense)`：`set_edge` 注入边缘（同 `edge_ref`）；草稿模型第一次用到才 `clone_model` → **整段包 `random.getstate()/setstate()`**（F-078）；参照训练用专用 RNG 键（洗牌 / 增强），不碰全局随机数；`record_decision` 记接纳集合（TS > 0）；打 `[FLTrust] round | edge | ts=…/…/… | g0_norm | seconds` |
| `fedavg/defense/factory.py` | 登记 `fltrust` |
| `fedavg/config_validate.py` | 只对 hier_fedrep + 交错调度 + S3 划分 + 干净集 ≥ 1 + `layers == [edge]`；与 `edge_shared_blocks > 0` 暂不组合（先拒绝，避免类似加固那样只作用于上云段的静默问题） |
| `fedavg/main.py` | 开 fltrust 时挂干净集（同 `edge_ref` / `update_ck` 那一段） |
| `harness/collect_metrics.py` | 解析 `[FLTrust]` → `fltrust_scores` 紧凑表（schema 仍 16，只加字段） |
| 测试 | `tests/test_fltrust_spec.py`（本地：手算值、头 / 统计量无关、TS 全等 = 不设防、全零不变）；`tests/test_fltrust_tf.py`（TF：真跑一个小边缘、开 / 关 random 围栏的反向锚点、同输入逐位相同）；`test_defense_coverage.py` / `test_cloud_aggregate_default.py` 自动覆盖新防御（检查一遍） |

**实验设计**：

| 组 | 内容 | run | 机时（估） |
|---|---|---|---|
| FLTP（探路） | 集中 × s42 × 4 云轮 × {fltrust} ×2（同配置跑两次，`[Checksum]` 必须逐位相同） | 2 | 0.5 |
| FLT | 参与率 0.1 × B = 0 × {集中, 分散} × s42–44；对照 = SNAP 同布点同种子（已有） | 6 | 10–11（参照训练每个边缘轮约多 1 个客户端的训练量，墙钟估 +15%） |

FLTP 放行条件：两次 checksum 相同、无 Traceback、`[FLTrust]` 有输出、良性端信任分不全为 0。
**预注册判定 N-022**：与 N-021 同一套量与标签（ΔV、ΔB0、ΔP、精度代价；`meets_goal` / `partial` / `no_effect`），另只报告：攻击者与良性端信任分的 AUROC、每 10 云轮被置零（TS = 0）的比例。

### B3 不跑的：BadNets / Blended / DBA

登记表 ATKP / ATK 加 `atk-dropped`（DECISIONS 写「导师 12-07：较弱攻击不跑」）；5.4 红框删除；局限里一句：只评估了 Bad-PFL；固定触发器的攻击在部分共享的个性化方法下已知较弱（2.8 节 Qin 等），在本系统里没有重新验证。

### B4 论文改法

| 位置 | 改法 |
|---|---|
| 4.3.6 Baselines（`04_methodology.tex` 第 521–537 行） | 中位数一段删「did not run a version with more uploads」，改成「两种参与率：0.1（每次 2–3 个上传）与 0.2（每次 5 个）」；新增 FLTrust 一段（上表的算法，两三句 + 一个公式） |
| 表 4.x 防御总览（第 182–211 行） | 加两行：中位数（参与率 0.2）、FLTrust（edge, 用干净集；Hierarchical） |
| 表 4.x 实验设定 | 参与率一行注明「MEDH：0.2」 |
| 5.4（`05_evaluation.tex` 第 730–749 行） | 重写成三段：5.4.1 中位数两种参与率（同参与率对照）；5.4.2 FLTrust；删红框、删「not a fair test」那段（或改成「参与率 0.2 时 …」） |
| 5.5 表 5.5（第 776–795 行）与总览图 `fig6_9_comparison`（`harness/thesis_figures.py`） | 加「Median, edge, 20%」「FLTrust」两行；若中位数 0.2 需要它自己的不设防行，表加一行「No defense, 20%」或脚注 |
| 5.5 文字（第 752–770、818–826 行） | 「The medians have almost no effect」等句按新结果改；「No defense protects every group」一段把 FLTrust 放进去 |
| 第 1 章 1.5 / 局限 | BadNets 等的说法改成「不在本研究范围」 |
| `FIGURE-NOTES.md` | 总览图一节同步（守卫 `test_every_figure_has_a_notes_section`） |

---

## 三、C：平坦 vs 分层的配对实验

### C.1 现在混在一起的变量

| 变量 | 主设定（分层） | 统计量聚类 / 对抗训练的平坦设定（CCSF 系列） | 衰减实验的平坦对照（G8F） |
|---|---|---|---|
| 拓扑 | 4 边缘 × 25，R = 5 | 1 × 100 | 1 × 100 |
| BN 统计量 | 私有 | **共享** | 私有 |
| 模型 | ResNet-10 | **+ 私有投影网络** | ResNet-10 |
| 训练方法 / 超参 | FedRep 头 1 + 体 5 epoch，batch 32，lr 衰减 | **FedPer 式联合训练，2 epoch，batch 64，lr 常数** | 同主设定 |
| 划分 | 机构式、等大小（`designed`） | **逐类 Dirichlet 0.5、不等大小** | Dirichlet（与 G8 同） |
| 攻击者身份 | 每边缘内随机抽（`assign_malicious_by_edge`，按种子） | 另一套 | **另一套**（论文：只按种子配对） |
| 每轮选人 | 每边缘按配额抽 2–3 个（`edge_quota` + 每边缘自己的 RNG `[seed, edge_id]`） | 100 中抽 10 | 100 中抽 10 |

### C.2 配对设计：除拓扑外全部相同

| 保持一致 | 怎么做到 | 需要的代码 |
|---|---|---|
| 模型 | ResNet-10（`resnet10_torch`，无投影） | 无 |
| BN 策略 | 私有（P2 主设定） | 无 |
| 训练流程与预算 | FedRep、同超参、lr 按有效轮衰减（A08）、300 有效轮、同评估网格（每 5 有效轮） | 无 |
| 划分 | 平坦臂用**同一份**机构式划分：同种子下每个客户端编号拿到的样本索引逐个相同（4 份边缘干净集照样切出来，平坦臂不用，但保证客户端数据不变） | **要**：`designed` 现在要求 `n_edges == 4` |
| 攻击者身份 | 同种子下同一组客户端编号 | **要**：`by_edge` 布点按真实边缘解析 |
| 每轮参与者 | 平坦臂每个有效轮选出的 10 个客户端 = 分层臂同一有效轮 4 个边缘各自选出的并集（同配额、同 RNG） | **要** |
| 聚合 | 平坦：10 个上传按样本数加权平均（等大小 → 等权）；分层：边缘内平均，再按边缘总样本数（等）平均边缘 | 无。这一差别（两级平均，每边缘 2 或 3 个上传时单个客户端权重不同）**就是拓扑本身的一部分**，写进论文 |

**一个开关解决三处**：`federation.virtual_groups: 4`（缺省 None = 现有行为逐字节不变），只在 `n_edges == 1` 时允许：

| 处 | 现在 | 开了 `virtual_groups: G` 之后 |
|---|---|---|
| `data/designed_partition.py` | `n_edges != 4` 拒绝；按 `n_edges` 切客户端块与干净集 | 按 G 组算比例表、切块、切 G 份干净集；返回的客户端索引与 `n_edges = G` 时**逐个相同** |
| `main.py` 布点 | `block_assignment(clients, n_edges)` → `assign_malicious_by_edge` | 用 `block_assignment(clients, G)` 解析攻击者（`malicious_per_edge` 长度 = G）；真实边缘归属仍是 1 个 |
| `server/edge_server_base.select_clients` | `edge_quota(edge_id, …, n_edges)` + `self.rng` | 对 g = 0…G−1：`edge_quota(g, …, n_edges=G)`、RNG = `default_rng([seed, g])`、在第 g 块里抽；返回并集（按 g 顺序）。纯算术放进 `server/participation.py`（不 import TF） |
| 自描述 | — | `[设定17] virtual_groups=G` → `run.virtual_groups`（`status` 核对、`runs_table` 因素键） |
| `config_validate` | — | `virtual_groups` 只配 `n_edges == 1` + `designed` / `hdir` + `by_edge`；`malicious_per_edge` 长度 = G |

**测试**（L1 本地能跑）：
- `tests/test_virtual_groups.py`：同种子下 `n_edges=1, virtual_groups=4` 与 `n_edges=4` 的客户端索引、干净集索引、攻击者编号逐个相同；300 个有效轮的选人名单 = 4 边缘选人的并集（逐轮）；不开开关时现有配置 sha 与划分 index_sha 不变（反向锚点）。
- `test_designed_partition.py` / `test_participation_quota.py` 现有断言不动。

**评估**：平坦臂里没有「边缘」。逐客户端 ASR 本来就有（`[ClientEval]` → `client_final` 与逐轮表），**离线按客户端原组别分组**即可读出「原攻击者组」「原受害组」的良性端 ASR，零代码（写一个 `harness/matched_topology.py`）。

### C.3 实验组

| 臂 | 拓扑 | 来源 | run | 机时（估） |
|---|---|---|---|---|
| **H5** | 4 边缘，R = 5 | **复用 SNAP**（集中 / 分散 × s42–44）。SNAP 多开的快照、云聚合后评估、冻结触发器都是只读，不改训练；选人与划分本来就是基准 | 0 | 0 |
| **F**（MTF） | 1 服务器，每有效轮聚合一次，`virtual_groups: 4` | 新跑 | 6 | 9 |
| **H1**（MTH1，建议） | 4 边缘，R = 1（每个有效轮都上云） | 新跑；与 H5 只差 `edge_rounds` / `n_rounds`；与 F 只差「两级平均」 | 6 | 9 |

× {集中 [10,0,0,0], 分散 [3,3,2,2]} × s42–44。

H1 的作用：把「拓扑」拆成两半 —— **聚合频率**（H5 vs H1：云聚合每 5 轮一次 vs 每轮一次）与 **分组 / 两级平均**（H1 vs F）。若 H1 ≈ F，也说明 `virtual_groups` 的实现对齐了。

**有效性闸**：F 臂第 1 个有效轮的选人名单与 SNAP 同种子第 1 个边缘轮四个边缘的并集相同（日志 `[Select]` 或 `participation` 记录核对）；F 臂 `[Partition]` 的 `index_sha` 与 SNAP 同种子相同；攻击者编号相同（`[Backdoor] resolved`）。

**预注册判定 N-023**（读第 51–60 云轮 = 第 255–300 有效轮；同种子配对；门槛 0.10、三个种子都满足才贴）：

| 量 | 定义 |
|---|---|
| ΔV_topo（集中） | 原受害组良性端 ASR：H5 − F |
| ΔB0_topo（集中） | 原攻击者组良性端 ASR：H5 − F |
| ΔP_topo（分散） | 全体良性端 ASR：H5 − F |
| 只报告 | 精度差；T50（ASR 首次越过 0.5 的有效轮，`runs_table.grid_series`）；H1 臂把每个差拆成 (H5 − H1) + (H1 − F) |

| 标签 | 规则 |
|---|---|
| `topology_contains` | ΔV_topo ≤ −0.10（分层让受害组更低） |
| `topology_amplifies` | ΔV_topo ≥ +0.10 |
| `topology_neutral` | \|ΔV_topo\| < 0.10 |
| （分散布点同理，用 ΔP_topo） | |

**衰减实验**是否也做配对版：先不做。若 N-023 判 `neutral`，5.1.4「衰减不是分层特有」直接得到配对实验支持；若不是 neutral，再加 6 run（`attack_stop_round` 版）。

**统计量聚类（CCS 那组）**：它的方法本身依赖共享统计量，在配对设定（统计量私有）下不能原样跑，**不纳入配对**；论文里明确写成「检测对照的设定，只与自身对照比较」。

### C.4 论文改法

| 位置 | 改法 |
|---|---|
| 4.4 两种设定（`04_methodology.tex` 第 591–620 行） | 表改成三列：主设定 / **配对平坦**（只差拓扑）/ 检测对照用的平坦设定；正文：拓扑的作用只从配对组读；CCS 那组只和自己的对照比 |
| 4.3.6 Baselines 里「Flat setting」一段（第 527–529 行） | 改成分别说明两个平坦设定的用途 |
| 第 5 章新小节 `sec:topology`（建议放 5.1 末尾，「Effect of the Aggregation Topology」） | 表：H5 / H1 / F × {原受害组, 原攻击者组, 全体良性端} ASR + 精度 + T50；一段解释拆分 |
| 5.1.4 衰减（`05_evaluation.tex` 第 219–274 行） | 平坦比较那段加一句指向新小节；「攻击者编号不同」改写为已知的局限 |
| 5.3.3 统计量聚类（第 581–590 行） | 已有「not comparable with the main setting」，加一句指向 4.4 的三列表 |
| 第 1 章研究问题 / 第 6 章 | 凡比较平坦与分层的句子改成引用配对组 |

---

## 四、D：有效数字全文统一

**现状**（只数 0.xxx 形式，去掉注释）：第 4 章 2 位 54 处、3 位 19；第 5 章 2 位 164、3 位 209、4 位 7；附录以 3 位为主；同一个量正文 0.78、表里 0.781。

**建议规则**（需要你确认）：

| 量 | 规则 | 例 |
|---|---|---|
| [0, 1] 内的比率：ASR、精度、AUROC、精度降、漏网率、灌入 / 洗掉量 | 正文、表、图一律 **3 位小数** | 0.996、0.002、0.780 |
| 区间 | 两端同精度 | 0.510–0.620 |
| 事先定义的阈值 / 目标 | 按定义写，不补零 | 0.5、0.02、0.7、0.05 |
| 百分比 | 1 位小数 | 75.0%、6.3% |
| margin | 2 位小数 | −8.80、2.00 |
| GPU 小时、墙钟 | 1 位小数 | 3.7、0.2 |
| 显存 | 整数 GiB | 17 GiB |
| 计数、轮次 | 整数 | |

理由：精度代价 0.002 要和门槛 0.02 分开，必须 3 位；全部改 3 位比改百分比改动小。

**做法**：
1. `harness/thesis_numfmt.py`：扫 `latex/Sections/*.tex`（跳过注释、公式里的超参数如 `0.992^t`、文献年份），按上下文关键词（ASR / accuracy / AUROC / margin / GPU-hours …）归类，列出不符合规则的数字与行号；守卫 `tests/test_thesis_numfmt.py`（规则的真值表 + 一个固定的小 tex 夹具）。
2. **2 位改 3 位必须回判定 JSON / FACTCHECK 取数**，不能补 0；同时更新 `FACTCHECK.md` 对应条目。
3. 图：`harness/thesis_figures.py` 里图上标注的格式字符串统一（与图的格式批注一起改时再做也可以）。
4. 表：统一格式（可用 `siunitx` 的 `S` 列对齐小数点，看 KTH 模板是否已加载）。
5. 改完重新编译：`python3 harness/thesis_pdf.py build`，基线 0 errors；`harness/thesis_pdf.py diff` 出修订对照 PDF 给你看。

---

## 五、预注册与登记表的具体改动（「开始改」之后第一步）

| 文件 | 改动 |
|---|---|
| `experiments/defense/edge-native/FINDINGS.md` | N-020（BNFD）、N-021（MEDH）、N-022（FLT）、N-023（配对拓扑）；**用户确认后**才生效 |
| `experiments/defense/edge-native/DECISIONS.md` | D-149：导师意见与本计划；D-150：MEDF 被 MEDH 取代（B = 1 与表 5.5 不可比）；D-151：ATKP / ATK 挂起；D-152：FLTrust 的选择与实现取舍（统计量处理、全零信任）；D-153：`virtual_groups` 的语义 |
| `registry.yaml` | 新组 BNFD / MEDH / FLTP / FLT / MTF / MTH1；MEDF 挂 `medf-superseded`；ATKP / ATK 挂 `atk-dropped`；`available` 加各组 token |
| `INDEX.tsv` / 配置 | `python3 harness/registry.py experiments/defense/edge-native/registry.yaml --materialize`（**不带 `--group`**） |
| 判定脚本 | `bnf_verdict.py dispersed`、`medf_verdict.py --group MEDH`、`harness/fltrust_verdict.py`、`harness/matched_topology.py`；每个先 commit 再交 run（写于数据之前） |
| `current-focus.md`（edge-native 与 thesis） | 最上一节换成本计划的状态表与集群命令 |
| `EXPERIMENT-REQUESTS.md` | A1 标「导师：不跑」；A3 标「被 MEDH 取代」；新增 BNFD / FLT / MTF 三行 |

---

## 六、风险与应对

| 风险 | 应对 |
|---|---|
| 参与率 0.2 显存 / 主机内存超出（每 run 客户端多一倍） | MEDH 第一包单独交；按真实峰值定 K（`PROBE_K=2`） |
| FLTrust 在 FedRep 下效果很差（例如良性端信任分普遍为 0：头没训好时 g₀ 方向不稳） | 探路包读良性端 TS 分布；若普遍 ≤ 0，先离线在 SNAP 快照上复算再决定（不硬交全量）。结果差也是结果，论文照写 |
| 配对平坦臂与 SNAP 选人名单对不上 | 本地 L1 测试先逐轮核 300 个有效轮；集群上用有效性闸再核一次 |
| BNFD 诚实臂与 SNAP 不逐位相同 | 停，先查（只读开关的不改训练性质在 F-084 / G1R5 上已证，但 edge_ref observe + update_geometry 同开在分散布点没直接证过） |
| 集群登不上（12-07 已发生） | 代码与论文部分不依赖集群；判定脚本可以先用合成数据测好 |
| 结果与预期相反 | 每个标签都事先写好了论文怎么写（上面各节「论文改法」）；不改判定规则 |

---

## 七、需要你拍板的事

1. **代表性防御**：边缘层 FLTrust（建议）还是现成的 Multi-Krum / Trimmed-mean？
2. **中位数**：MEDH 全量（两种布点，24 GPU 小时）还是只做集中（约 12）？
3. **配对组**：加不加 H1 臂（多 9 GPU 小时，能把「聚合频率」和「分组」分开，也是实现对齐的检查）？
4. **BNFS**：交不交（4.4 GPU 小时，只解释 B = 1 的副作用）？
5. **有效数字规则**：上表（[0, 1] 内一律 3 位）可以吗？
6. **N-020 … N-023 的门槛**：沿用全文的 0.10 / 0.5 / 0.02、三个种子都满足 —— 可以吗？
7. 拍板后说「开始改」：我按第五节先写预注册与登记，再写代码（FLTrust、`virtual_groups`，各带测试与 L1），最后改论文。
   注意：这个会话目前不能推送到 GitHub（推送权限申请被拒），提交只在本地；需要你允许推送，或之后在别的会话里推。
