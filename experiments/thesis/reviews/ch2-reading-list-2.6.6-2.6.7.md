# 2.6.6（批归一化）与 2.6.7（对抗样本）要作者发的文献清单

2026-12-04 学术检索结果（WebSearch 标准模式；只核到书目信息与摘要级内容，**没有读全文**）。优先级：A = 没有它写不了；B = 有它更稳；C = 可不发。

| # | 文献 | 书目（检索核到的） | 用在哪一句 | 优先级 | 仓库现状 |
|---|---|---|---|---|---|
| 1 | Ioffe & Szegedy, *Batch Normalization*, ICML 2015 | PMLR 37:448–456；arXiv:1502.03167 | 2.6.6 开头：训练模式用当前批的均值方差、推理模式用运行统计量；γ β 可训练、运行统计量不是 | A | `main.bib` 没有 |
| 2 | Hsieh et al., *The Non-IID Data Quagmire of Decentralized Machine Learning*, ICML 2020 | arXiv:1910.00189 | 2.6.6：标签偏斜下各分区的批统计量差异大，BN 受损（检索摘要级：「各分区的批统计量差异显著」） | A | 没有 |
| 3 | BNGuard：Xu, Zhang, Hu, *On the Out-of-Distribution Backdoor Attack for FL* | arXiv:2509.13219（MobiHoc 2025，会议信息待核） | 2.6.6：服务器检查每个本地模型的 BN 运行统计量（摘要级：只用第一个 BN 层的运行统计量效果最好） | A | bib 有（`xu2025bnguard`）；`LITERATURE.md` 写「其余待核实」 |
| 4 | CCS：Cui et al., ICASSP 2026, pp.1061–1065 | DOI 10.1109/ICASSP55912.2026.11462193 | 2.6.6 / 2.6.7：对抗训练 + BN 统计量聚类 | A | bib 有但**作者名只有姓**（`Cui and Wang and Chen and Wang and Fu`）；`edge-native/LITERATURE.md` 2.2 有读原文 PDF 的摘录；发 PDF 可补全名字并逐句核 |
| 5 | Szegedy et al., *Intriguing properties of neural networks*, ICLR 2014 | arXiv:1312.6199（**检索没返回原文，书目来自记忆，要核**） | 2.6.7：对抗样本的定义（小扰动使分类出错） | A | 没有 |
| 6 | Goodfellow, Shlens, Szegedy, *Explaining and Harnessing Adversarial Examples*, ICLR 2015 | arXiv:1412.6572 | 2.6.7：线性解释；FGSM（一步） | A | 没有 |
| 7 | Madry et al., *Towards Deep Learning Models Resistant to Adversarial Attacks*, ICLR 2018 | （bib 有 `madry2018towards`） | 2.6.7：PGD 与对抗训练的 min-max 形式 | A | bib 有，仓库没有原文 |
| 8 | Wang et al., *Neural Cleanse*, IEEE S&P 2019, pp.707–723 | 检索核到作者与页码 | 2.6.7：「触发器可看作朝目标类的（近似最小）扰动」——提纲里这句需要出处 | A | 没有 |
| 9 | SAU：Wei et al., NeurIPS 2023 | bib 有（`wei2023sau`） | 2.6.7：共享对抗样本遗忘后门 | B（已有读全文摘录，`edge-native/LITERATURE.md`；不发也行） | bib 有 |
| 10 | I-BAU：Zeng et al., *Adversarial Unlearning of Backdoors via Implicit Hypergradient*, ICLR 2022 | arXiv:2110.03735 | 2.6.7：对抗遗忘的 minimax 形式；SAU 的前身 | B | 没有 |
| 11 | Weng, Lee, Wu, *On the Trade-off between Adversarial and Backdoor Robustness*, NeurIPS 2020 | 一作是 **Weng**（我第一次检索写成 Pang 是错的） | 2.6.7：提高对抗鲁棒性反而让后门更易植入（摘要级）——对「用对抗训练防后门」是必须交代的反方证据 | B | 没有 |
| 12 | Zizzo et al., *FAT: Federated Adversarial Training*, NeurIPS 2020 workshop SpicyFL | arXiv:2012.01791 | 2.6.7：联邦里做对抗训练不稳定（摘要级） | C | 没有 |
| 13 | Chen et al., *CalFAT*, NeurIPS 2022 | arXiv:2205.14926 | 2.6.7：标签偏斜下联邦对抗训练不稳（摘要级） | C | 没有 |
| 14 | TRADES：Zhang et al., ICML 2019 | bib 有（`zhang2019trades`） | 2.6.7：对抗训练的一个变体（仓库的 hardening 用了它） | C | bib 有 |
| 15 | Li et al., FedBN, ICLR 2021 | bib 有 | 核对 2.3 里已写的 FedBN 描述 | C（已写进 2.3，建议核一次） | bib 有 |

