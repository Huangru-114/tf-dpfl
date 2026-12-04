import sys; sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
cards = []

cards.append(card("A", "怎么看这一页（先看这一条）", "2.6.6 批归一化 + 2.6.7 对抗样本 审读稿",
 "这是 <b>2.6 防御</b> 的最后两小节：<b>2.6.6 批归一化及其统计量</b>、<b>2.6.7 对抗样本与对抗训练</b>。这两节在现稿里<b>没有对应文字</b>（旧 2.4 已撤），所以每张卡左边两栏写「没有现稿」，<b>右边「建议的改写」才是要审的新文字</b>（英文 + 中文全译）。\n材料只来自你上传的 8 篇论文（Ioffe & Szegedy、Hsieh 等、BNGuard、CCS、Szegedy 2014、Goodfellow 2015、Madry 2018、Neural Cleanse）。每个事实在「审稿意见」里标了出处页；<b>没读过原文的内容（SAU 的细节、Weng 等）单独标出</b>。\n结构：2.6.6 三张卡（P1 BN 怎么工作、P2 非独立同分布下的 BN、P3 两个用 BN 统计量的防御）；2.6.7 三张卡（P4 对抗样本与 FGSM / PGD、P5 对抗训练与「后门 ≠ 对抗样本」、P6 防御怎么用对抗样本）；P7 是一张对照表（问题 3）。式号 2.14–2.17、表 2.5 是预估，编译后以 PDF 为准。\n你上一轮的要求我照办：<b>不写没有出处的一般性断言，不用没有人用过的词</b>（所以没有用上一轮删掉的那个词；也不说「统计量检测是新的 / 不是新的」之外的评价）。符号：BN 的数值稳定常数写 ε<sub>BN</sub>、PGD 步长写 η<sub>PGD</sub>（按 NOTATION 第 8 行与 <code>s25a1-Q1</code>）；扰动写 <i>r</i>（见 P4）。",
 "（本条无英文。）",
 [("M", "SAU 的描述我这次没有重读原文", "P6 里 SAU 一句来自仓库笔记（<code>edge-native/LITERATURE.md</code>，写笔记时读过全文）与仓库里对它的重新实现（<code>fedavg/hardening/core.py</code> 的文档字符串：「在被净化的模型与冻结参照模型上同时找共享对抗样本」）。原文不在本容器里。所以那一句我只写了这两处都支持的最小内容。", "你若发 SAU 原文，我核对后可以加细节（5% 干净数据、ℓ∞ ≤ 0.2 的 5 步 PGD、触发器超出扰动集时失效）；不发就保持现在这句。"),
  ("M", "Neural Cleanse 我只读了第 1–8 页", "后门定义、与对抗攻击的区别、触发器逆向与 MAD 检测都在这 8 页里；第 9–17 页（缓解）本节没有用。", ""),
  ("C", "两个悬着的 TODO 等这一页定了再补", "2.6 开头那段要加一句「接下来两小节介绍 BN 统计量与对抗样本」；2.3 的 FedBN 段要加指向 2.6.6 的 \\cref。这两处我定稿时一起补。", "")]))

# ---------------- P1 ----------------
P1_EN = ("2.6.6 Batch Normalization and Its Statistics\n"
"This subsection introduces batch normalization (BN), because FedBN (Section 2.3) and two defenses presented below act on its statistics. We first explain how a BN layer works and what it stores, then what happens to these statistics under non-IID data, and finally how two defenses use them to detect malicious clients.\n"
"A BN layer rescales the features that enter it so that they have a fixed mean and variance, which speeds up training [ioffe2015batch]. Take one feature, for example one channel of a convolutional layer, and let x<sub>1</sub>, …, x<sub>m</sub> be its values over the m samples of a mini-batch ℬ. During training, the layer computes\n"
"μ<sub>ℬ</sub> = (1/m) Σ<sub>i</sub> x<sub>i</sub>,  σ²<sub>ℬ</sub> = (1/m) Σ<sub>i</sub> (x<sub>i</sub> − μ<sub>ℬ</sub>)²,  x̂<sub>i</sub> = (x<sub>i</sub> − μ<sub>ℬ</sub>) / √(σ²<sub>ℬ</sub> + ε<sub>BN</sub>),  y<sub>i</sub> = γ x̂<sub>i</sub> + β.   (2.14)\n"
"Here, μ<sub>ℬ</sub> and σ²<sub>ℬ</sub> are the mean and the variance of the feature over the mini-batch, ε<sub>BN</sub> is a small constant that avoids a division by zero, and x̂<sub>i</sub> is the normalized value, which has mean 0 and variance 1 over the mini-batch. The scale γ and the shift β are parameters that the layer learns, and they allow it to undo the normalization if that is best for the task. In a convolutional layer, the mean and the variance of a channel are computed over all samples of the mini-batch and all spatial positions, and each channel has its own γ and β [ioffe2015batch].\n"
"At inference time, the output for a sample should depend on that sample only and not on the other samples of a mini-batch. The layer therefore replaces μ<sub>ℬ</sub> and σ²<sub>ℬ</sub> by estimates of the mean and the variance over the training data [ioffe2015batch]. The original paper obtains these estimates by averaging over training mini-batches and notes that moving averages can be used instead. We call them the running statistics of the layer. A BN layer thus holds two kinds of values. The parameters γ and β are updated by gradient descent like all other weights. The running statistics are not; they are computed from the features that the data produce, and they summarize the first and the second moment of these features at this layer.")
P1_ZH = ("2.6.6 批归一化及其统计量\n"
"本小节介绍批归一化（BN），因为 FedBN（2.3 节）和下面介绍的两种防御都作用在它的统计量上。我们先解释 BN 层如何工作、存了什么，再讲这些统计量在非独立同分布数据下会发生什么，最后讲两种防御如何用它们检测恶意客户端。\n"
"BN 层对流入它的特征重新缩放，使它们具有固定的均值和方差，这会加快训练 [ioffe2015batch]。取一个特征，例如卷积层的一个通道，设 x<sub>1</sub>, …, x<sub>m</sub> 是它在一个 mini-batch ℬ 的 m 个样本上的取值。训练时，该层计算\n"
"μ<sub>ℬ</sub> = (1/m) Σ<sub>i</sub> x<sub>i</sub>，σ²<sub>ℬ</sub> = (1/m) Σ<sub>i</sub> (x<sub>i</sub> − μ<sub>ℬ</sub>)²，x̂<sub>i</sub> = (x<sub>i</sub> − μ<sub>ℬ</sub>) / √(σ²<sub>ℬ</sub> + ε<sub>BN</sub>)，y<sub>i</sub> = γ x̂<sub>i</sub> + β。  （2.14）\n"
"这里，μ<sub>ℬ</sub> 和 σ²<sub>ℬ</sub> 是该特征在 mini-batch 上的均值和方差，ε<sub>BN</sub> 是避免除以零的小常数，x̂<sub>i</sub> 是归一化后的值，它在 mini-batch 上均值为 0、方差为 1。缩放 γ 和平移 β 是该层学习的参数，它们使该层在对任务最有利时可以撤销归一化。在卷积层里，一个通道的均值和方差是在 mini-batch 的所有样本和所有空间位置上计算的，每个通道有自己的 γ 和 β [ioffe2015batch]。\n"
"推理时，一个样本的输出应当只取决于该样本，而不取决于 mini-batch 里的其他样本。因此该层用对训练数据的均值和方差的估计来代替 μ<sub>ℬ</sub> 和 σ²<sub>ℬ</sub> [ioffe2015batch]。原论文通过对训练 mini-batch 取平均得到这些估计，并指出也可以改用滑动平均。我们把它们称为该层的运行统计量。BN 层因此持有两种值。参数 γ 和 β 像其他所有权重一样由梯度下降更新。运行统计量不是；它们由数据产生的特征算出，概括了这些特征在这一层的一阶矩和二阶矩。")
P1_RV = [
 ("ok", "公式与描述已对原文（Ioffe & Szegedy 2015，PDF 第 3–5 页）", "算法 1（第 4 页）：μ_ℬ、σ²_ℬ、x̂ᵢ = (xᵢ − μ_ℬ)/√(σ²_ℬ + ε)、yᵢ = γx̂ᵢ + β，ε 是为数值稳定加的常数。§3.1（第 4 页右栏）：推理时用总体统计量（无偏方差估计 m/(m−1)·E_ℬ[σ²_ℬ]），「用滑动平均也可以」。§3.2（第 5 页）：卷积层在 mini-batch 的所有位置上联合归一化，每个特征图一对 γ、β。", ""),
 ("M", "「这会加快训练」只对应原文摘要的一半", "原论文摘要说「允许使用大得多的学习率、对初始化不那么敏感」，并「用少 14 倍的训练步数达到同样精度」。我只写了「加快训练」，没有引数字，也没有引它自己的解释（「减少内部协变量偏移」）——后者我没打算在本文里背书。", "若想更保守，可把这半句删掉，只写「BN 层对流入它的特征重新缩放，使它们具有固定的均值和方差」。"),
 ("S", "符号", "ε<sub>BN</sub> 按 NOTATION 第 8 行（PGD 的 ε 留给扰动上界）。γ、β 在第 2 章其他地方没有用过，不冲突；它们与 Blended 的混合比例 α 不同字母。BN 首次出现在 2.3 的 FedBN 段（已用 \\gls{BN}），这里直接用缩写。", ""),
 ("C", "「运行统计量不由梯度下降更新」是我从算法推出来的", "算法里它们是在前向计算里由数据算出的，不进反向传播；这与 CCS 论文对它们的说法一致（P3）。我没有找到原文里把这句话说出来的地方，所以这一句是推论，不是引文。", "你若要保守，可改成「在训练里由数据算出，而不是由梯度更新」，意思相同、更贴近算法。")]
cards.append(card("P1", "2.6.6 开头 + BN 层如何工作", "（现稿没有；旧 2.4 已撤）",
 "（现稿没有这一小节。）\n本卡右栏与下面的改写是新写的。",
 "(No current text; new subsection.)", P1_RV, P1_EN, P1_ZH))