检索没做到的：Szegedy 2014 原文页面没返回；Hsieh 2020 的具体数字没取；没有查到「BN 统计量 + 个性化联邦学习的后门检测」的更多工作（BNGuard 的评估看起来是非个性化联邦学习）。

## 收到与核对（第 1 批，2026-12-04，作者上传 5 个文件）

| 文件 | 实际是什么 | 状态 |
|---|---|---|
| Intriguing properties of neural networks | Szegedy 等，arXiv:1312.6199v4（ICLR 2014），7 位作者：Szegedy、Zaremba、Sutskever、Bruna、Erhan、Goodfellow、Fergus | ✔ 全文 10 页已读 |
| Explaining and Harnessing Adversarial Examples | Goodfellow、Shlens、Szegedy，ICLR 2015（arXiv:1412.6572v3） | ✔ 全文 11 页已读 |
| Neural Cleanse | Wang 等，IEEE S&P 2019，pp.707–723 | 已读第 1–8 页（后门定义、与对抗攻击的区别、触发器逆向公式、检测）；第 9–17 页（缓解：过滤器 / 剪枝 / 遗忘）未读，需要时再读 |
| `PGD.pdf` | ⚠ **不是 Madry 等 2018**。实际是 Ilyas、Engstrom、Mądry，*Prior Convictions: Black-Box Adversarial Attacks with Bandits and Priors*，ICLR 2019（arXiv:1807.07978）——黑盒攻击论文，只在 2.1 节顺带写了 PGD 的更新式 | ✘ 不能当 PGD 与对抗训练的出处；已读第 1–7 页 |
| `BNGuard.pdf` | ⚠ **不是联邦学习的 BNGuard**。实际是 Qian、Xing、Wu，*BN-Guard: Batch-Normalization-Guided Activation Bounding for Reliable CNN Inference*，ICIC 2026，LNCS 16650 pp.157–168——防**硬件软错误**（比特翻转）的推理时容错方法，与后门 / 联邦学习无关 | ✘ 不能引；联邦学习的 BNGuard 是 Xu、Zhang、Hu，arXiv:2509.13219 |

仍要的：Madry 等 2018（arXiv:1706.06083）、BNGuard 的联邦学习版（arXiv:2509.13219）、Ioffe & Szegedy、Hsieh 等、CCS；B 类按需。

核到的、写 2.6.7 时要用的几点（均已对原文）：
- Szegedy 2014 §4.1：对抗样本 = 解 min‖r‖₂ s.t. f(x+r)=l, x+r∈[0,1]^m（目标标签 l；用盒约束 L-BFGS 近似）；§4.2：同一对抗样本常被不同结构 / 不同训练子集的模型同样误分类。
- Goodfellow 2015 §3–4：线性解释；FGSM η = ε·sign(∇ₓJ(θ,x,y))，‖η‖∞ < ε；§6：对抗训练目标 J̃ = αJ(θ,x,y) + (1−α)J(θ,x+ε·sign(∇ₓJ),y)，α = 0.5。
- Neural Cleanse §II：**后门攻击不同于对抗攻击**——对抗攻击是针对单张图的修改，同一个后门触发器却能让不同标签的任意样本都被判为目标类；后门要注入模型，对抗攻击不必改模型。§III–IV：触发器像「捷径」；翻转所有输入到目标类所需的最小扰动不大于触发器大小；逆向优化式 x′ = (1−m)·x + m·Δ，min ℓ(y_t, f(A(x,m,Δ))) + λ‖m‖₁；MAD 异常指数 > 2 判为被感染。
- ⚠ 因此提纲里「后门触发器可看作朝目标类的定向扰动」**不能不加限定地写**：只能写成「触发器的作用像一个对所有输入通用的、朝目标类的扰动，但与对抗样本不同，它是通过训练嵌进模型的」。