# ---------------- P2 ----------------
P2_EN = ("Under non-IID data, these statistics differ between clients, and this has a consequence for accuracy. Hsieh et al. [hsieh2020non] studied what label-skewed partitions of the data do to networks with BN. In their experiments, five partitions of CIFAR-10 held two of the ten classes each, and networks with BN lost much accuracy even when all partitions were synchronized after every training step, so limited communication is not the cause. The authors explain this by the difference between the two modes of the layer. During training, each partition normalizes with the statistics of its own mini-batches, and these differ strongly between partitions when the labels are skewed. At validation, the model uses one set of estimated global statistics, which may fit no partition. They measure the difference in the first layer of a LeNet with BN: across the channels of this layer, the mean over mini-batches of two partitions differs, relative to the average of both, by 6% to 61% under label skew and by 1% to 5% under IID data. When they replaced BN by group normalization, which computes its statistics for each sample over groups of channels and not over a mini-batch, the accuracy of the synchronized setting under label skew rose to 79.2%, the level of the IID setting. Their study concerns accuracy and contains no backdoor attack. FedBN (Section 2.3) responds to the same kind of disagreement between clients by keeping the BN layers private.")
P2_ZH = ("在非独立同分布数据下，这些统计量在客户端之间各不相同，这对精度有影响。Hsieh 等 [hsieh2020non] 研究了按标签偏斜划分数据会对带 BN 的网络造成什么。在他们的实验里，CIFAR-10 被分成五个分区，每个分区含十个类中的两个，带 BN 的网络即使在所有分区每个训练步之后都同步的情况下也损失了很多精度，所以原因不在通信受限。作者用该层两种模式的差异来解释这一点。训练时，每个分区用它自己 mini-batch 的统计量归一化，标签偏斜时这些统计量在分区之间差别很大。验证时，模型用一组估计出的全局统计量，它可能和任何一个分区都不吻合。他们在带 BN 的 LeNet 的第一层测量了这种差异：在这一层的各通道上，两个分区的 mini-batch 均值之差相对于两者平均值，在标签偏斜下为 6% 到 61%，在 IID 数据下为 1% 到 5%。当他们把 BN 换成组归一化——它针对每个样本、在通道组上计算统计量，而不是在 mini-batch 上——标签偏斜下同步设置的精度升到 79.2%，与 IID 设置持平。他们的研究关注的是精度，不含任何后门攻击。FedBN（2.3 节）对客户端之间同一类分歧的回应是让 BN 层保持私有。")
P2_RV = [
 ("ok", "数字与设定已对原文（Hsieh 等 2020，PDF 第 4–6 页）", "§4.1：K = 5 个分区，CIFAR-10 每个分区两个类；§4.3 / §5.1：BSP（每步全量同步）下带 BN 的网络仍掉精度，「与通信量无关」；图 4：第一层 BN-LeNet 的 μ_ℬ 偏离度，非 IID 6%–61%、IID 1%–5%，度量是两个分区 μ_ℬ 之差除以二者均值的范数；§5.2：GroupNorm（分组大小 2）下 BSP 非 IID 精度 79.2%，与 IID 相同。", ""),
 ("M", "这是作者的解释，数据只支持其中一半", "原文给了 μ<sub>ℬ</sub> 的偏离度（图 4）；对 σ<sub>ℬ</sub>，原文只说「趋势相同（未展示）」。我写「作者解释」并只报了均值的数字，没有替他们补方差。", ""),
 ("M", "范围：这是 2020 年的论文，评估的是精度，场景叫「去中心化学习」", "联邦平均只是他们三个算法之一；非 IID = 标签分布偏斜。我写「按标签偏斜划分」而不是「联邦学习里」，并用最后一句交代它与后门无关。", ""),
 ("M", "FedBN 一句只回指 2.3，没有新增对 FedBN 的断言", "FedBN 论文我没有读过（C 类里我建议核一次）。这一句的内容是 2.3 的 FedBN 段已经写过的（「BN 层私有」），我没有加它的动机或结果。", "核 FedBN 之前，保持这样只回指。")]
cards.append(card("P2", "2.6.6 非独立同分布下的 BN 统计量", "（现稿没有）",
 "（现稿没有这一段。）\n本卡右栏与下面的改写是新写的。",
 "(No current text; new paragraph.)", P2_RV, P2_EN, P2_ZH))

# ---------------- P3 ----------------
P3_EN = ("Because the running statistics are computed from the data and not by gradient steps, two defenses use them to find malicious clients.\n"
"BNGuard [xu2025bnguard] belongs to a paper that first introduces an attack with out-of-distribution (OOD) data, that is, data that do not come from the distribution of the main task, for example MNIST images in an FL system that classifies CIFAR-10. The malicious clients use such images both as poisoned samples and as triggers, and a stealthy variant of the attack, SoDa, keeps the malicious models close to benign ones in magnitude and direction. The authors observe that the OOD data shift the running statistics of the BN layers of the malicious models. The server restores each uploaded model, takes the running mean and the running variance of the first BN layer, and summarizes each of them by its mean and its variance across channels, so that each client is described by four numbers. It splits the clients into two groups with k-means and averages the updates of the larger group only, because it assumes that fewer than half of the clients are malicious. With the first BN layer, the share of malicious updates that BNGuard wrongly admits averages 1.50% over the three settings of the paper, and with the middle layer, the last layer or all layers it is between 51.58% and 54.92%. For Dirichlet parameters 0.1, 0.3 and 0.7, the average attack success rate of SoDa on CIFAR-10 is 7.79% under BNGuard and between 63.52% and 99.52% under four other defenses. The paper evaluates FL with one global model against OOD attacks; it contains neither trigger-based backdoors nor personalization.\n"
"CCS [cui2026ccs] targets personalized FL in which the clients share a feature encoder and keep a private classifier (Section 2.3). On the client side, it adds local adversarial training, which Section 2.6.7 explains. On the server side, each client is described by a vector built from the running means and the running variances of the BN layers of its uploaded encoder. The server clusters these vectors with HDBSCAN [campello2013hdbscan], excludes the clients that it identifies as malicious, and averages the remaining encoders as in FedAvg. The authors give two reasons. First, the divergence of the parameters across clients under non-IID data violates the assumption of a compact cluster of benign updates, which weakens defenses such as Multi-Krum and FLAME. Second, the statistics are computed directly from the data batches, so an attacker cannot hide a deviation by manipulating gradients. They evaluate 100 clients, 10% of them malicious, with a Dirichlet parameter of 0.5 on MNIST, SVHN and CIFAR-10, against five backdoor attacks, among them PFedBA and Bad-PFL, with FedPer as the personalization method.\n"
"The two papers thus agree on the starting point. The authors of BNGuard report that the distance-based measures of other defenses are overwhelmed by the variance that non-IID data introduce, and the authors of CCS make the same argument about the parameters. Both detect malicious clients from BN statistics in FL without a hierarchy, so the use of these statistics for detection is not new in itself. Table 2.5 compares them, and a later section returns to them as a point of comparison for the hierarchical setting.")
P3_ZH = ("由于运行统计量是由数据算出而不是由梯度步得到的，有两种防御用它们来找恶意客户端。\n"
"BNGuard [xu2025bnguard] 出自一篇首先提出一种使用分布外（OOD）数据的攻击的论文，OOD 数据即不来自主任务分布的数据，例如在一个分类 CIFAR-10 的联邦学习系统里使用 MNIST 图像。恶意客户端把这类图像同时用作毒样本和触发器，而该攻击的一个隐蔽变体 SoDa 让恶意模型在幅度和方向上都贴近良性模型。作者观察到，OOD 数据使恶意模型各 BN 层的运行统计量发生偏移。服务器还原每个上传的模型，取第一个 BN 层的运行均值和运行方差，并各用它在通道上的均值和方差来概括，于是每个客户端由四个数描述。它用 k-means 把客户端分成两组，只平均较大一组的更新，因为它假设恶意客户端不到一半。用第一个 BN 层时，BNGuard 错误接纳的恶意更新占比在论文的三种设置上平均为 1.50%，而用中间层、最后一层或全部层时在 51.58% 到 54.92% 之间。在 Dirichlet 参数为 0.1、0.3 和 0.7 时，SoDa 在 CIFAR-10 上的平均攻击成功率在 BNGuard 下为 7.79%，在另外四种防御下在 63.52% 到 99.52% 之间。该论文评估的是只有一个全局模型的联邦学习以及 OOD 攻击；其中既没有基于触发器的后门，也没有个性化。\n"
"CCS [cui2026ccs] 针对个性化联邦学习，其中客户端共享一个特征编码器、保留一个私有分类器（2.3 节）。在客户端一侧，它加入本地对抗训练，2.6.7 节会解释。在服务器一侧，每个客户端由一个向量描述，该向量由它上传的编码器各 BN 层的运行均值和运行方差构成。服务器用 HDBSCAN [campello2013hdbscan] 对这些向量聚类，排除它判定为恶意的客户端，并像 FedAvg 一样平均其余的编码器。作者给出两个理由。第一，非独立同分布下客户端之间参数的发散违反了良性更新紧凑成簇的假设，这削弱了 Multi-Krum 和 FLAME 这类防御。第二，统计量直接由数据批次算出，所以攻击者无法通过操纵梯度来隐藏偏差。他们评估了 100 个客户端，其中 10% 恶意，Dirichlet 参数为 0.5，数据集为 MNIST、SVHN 和 CIFAR-10，攻击为五种后门攻击，其中有 PFedBA 和 Bad-PFL，个性化方法为 FedPer。\n"
"两篇论文因此在出发点上一致。BNGuard 的作者报告说，其他防御所用的基于距离的度量被非独立同分布数据引入的方差淹没了，CCS 的作者对参数提出了同样的论点。两者都是在没有层级的联邦学习里根据 BN 统计量检测恶意客户端，所以用这些统计量做检测本身并不新。表 2.5 对二者作了比较，后文有一节把它们作为分层设置的对照再回过来讲。")
P3_RV = [
 ("ok", "BNGuard 的做法与数字已对原文（Xu 等，MobiHoc '25，PDF 第 1–10 页）", "算法 1：还原 θᵢ = θᵗ + Δᵢ → 第一个 BN 层的 μʳ、σʳ → 四个跨通道统计量（μʳ 与 σʳ 各自的均值和方差）→ KMeans（k = 2）→ 取较大簇（假设 f < ⌊n/2⌋）→ 簇内 Δ 取平均。表 6：第一层平均 FPR 1.50%；mid_BN 51.58%、last_BN 54.92%、all_BNs 53.25%（FPR = 被错误当成良性的恶意更新占比，论文里的定义）。表 4：CIFAR-10 平均 ASR，BNGuard 7.79%，RLR 63.52%、FoolsGold 78.08%、FLAME 99.52%、Multi-Krum 93.88%。SoDa 的定义在 §4（幅度与方向两项正则）。", ""),
 ("ok", "CCS 的做法与设定已对原文（Cui 等，ICASSP 2026，PDF 第 1–5 页）", "§3.4：HDBSCAN、向量 v_c 由各 BN 层的 running_mean / running_variance 构成、剔除后做标准 FedAvg；§1：「参数发散违反了良性更新紧凑成簇的关键假设」；§3.2 / §3.4：统计量由数据批次直接算出、不受梯度操纵影响；§4.1：100 个客户端、10% 恶意、Dirichlet α = 0.5、MNIST / SVHN / CIFAR-10；表 1 的攻击：FCBA、LPA、BapFL、PFedBA、BadPFL（五种）；评估协议在 FedPer 里。", ""),
 ("M", "两个「作者给的理由」我没有独立证据", "BNGuard 的「被非 IID 方差淹没」（§8，表 4 后的一句）和 CCS 的两个理由都是作者对自己结果的解释。我都写成「作者报告 / 给出」，没有当作事实。", ""),
 ("M", "BNGuard 的数字是它自己的设置", "「三种设置」指表 6 的 C-10、C-10(N)、C-100(N)；「四种其他防御」指表 4 的 RLR、FoolsGold、FLAME、Multi-Krum。数字不能与 CCS 的比较。", "若觉得句子太挤，可删去 1.50% / 51.58% 那一句，只保留算法描述。"),
 ("S", "bib 要改", "<code>cui2026ccs</code> 的作者现在只有姓，补成 Cui, Qi and Wang, Xuebo and Chen, Xianyi and Wang, Qianqian and Fu, Zhangjie；<code>xu2025bnguard</code> 现在是 arXiv 条目，改成 MobiHoc 2025（pp.181–190，DOI 10.1145/3704413.3764465）。另一点：这篇论文的标题是攻击的名字，防御 BNGuard 在论文里面，正文里我写「BNGuard 出自一篇……论文」。", "你定稿后我改。"),
 ("C", "「所以用这些统计量做检测本身并不新」是我的结论", "它只来自「两篇已发表论文都这样做」这一事实，我没有做更全面的文献检索，所以没有写「第一个」「没有人」之类。", "你若觉得该弱化成「已有先例」，我改。")]