## 收到与核对（第 2 批，2026-12-04，作者上传 5 个文件）

| 文件 | 实际是什么 | 状态 |
|---|---|---|
| `TheNon-IIDDataQuagmire.pdf` | Hsieh、Phanishayee、Mutlu、Gibbons，*The Non-IID Data Quagmire of Decentralized Machine Learning*，ICML 2020（PMLR 119） | ✔ 对；已读第 1–8 页（正文、实验、BN 一节、GroupNorm、SkewScout），第 9–12 页是参考文献 |
| `BatchNormalization.pdf` | Ioffe & Szegedy，*Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift*，ICML 2015（PMLR 37） | ✔ 对；已读第 1–5 页（算法 1、算法 2、卷积层），之后是实验 |
| CCS | Cui、Wang、Chen、Wang、Fu（南京信息工程大学），*Turning Data Heterogeneity into a Backdoor Shield for Personalized Federated Learning*，ICASSP 2026，pp.1061–1065，DOI 10.1109/ICASSP55912.2026.11462193 | ✔ 对；全文 5 页已读 |
| `3fecb6aa-BNGuard.pdf` | Xu、Zhang、Hu，*On the Out-of-Distribution Backdoor Attack for Federated Learning*，MobiHoc '25，pp.181–190，DOI 10.1145/3704413.3764465。BNGuard 是**这篇论文里**针对其攻击 SoDa 提出的防御（所以 arXiv:2509.13219 的标题是攻击的名字） | ✔ 对；全文 10 页已读 |
| `bbc451af-PGD.pdf` | Madry、Makelov、Schmidt、Tsipras、Vladu，*Towards Deep Learning Models Resistant to Adversarial Attacks*，arXiv:1706.06083v4（ICLR 2018） | ✔ 对；已读第 1–7 页（min-max 形式、FGSM / PGD、损失地形），第 8–28 页（实验、附录）未读 |

第 1 批里传错的两个文件（`PGD.pdf` = Ilyas 等；`BNGuard.pdf` = 硬件 BN-Guard）这一批已用对的替换，**可以不再找**。

### 核到的、写 2.6.6 / 2.6.7 时要用的几点（均已对原文）

**Ioffe & Szegedy 2015（2.6.6 背景）**
- 算法 1：对一个 mini-batch ℬ = {x₁…ₘ}，μ_ℬ = (1/m)Σxᵢ，σ²_ℬ = (1/m)Σ(xᵢ−μ_ℬ)²，x̂ᵢ = (xᵢ−μ_ℬ)/√(σ²_ℬ+ε)，yᵢ = γx̂ᵢ + β；γ、β 是学出来的缩放与平移。ε 是为数值稳定加的常数。
- 训练时用 mini-batch 统计量；训练完后推理用**总体**统计量（不用 mini-batch）：x̂ = (x−E[x])/√(Var[x]+ε)，Var[x] = m/(m−1)·E_ℬ[σ²_ℬ]（无偏估计）；文中说「用滑动平均也可以」。推理时归一化是一个线性变换。
- 卷积层：在 mini-batch 的所有位置上**联合**归一化，每个特征图一对 γ、β（有效 batch 大小 m′ = m·p·q）。
- 论文自述的动机是「减少内部协变量偏移」；本文只引它的**机制**，不引这个解释。