cards.append(card("P3", "2.6.6 两个用 BN 统计量的防御：BNGuard 与 CCS", "（现稿没有；旧 2.7.6 提纲里的一段）",
 "（现稿没有这几段。）\n本卡右栏与下面的改写是新写的。",
 "(No current text; new paragraphs.)", P3_RV, P3_EN, P3_ZH))

# ---------------- P4 ----------------
P4_EN = ("2.6.7 Adversarial Examples and Adversarial Training\n"
"This subsection introduces adversarial examples, because the trigger of Bad-PFL (Section 2.5.2) is built partly from them and because some defenses use them to remove backdoors. We first define adversarial examples and the two standard ways to compute them, then adversarial training, then compare an adversarial perturbation with a backdoor trigger, and finally explain how defenses use adversarial examples.\n"
"Szegedy et al. [szegedy2014intriguing] showed that a change to an image that is too small to notice can make a trained neural network predict a different label. They formalized the smallest such change: for a classifier, an image x and a label l, find the perturbation r with the smallest norm such that the classifier predicts l on x + r and x + r is a valid image. They also found that an adversarial example computed for one model is often misclassified by models with a different architecture or trained on a different subset of the data.\n"
"Goodfellow et al. [goodfellow2015explaining] explained this by the near-linear behavior of networks in high-dimensional input spaces, and they proposed the fast gradient sign method (FGSM), which changes every pixel by the same amount ε in the direction that increases the loss:\n"
"x′ = x + ε · sign(∇<sub>x</sub> ℓ(θ; x, y)).   (2.15)\n"
"Here, ∇<sub>x</sub> ℓ is the gradient of the loss with respect to the input x and not with respect to the weights, sign(·) takes the sign of every entry, and ε bounds the largest change of any pixel, so that the perturbation has ℓ<sub>∞</sub> norm at most ε. FGSM makes a single step. Madry et al. [madry2018towards] iterate it as projected gradient descent (PGD),\n"
"x<sup>(k+1)</sup> = Π( x<sup>(k)</sup> + η<sub>PGD</sub> · sign(∇<sub>x</sub> ℓ(θ; x<sup>(k)</sup>, y)) ),   (2.16)\n"
"where η<sub>PGD</sub> is the step size and Π projects its argument back onto the set of images that differ from x by at most ε in every pixel. The iteration is usually started from a random point of this set. To push the prediction to a chosen label y<sub>t</sub> instead, the step descends the loss for y<sub>t</sub> and does not ascend the loss for y.")
P4_ZH = ("2.6.7 对抗样本与对抗训练\n"
"本小节介绍对抗样本，因为 Bad-PFL（2.5.2 节）的触发器有一部分由它们构造，也因为有些防御用它们来去除后门。我们先定义对抗样本和两种标准的计算方法，再讲对抗训练，然后比较对抗扰动与后门触发器，最后说明防御如何使用对抗样本。\n"
"Szegedy 等 [szegedy2014intriguing] 表明，对一张图像做小到察觉不出的改动，就可能使训练好的神经网络预测出另一个标签。他们把最小的这种改动形式化：对一个分类器、一张图像 x 和一个标签 l，找出范数最小的扰动 r，使分类器在 x + r 上预测 l，且 x + r 是一张合法图像。他们还发现，为一个模型算出的对抗样本，常常也被结构不同或在不同数据子集上训练的模型误分类。\n"
"Goodfellow 等 [goodfellow2015explaining] 用网络在高维输入空间里近似线性的行为来解释这一点，并提出了快速梯度符号法（FGSM），它把每个像素沿使损失增大的方向改动同样的量 ε：\n"
"x′ = x + ε · sign(∇<sub>x</sub> ℓ(θ; x, y))。  （2.15）\n"
"这里，∇<sub>x</sub> ℓ 是损失对输入 x 而不是对权重的梯度，sign(·) 取每个分量的符号，ε 限制任何像素的最大改动，所以扰动的 ℓ<sub>∞</sub> 范数至多为 ε。FGSM 只走一步。Madry 等 [madry2018towards] 把它迭代起来，成为投影梯度下降（PGD），\n"
"x<sup>(k+1)</sup> = Π( x<sup>(k)</sup> + η<sub>PGD</sub> · sign(∇<sub>x</sub> ℓ(θ; x<sup>(k)</sup>, y)) )，  （2.16）\n"
"其中 η<sub>PGD</sub> 是步长，Π 把其参数投影回「每个像素与 x 相差至多 ε 的图像」的集合。迭代通常从这个集合里的一个随机点开始。若要把预测推向选定的标签 y<sub>t</sub>，则这一步是沿 y<sub>t</sub> 的损失下降，而不是沿 y 的损失上升。")
P4_RV = [
 ("ok", "已对原文", "Szegedy 等 2014 §4.1：min‖r‖₂ s.t. f(x+r) = l, x+r ∈ [0,1]^m；§4.2：同一对抗样本常被不同结构 / 不同训练子集的模型同样误分类。Goodfellow 等 2015：线性解释（§3）与 FGSM η = ε·sign(∇ₓJ(θ,x,y))（§4）。Madry 等 2018（PDF 第 4 页）：FGSM 是 x + ε·sgn(∇ₓL(θ,x,y))，PGD 是 x^{t+1} = Π_{x+S}(x^t + α·sgn(∇ₓL(θ,x,y)))；随机起点见 §3.1（第 5–6 页）。", ""),
 ("S", "符号：扰动写 r，不写 δ", "Madry 用 δ、Szegedy 用 r。δ 在本文已是 Bad-PFL 触发器的生成部分（T(x) = x + ξ(x) + δ(x)），η 是学习率，所以用 Szegedy 的 r。损失用 2.1 已有的 ℓ(θ; x, y)（Madry 写 L）。PGD 的 k 次迭代记在 x 的右上角 (k)，步长 η<sub>PGD</sub>、上界 ε 按 NOTATION。", ""),
 ("M", "「目标版」那句是我自己写的，不是引文", "最后一句（朝选定标签 y<sub>t</sub> 下降 y<sub>t</sub> 的损失）是对公式的直接推论，Szegedy 的公式里本来就有目标标签 l；Madry 与 Goodfellow 只写无目标版本。我没有给它引用。", "你若要求每个句子都有出处，可以删去这一句，Bad-PFL 一节再讲。"),
 ("S", "术语表要新加 FGSM", "<code>00_acronyms.tex</code> 里有 PGD 与 BN，没有 FGSM。定稿时我加（\\newacronym{FGSM}{FGSM}{Fast Gradient Sign Method}）。", ""),
 ("C", "「Bad-PFL 的触发器有一部分由它们构造」要和 2.5.2、3.3 一致", "2.5.2 的表写「adversarial noise plus generated perturbation」，3.3 定义 T(x) = x + ξ(x) + δ(x) 且 ξ 由 PGD 算出。我据此写，但没有重读 Bad-PFL 原文来再核。", "定稿时我用 \\cref 指向 3.3 的定义，不重复细节。")]
cards.append(card("P4", "2.6.7 对抗样本：定义、FGSM、PGD", "（现稿没有；旧 2.4 已撤）",
 "（现稿没有这一小节。）\n本卡右栏与下面的改写是新写的。",
 "(No current text; new subsection.)", P4_RV, P4_EN, P4_ZH))

# ---------------- P5 ----------------
P5_EN = ("Adversarial training trains a model on such examples so that it resists them. Goodfellow et al. minimized a weighted sum of the loss on the clean sample and the loss on its FGSM example, with equal weights in their experiments. Madry et al. gave this a general form, in which training is the outer part of a min-max problem,\n"
"min<sub>θ</sub> 𝔼<sub>(x,y)</sub> [ max<sub>‖r‖<sub>∞</sub> ≤ ε</sub> ℓ(θ; x + r, y) ].   (2.17)\n"
"Here, the inner maximization looks for the perturbation r within the budget ε that increases the loss most, which is an attack, and the outer minimization chooses the parameters θ for which this worst-case loss is small. FGSM and PGD are two ways to approximate the inner maximization. Madry et al. started PGD from many random points and found that the losses it reached were similar, from which they conjectured that PGD is the strongest attack that uses only the gradient of the loss, and they trained their networks on PGD examples. They also state that their experiments do not exclude isolated maxima with a much higher loss.\n"
"A backdoor trigger resembles an adversarial perturbation toward a target class, but the two differ. Wang et al. [wang2019neural] stress that an adversarial perturbation is specific to one input and needs no change of the model, whereas a trigger works for all inputs and is put into the model by training. They use the resemblance for detection. Because a trigger turns every input into the target label, the smallest pattern that does so is no larger than the trigger. Neural Cleanse searches for such a pattern for every label and flags the model as infected if one label needs a much smaller pattern than the others, that is, if its anomaly index is above 2.")
P5_ZH = ("对抗训练在这类样本上训练模型，使它能抵抗它们。Goodfellow 等最小化干净样本上的损失与其 FGSM 样本上的损失的加权和，他们的实验中两者权重相等。Madry 等给了它一个一般形式，其中训练是一个极小极大问题的外层，\n"
"min<sub>θ</sub> 𝔼<sub>(x,y)</sub> [ max<sub>‖r‖<sub>∞</sub> ≤ ε</sub> ℓ(θ; x + r, y) ]。  （2.17）\n"
"这里，内层最大化在预算 ε 之内寻找使损失增加最多的扰动 r，这就是一次攻击，外层最小化选择使这个最坏情况损失较小的参数 θ。FGSM 和 PGD 是近似内层最大化的两种方法。Madry 等从许多随机点出发运行 PGD，发现它所达到的损失彼此相近，由此推测 PGD 是只用损失梯度的最强攻击，并用 PGD 样本训练他们的网络。他们也说明，其实验并不排除存在损失高得多的孤立极大值。\n"
"后门触发器类似于朝目标类的对抗扰动，但二者不同。Wang 等 [wang2019neural] 强调，对抗扰动只针对一个输入，也不需要改动模型，而触发器对所有输入都有效，并通过训练放进了模型。他们把这种相似用于检测。因为触发器把每个输入都变成目标标签，能做到这一点的最小图案不大于触发器。Neural Cleanse 对每个标签搜索这样的图案，如果某个标签所需的图案比其他标签小得多，即它的异常指数大于 2，就把该模型标记为被感染。")
P5_RV = [
 ("ok", "已对原文", "Goodfellow 2015 §6：J̃ = αJ(x) + (1−α)J(x + ε·sign∇ₓJ)，α = 0.5（所以我写「权重相等」，没有写式子，因为 α 在本文是 Blended 的混合比例）。Madry 2018 式 (2.1)：min_θ ρ(θ)，ρ(θ) = E[max_{δ∈S} L(θ, x+δ, y)]，内层 = 攻击、外层 = 对抗训练（第 3–4 页）；§3.1–3.2（第 5–7 页）：10⁵ 次随机重启，局部极大值的损失集中，据此推测 PGD 是「一阶对手里的通用者」，并写明「不排除存在损失大得多的孤立极大值」（第 7 页）。Neural Cleanse §II：后门不同于对抗攻击——对抗攻击针对单张图、不需要改模型；§III–IV：触发器逆向、MAD 异常指数 > 2 判为被感染。", ""),
 ("M", "式 2.17 把 Madry 的 𝒮 写成了 ℓ<sub>∞</sub> 球", "Madry 的式里 S 是一般的允许扰动集，他们在实验里取 ℓ∞ 球。本文的 PGD（式 2.16）也用 ℓ∞，我据此把 S 写成 ‖r‖<sub>∞</sub> ≤ ε，使两个式子一致。", "你若要保留一般形式，可以写 r ∈ 𝒮，并加一句「本文取 ℓ∞ 球」。"),
 ("M", "「PGD 是最强攻击」只写成作者的推测", "原文用 conjecture，且自己补了一句保留。我两句都保留了，没有写成事实。", ""),
 ("M", "Neural Cleanse 的两处引文是概括", "「对抗扰动只针对一个输入、不需要改模型」「触发器通用且通过训练放进模型」来自 §II 的比较；「最小图案不大于触发器」来自它的动机段（触发器大小是翻转所有输入所需最小扰动的上界）。我只读到第 8 页，这两处都在读过的页里。", ""),
 ("C", "这一卡开头的「对抗训练」有出处，但只有两篇", "「对抗训练」的更宽的文献（TRADES 等）我没有写，bib 里有 <code>zhang2019trades</code>；第 4 章的加固用到它。", "第 2 章要不要提 TRADES 一句？我倾向不提，留给第 4 章。")]