**Hsieh 等 2020（2.6.6：非 IID 下的 BN）**
- 场景是「去中心化学习」，联邦平均只是三个算法之一；非 IID = **标签分布偏斜**，P_{P_i}(y) ≠ P_{P_j}(y)（§2.1–2.2）。**不能写成「联邦学习里 BN 有问题」，要写「在标签偏斜的数据划分下」。**
- §5.1：BN 训练时用 mini-batch 的 μ_ℬ、σ_ℬ，验证时用估计出的全局 μ、σ；两者差得多时精度就低。非 IID 下每个数据分区的 μ_ℬ、σ_ℬ 各不相同。这个问题「与通信量无关」：即使每步全量同步（BSP），带 BN 的网络在非 IID 下也掉精度。
- 图 4：BN-LeNet 第一层，每个通道的 μ_ℬ 偏离度（两个分区间，用 ‖μ_{P₀} − μ_{P₁}‖ / ‖AVG(μ_{P₀}, μ_{P₁})‖）——**非 IID 下 6%–61%，IID 下 1%–5%**（CIFAR-10，K = 5 个分区，每个分区两类）。
- §5.2：换成 GroupNorm（分组大小 2）后，BSP 的非 IID 精度 79.2%，与 IID 相同；GroupNorm 下 Gaia / FederatedAveraging / DeepGradientCompression 仍分别掉 14.4% / 8.9% / 8.7%（但比 BN 少）。
- 局限（写时要说）：这是 2020 年论文，评估的是精度损失，**与后门无关**；「根本原因」是作者的解释，附有图 4 的数据支持（只给了 μ_ℬ，σ_ℬ 说「趋势相同，未展示」）。

**BNGuard（Xu、Zhang、Hu，MobiHoc 2025）——2.6.6 + 2.6.3 的对照**
- 威胁：攻击者用 OOD 数据（如拿 MNIST 当 CIFAR-10 联邦的毒样本与触发器）；SoDa 再加幅度与方向的正则，让恶意模型贴近良性参考模型，绕过 Krum / FLAME 等 8 种防御（表 1）。
- 动机观察：OOD 数据使恶意模型的 BN 运行统计量显著偏离良性模型（图 3：CIFAR-10 / CIFAR-100 上第一层 BN 统计量的前两个主成分里恶意与良性分成两簇）。
- 算法 1：服务器把每个上传还原成 θᵢ = θᵗ + Δᵢ；取**第一个** BN 层的运行均值 μʳ、运行方差 σʳ（各 C 维）；再算 4 个跨通道统计量（μʳ 的均值与方差，σʳ 的均值与方差），每个客户端得到 4 维特征；**KMeans（k = 2）**；取较大的一簇为良性（因为假设恶意端数 f < ⌊n/2⌋）；簇内 Δ 取平均。
- 为什么只用第一层：作者的理论解释是「第一层的输入最接近原始输入」，**消融（表 6）**里第一层 TPR 99.23% / FPR 1.50%，中间层与最后一层的 FPR 为 51.58% / 54.92%，所有层合起来 53.25%。
- 非 IID：Dirichlet α = 0.7 / 0.3 / 0.1 都测了（表 4，BNGuard 在 CIFAR-10 上平均 ASR 7.79%，CIFAR-100 上 0.04%）；作者的解释是「其他方法用的度量被非 IID 带来的方差淹没」。这只是作者对自己结果的解释，我没有独立证据。
- **范围**：评估的是**非个性化**联邦学习（FedAvg 聚合，一个全局模型），防的是 **OOD 毒样本**型攻击；论文没有评估触发器型后门（BadNets 之类）或个性化联邦学习。**不能写成「BNGuard 能防 Bad-PFL」**。
- 表 10：单次检测 0.3 秒（CIFAR-10），与 FLAME 相当。
- bib：`xu2025bnguard` 现在是 arXiv 条目；对应的正式版本是 MobiHoc 2025（pp.181–190，DOI 10.1145/3704413.3764465），写 2.6.6 时改成 `@inproceedings`。