cards.append(card("P5", "2.6.7 对抗训练；后门触发器 ≠ 对抗样本", "（现稿没有）",
 "（现稿没有这几段。）\n本卡右栏与下面的改写是新写的。",
 "(No current text; new paragraphs.)", P5_RV, P5_EN, P5_ZH))

# ---------------- P6 ----------------
P6_EN = ("Defenses can turn the idea around and use adversarial examples to remove a backdoor from a model. CCS (Section 2.6.6) lets every client train on adversarial examples of its own data, which are initialized as patch-shaped perturbations and refined to maximize the margin to the other classes. Two extra loss terms keep the outputs and the features of clean and adversarial samples close, a Kullback–Leibler divergence on the outputs and the maximum mean discrepancy on the features, each weighted by 0.01 [cui2026ccs]. The authors aim to make the decision boundary of each personalized model fit its local data more tightly, so that the weaknesses of the boundary of the poisoned global model, on which the trigger depends, are no longer available. They add that centralized defenses of this kind are hard to apply to personalized FL, because a client whose data contain no sample of the target class cannot be purified.\n"
"SAU [wei2023sau] belongs to the centralized setting. It purifies a backdoored model with a small set of clean data, by looking for adversarial examples that are shared between the model being purified and a frozen reference model, and by training the model to classify them correctly.\n"
"Chapter 4 studies adversarial training at the edge server before the upload.")
P6_ZH = ("防御可以把这个思路反过来，用对抗样本去除模型里的后门。CCS（2.6.6 节）让每个客户端在自己数据的对抗样本上训练，这些样本先初始化为补丁形状的扰动，再被精修以最大化与其他类的间隔。两个额外的损失项使干净样本与对抗样本的输出和特征保持接近，一个是输出上的 Kullback–Leibler 散度，一个是特征上的最大均值差异，各自的权重为 0.01 [cui2026ccs]。作者的目的是使每个个性化模型的决策边界更紧地贴合其本地数据，这样触发器所依赖的中毒全局模型的边界弱点就不再可用。他们补充说，这类集中式防御很难用于个性化联邦学习，因为数据里没有目标类样本的客户端无法被净化。\n"
"SAU [wei2023sau] 属于集中式设置。它用一小份干净数据净化被植入后门的模型，办法是寻找被净化模型与一个冻结的参照模型之间共享的对抗样本，并训练模型把它们正确分类。\n"
"第 4 章研究在上传之前、在边缘服务器上做对抗训练。")
P6_RV = [
 ("ok", "CCS 的细节已对原文（PDF 第 1–3 页）", "§3.3：对抗样本由 Deformable Patch Representation 的补丁式扰动初始化，再用最大间隔目标精修（式 4）；L = L_CE + β·L_KL + γ·L_MMD（式 5–7），§4.1：β、γ = 0.01；§3.3 末：目的是让个性化模型的决策边界更紧贴本地数据流形、偏离中毒全局模型的脆弱边界；Introduction：非 IID 下缺少目标类的客户端无法被集中式净化。", ""),
 ("M", "SAU 一句来自笔记与仓库实现，不是这次重读", "见 A 卡。我只写了两处来源共同支持的内容；没有写预算、步数、数据比例、失效条件。", "你发 SAU 原文后我补。"),
 ("M", "最后一句写的是本文自己的做法", "你在 2.4 批注说本文系统的内容放到后面章节，我这里只留一句指路，不展开（问题 1）。「第 4 章研究……」要用 \\cref 指向第 4 章对应小节，我定稿时填。", "问题 1 决定留不留。"),
 ("C", "我没有写「提高对抗鲁棒性反而让后门更易植入」", "Weng 等 2020 你不发了，我只在检索里见过摘要，所以这一节没有任何一句依赖它（问题 2）。", "")]
cards.append(card("P6", "2.6.7 防御如何使用对抗样本：CCS、SAU", "（现稿没有；旧 2.7.6 提纲里的一段）",
 "（现稿没有这几段。）\n本卡右栏与下面的改写是新写的。",
 "(No current text; new paragraphs.)", P6_RV, P6_EN, P6_ZH))

# ---------------- P7 ----------------
P7_EN = ("Table 2.5: Two defenses that detect malicious clients from BN statistics.\n"
"Method | Setting | Statistics used | Detection | Client side | Evaluated against\n"
"BNGuard | FL with one global model | running mean and variance of the first BN layer, summarized by four numbers | k-means with two groups, larger group kept | none | OOD-data attack (SoDa)\n"
"CCS | personalized FL, shared encoder and private classifier | running means and variances of all BN layers of the encoder | HDBSCAN, malicious clusters excluded | adversarial training | five backdoor attacks, among them PFedBA and Bad-PFL")
P7_ZH = ("表 2.5：两种根据 BN 统计量检测恶意客户端的防御。\n"
"方法 | 设置 | 所用统计量 | 检测 | 客户端一侧 | 评估所对抗的攻击\n"
"BNGuard | 只有一个全局模型的联邦学习 | 第一个 BN 层的运行均值和方差，概括为四个数 | k-means 分两组，保留较大组 | 无 | OOD 数据攻击（SoDa）\n"
"CCS | 个性化联邦学习，共享编码器与私有分类器 | 编码器全部 BN 层的运行均值和方差 | HDBSCAN，排除恶意簇 | 对抗训练 | 五种后门攻击，其中有 PFedBA 和 Bad-PFL")
cards.append(card("P7", "表 2.5：BNGuard 与 CCS 对照", "（新表）",
 "（现稿没有这张表。）\n本卡右栏与下面的改写是新写的。表里每格都是 P3 / P6 里已有的内容，没有新增断言。",
 "(No current table.)",
 [("S", "往届论文在相关工作里常用小表概括几个相近方法", "STYLE 9.7 的建议。两行六列，半页。", "问题 3 决定放不放。"),
  ("C", "「评估所对抗的攻击」一列不要被读成「只防得了这些」", "它只是论文评估了什么。BNGuard 没有评估触发器型后门，CCS 没有评估 OOD 攻击；表里照实写，不加评价。", "")],
 P7_EN, P7_ZH))

QS = [
 dict(id="Q1", title="问题 1：每小节要不要写一句「本文怎么用它」",
  why="<b>背景</b>：你 12-04 的要求是每个新小节包括「背景 → 领域里针对它的工作 → 本文用它做什么」；但你在 2.4 的批注又说本文系统的内容应放到后面章节。两条要调和。<b>三个办法</b>：(a) 每小节末尾只留一句指路，不展开，比如 2.6.7 末句「第 4 章研究在上传之前、在边缘服务器上做对抗训练」，2.6.6 末句「第 4 章在边缘服务器上用 BN 统计量做聚类与参照过滤」（我倾向：读者读到这里知道为什么讲它，细节仍在第 4 章）；(b) 每小节末尾写一段，含本文怎么用——但那是本文系统的内容，和你之前的批注冲突；(c) 一句都不写，读者到第 3、4 章才知道为什么要讲。注意：(a) 的两句话我只在 2.6.7 里写进了 P6，2.6.6 的那一句要你确认后我再加。",
  opts=[dict(v="pointer", t="(a) 每小节一句指路", rec=True), dict(v="para", t="(b) 每小节写一段，含本文怎么用"), dict(v="none", t="(c) 不写")]),
 dict(id="Q2", title="问题 2：对抗训练「有风险」的一面（Weng 等、联邦对抗训练不稳）要不要写",
  why="<b>背景</b>：对抗训练是本文第 4 章加固的基础，读者自然会问「它有没有已知的代价」。文献里有两类反面证据：Weng 等（NeurIPS 2020）说提高对抗鲁棒性可能使后门更容易植入；FAT / CalFAT 说联邦里做对抗训练不稳定、标签偏斜下更糟。这两类我只在检索里见过摘要，你选择不发原文，所以如果写，只能写成「摘要级」。<b>三个办法</b>：(a) 这一节不写，第 4 章讨论加固代价时再引（我倾向：本节所有句子都对着原文写，你上一轮的要求就是这条）；(b) 写一句并在句中标明「据摘要」，我在 ✎ 里等你确认能不能这样标；(c) 你再发 Weng 等原文，我读完再写。",
  opts=[dict(v="drop", t="(a) 这一节不写", rec=True), dict(v="abstract", t="(b) 写一句，标明据摘要"), dict(v="send", t="(c) 我再发原文")]),
 dict(id="Q3", title="问题 3：要不要放表 2.5（BNGuard 与 CCS 对照）",
  why="<b>背景</b>：2.6 已有一张表 2.4（五类防御）。这张表只比较两个防御，六列，内容全部来自 P3 与 P6 已经有的句子。表的好处是读者一眼看到两者在设置、所用统计量、检测方法上的差别；缺点是 P3 的文字已经说了一遍，可能重复。<b>三个办法</b>：(a) 放（我倾向，往届论文常这样对照相近方法）；(b) 不放，文字已经够了；(c) 放，但删去 P3 里重复的几句。",
  opts=[dict(v="keep", t="(a) 放", rec=True), dict(v="drop", t="(b) 不放"), dict(v="dedupe", t="(c) 放，并删去 P3 里重复的句子")]),
]
write(sys.argv[1] if len(sys.argv) > 1 else "data.js", cards, QS)
print(len(cards))