**CCS（Cui 等，ICASSP 2026）——2.6.6 + 2.6.7**
- 设定：**个性化联邦学习的部分模型共享**（全局特征编码器 θ_g 上传聚合，个性化分类器 h_i 私有，式 2）；100 个客户端，10% 恶意，Dirichlet α = 0.5；每轮抽 10%；本地 SGD，lr 0.1，batch 64。
- 客户端：对每个客户端的私有数据做**本地对抗训练**（对抗样本由补丁式扰动初始化后用最大间隔目标精修，式 4），外加私有的投影网络；损失 L = L_CE + β·L_KL + γ·L_MMD（β = γ = 0.01；式 5–7）。目的：让本地决策边界贴合本地数据流形、偏离中毒全局模型的脆弱边界。
- 服务器：用 **HDBSCAN** 聚类「客户端向量」v_c，v_c 由每个客户端上传的编码器里**各 BN 层**的 running_mean / running_variance 构造；剔除恶意簇后做标准 FedAvg（式 8）。论文称「统计量直接由数据批次算出，不受梯度操纵影响」，并自称是第一个用这类向量做 PFL 防御的框架（**是作者自己的说法**）。
- 引言里的一句话，对 2.6.3 / 后文「异质性决定前提」直接可用：「客户端间的参数发散违反了**良性更新紧凑成簇**这一关键假设，削弱了服务器端防御区分恶意偏差与非 IID 带来的良性变化的能力」（原文 Introduction 第 2 段）。
- 另一句：直接套用集中式事后对抗净化在 PFL 里不可行，因为非 IID 下缺少后门目标类的客户端无法被净化（原文 Introduction）。
- 与 BNGuard 的区别（对照写进 2.6.6）：BNGuard = 第一层 BN、4 维特征、KMeans（k = 2）、非个性化、防 OOD 型攻击；CCS = 全部 BN 层、HDBSCAN、个性化、配合客户端对抗训练、防 PFedBA / Bad-PFL 等。
- ⚠ bib：`cui2026ccs` 的作者现在只有姓，要改成 Cui, Qi and Wang, Xuebo and Chen, Xianyi and Wang, Qianqian and Fu, Zhangjie。
- ⚠ 论文表 1 里 CCS 对 Bad-PFL 的数字是论文自己的实验；**本文的复现结果（仓库里 CCS 线）与论文不同**（见 `edge-native/FINDINGS.md` F-113 … F-121），写的时候要分清「论文报告」与「本文复现」。

**Madry 等 2018（2.6.7）**
- 记号：数据分布 𝒟，样本 x ∈ ℝᵈ，标签 y ∈ [k]，损失 L(θ, x, y)，参数 θ ∈ ℝᵖ；允许的扰动集合 𝒮 ⊆ ℝᵈ（本文取 ℓ∞ 球）。
- 式 (2.1)：min_θ ρ(θ)，ρ(θ) = E_{(x,y)∼𝒟}[ max_{δ∈𝒮} L(θ, x+δ, y) ]。内层最大化 = 攻击，外层最小化 = 对抗训练。
- FGSM：x + ε·sgn(∇ₓL(θ,x,y))，是内层最大化的一步近似；PGD：x^{t+1} = Π_{x+𝒮}(xᵗ + α·sgn(∇ₓL(θ,xᵗ,y)))，是多步版本（Π 是投影回 x+𝒮）。**注意 α 在这里是 PGD 步长**（NOTATION 里 α 的冲突之一）。
- §3：从许多随机起点（在 ℓ∞ 球里均匀取）重复 PGD，所得局部极大值的损失值集中（10⁵ 次重启）；据此作者**推测**「PGD 是一阶对手里最强的」，并称之为 universal first-order adversary——这是推测，论文自己说「不排除存在孤立的更大极大值」。
- 局部极大值还有一个发现：对抗训练后的网络上损失显著更小（图 2）。
- 第 8–28 页未读（容量实验、MNIST / CIFAR-10 的具体鲁棒精度）；2.6.7 不需要这部分，需要时再读。

### 还差什么
- 已齐：Szegedy 2014、Goodfellow 2015、Madry 2018、Neural Cleanse（读到第 8 页）、Ioffe & Szegedy、Hsieh、CCS、BNGuard。
- B 类仍可再发（不发则 2.6.7 里只写摘要级并明说）：I-BAU（Zeng 2022）、Weng 等 2020（对抗与后门鲁棒性的权衡）；SAU 仓库里已读全文，不必发。
- C 类（FAT / CalFAT / TRADES / FedBN）按需。
