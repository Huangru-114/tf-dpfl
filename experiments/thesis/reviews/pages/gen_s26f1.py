import sys; sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
N = lambda s: "<mark>" + s + "</mark>"
cards=[]
cards.append(card("A","怎么看这一页（先看这一条）","2.6.1–2.6.5 落实稿",
 "这是 2.6.1–2.6.5 写进 tex 之后的最终文字（来自编译后的 PDF）。你上一页的选择：Q1 = (c) 2.6.2 里<b>不</b>写「坐标中位数是基线」；Q2 = 删去「边缘服务器持有干净集」那一句；Q3 = 放表 2.4，四列。P1、P2、P4、P5、P6 全部 ✔；<b>P3 你标了「要改」</b>，并问：「proxy 的用法准确且合适吗？这段说法真的正确且合适吗？」——答复在下面卡 F2。<mark>黄色底</mark>是和你审过的改写不同的地方。\n另：<b>上一页 <code>s25f1</code>（2.5 落实稿）A、F1–F4 全部 ✔ → 2.5 定稿</b>（F1 即上一轮漏点的 P1，这次点了）。",
 "（本条无英文。）",
 [("M","这一页与你审过的改写的差别（共 4 处）","(1) 按 Q1 删去 2.6.2 末句「坐标中位数是第 4 章基线」；(2) 2.6.3 按你的批注改写（见 F2，三处）；(3) 表 2.4 第三行的类别假设与失效模式随 2.6.3 同步改；(4) 2.6 开头路线图里写「2.6.1 至 2.6.5 节」「表 2.4」，没有提 2.6.6 / 2.6.7（还没写，tex 里留了 % TODO，写时补一句）。其余与审过的改写逐字相同。","旧第 3 章的「The Defence Landscape」整节已删，标签 <code>sec:defence-landscape</code>、<code>subsec:norm</code> 等搬到新 2.6，第 3 章里的引用仍有效。"),
  ("C","术语表长展开的问题（版面，不是文字）","第一次用 \\gls{Krum} 会打出「Krum Byzantine-robust aggregation rule (Krum)」，FoolsGold、FLAME、DeepSight 等同理（展开式很长、有的与名字重复）。这是 <code>00_acronyms.tex</code> 里的定义决定的，旧稿也这样。我没有改它，只在 2.6.3 开头的假设句里先用普通名字，免得一句话里塞三个长展开。","你想改术语表的展开式，或这几个词不走术语表，告诉我。"),
  ("C","第 3 章开头导读已不准","它还写「2.5.1 定义攻击类别……3.1……2.5.2 与 2.6 回顾代表性攻击与防御」，整章重写时才改（上一轮已记）。","")]))

# ---------- F1 ----------
F1_EN=("This section reviews defenses against backdoor attacks in FL. We group them by the assumption on which each one tells benign updates from malicious ones, and not by mechanism. This gives five classes, which Sections 2.6.1 to 2.6.5 present and Table 2.4 summarizes. The grouping is deliberate. A later section of this chapter argues that, in the setting of this thesis, it is these assumptions that fail, and not the design of any single defense.\n"
"2.6.1 Norm Bounds and Noise\n"
"The assumption of this class is that malicious updates have a larger norm than benign updates. Sun et al. [28] clip every update to a fixed ℓ<sub>2</sub> bound M before aggregation,\n"
"Δ̃<sub>i</sub> = Δ<sub>i</sub> · min(1, M / ‖Δ<sub>i</sub>‖<sub>2</sub>),   (2.12)\n"
"and optionally add Gaussian noise to the aggregate, which is a weak form of differential privacy. Here, Δ<sub>i</sub> = θ<sub>i</sub><sup>(t+1)</sup> − θ<sup>(t)</sup> is the update of client i, that is, the difference between its trained model and the global model it started from, and ‖·‖<sub>2</sub> is the Euclidean length. An update shorter than M is left unchanged, and a longer one is scaled down to length M. The defense is cheap and needs no comparison between clients. It limits model replacement (Section 2.5.2) directly, because that attack draws its influence from magnitude alone.\n"
"The bound is public, or it can be inferred from the effect of clipping on the global model. An attacker that trains under the constraint instead of violating it keeps the backdoor within the allowed norm [18]. The defense then limits only the speed of implantation. Adding enough noise to remove the backdoor also lowers the accuracy of the main task, and with heterogeneous data this happens earlier, because the benign updates are themselves large and divergent.\n"
"2.6.2 Byzantine-Robust Aggregation\n"
"The assumption of this class is that benign updates form a cluster and malicious updates are outliers. A Byzantine client is one that may send an arbitrary update. Krum [29] scores each of the K received updates by the sum of squared distances to its K−f−2 nearest neighbors,\n"
"s(i) = Σ<sub>j ∈ N<sub>i</sub></sub> ‖Δ<sub>i</sub> − Δ<sub>j</sub>‖<sub>2</sub><sup>2</sup>,   (2.13)\n"
"and selects the update with the smallest score. Here, N<sub>i</sub> is the set of the K−f−2 updates closest to Δ<sub>i</sub>, and f is the assumed maximal number of Byzantine clients, for which the rule requires K ≥ 2f+3. An update in the middle of a dense group has a small score, and an isolated one has a large score. Multi-Krum averages the m updates with the smallest scores instead of taking one. The coordinate-wise median and the trimmed mean [30] apply a robust statistic to each coordinate separately: the median takes the middle value, and the trimmed mean discards the largest and the smallest values before averaging. RFA [31] replaces the arithmetic mean by the geometric median, the point with the smallest total distance to all updates.\n"
"These rules have two failure modes. The first is a mismatch of goals. They limit the damage that arbitrary updates can do to convergence, and they succeed at that. A backdoor update, however, does not have to be an outlier. It can look like a benign update in every respect that these rules measure and still carry the trigger association, because the components of the main task dominate its geometry. The second is heterogeneity. When benign updates are spread out, a majority direction no longer exists. Krum then selects one client to represent the federation, and under non-IID data it discards most of the information even without an attack.")
F1_ZH=("本节回顾联邦学习中针对后门攻击的防御。我们按每种防御区分良性更新与恶意更新所依据的假设来分组，而不是按机制分。由此得到五类，2.6.1 至 2.6.5 节依次介绍，表 2.4 作了概括。这样分组是有意的。本章后面有一节论证：在本文的设定下，失效的是这些假设，而不是任何单一防御的设计。\n"
"2.6.1 范数边界与噪声\n"
"这一类的假设是：恶意更新的范数大于良性更新。Sun 等人 [28] 在聚合之前把每个更新裁剪到固定的 ℓ<sub>2</sub> 边界 M，\n"
"Δ̃<sub>i</sub> = Δ<sub>i</sub> · min(1, M / ‖Δ<sub>i</sub>‖<sub>2</sub>)，　(2.12)\n"
"并可以选择给聚合结果加高斯噪声，这是一种弱形式的差分隐私。这里，Δ<sub>i</sub> = θ<sub>i</sub><sup>(t+1)</sup> − θ<sup>(t)</sup> 是客户端 i 的更新，即它训练后的模型与它出发时的全局模型之差，‖·‖<sub>2</sub> 是欧氏长度。短于 M 的更新保持不变，更长的被缩放到长度 M。这种防御成本低，不需要客户端之间的比较。它直接限制模型替换（2.5.2 节），因为那种攻击的影响力完全来自幅度。\n"
"边界是公开的，或者可以从裁剪对全局模型的影响推断出来。在约束之下训练、而不是违反约束的攻击者，把后门保持在允许的范数之内 [18]。防御于是只限制了植入的速度。把噪声加大到足以消除后门，也会降低主任务的精度；在异质数据下这出现得更早，因为良性更新本身就大而且发散。\n"
"2.6.2 拜占庭鲁棒聚合\n"
"这一类的假设是：良性更新成簇，恶意更新是离群点。拜占庭客户端是指可能发送任意更新的客户端。Krum [29] 对收到的 K 个更新各打一个分，得分是它到其 K−f−2 个最近邻的距离平方和，\n"
"s(i) = Σ<sub>j ∈ N<sub>i</sub></sub> ‖Δ<sub>i</sub> − Δ<sub>j</sub>‖<sub>2</sub><sup>2</sup>，　(2.13)\n"
"并选出得分最小的更新。这里，N<sub>i</sub> 是离 Δ<sub>i</sub> 最近的 K−f−2 个更新的集合，f 是假设的拜占庭客户端数量上限，该规则要求 K ≥ 2f+3。位于一个密集群中间的更新得分小，孤立的更新得分大。Multi-Krum 不是只取一个，而是对得分最小的 m 个更新取平均。坐标中位数与截尾均值 [30] 对每个坐标分别施加一个鲁棒统计量：中位数取中间值，截尾均值先去掉最大和最小的值再取平均。RFA [31] 用几何中位数代替算术平均，即到所有更新的总距离最小的那个点。\n"
"这些规则有两种失效模式。第一是目标不匹配。它们限制任意更新对收敛能造成的损害，在这一点上是成功的。然而，后门更新不必是离群点。它可以在这些规则所度量的每一方面都像良性更新，却仍然带有触发器关联，因为主任务的成分主导了它的几何结构。第二是异质性。当良性更新分散开时，多数方向不再存在。Krum 于是选择一个客户端来代表整个联邦，在非独立同分布数据下，即使没有攻击，它也会丢弃大部分信息。")
cards.append(card("F1","2.6 开头、2.6.1、2.6.2","新 tex 2.6 开头与前两小节（P1、P2 已 ✔）",F1_ZH,F1_EN,
 [("ok","与你审过的改写相同，只有一处：按 Q1 删去 2.6.2 末句","删的是「坐标中位数是我们在第 4 章中用作基线的防御」。其余逐字相同；式号 (2.12)、(2.13) 是编译自动生成的。","")]))

# ---------- F2 ----------
F2_EN=("2.6.3 Similarity and Clustering\n"
"The assumption of this class is that the similarity structure among the updates reveals the malicious ones. FoolsGold assumes that colluders are too similar to each other, and FLAME and DeepSight assume that malicious updates fall into clusters of their own.\n"
"FoolsGold [32] keeps for each client the sum of its past updates and computes the pairwise cosine similarities between these histories. It lowers the learning rate of clients whose histories keep resembling each other and keeps the rate of clients that contribute unique directions. A pardoning term rescales the similarity scores so that an honest client that happens to resemble an attacker is not penalized as much.\n"
"FLAME [33] combines three steps. It clusters the updates with HDBSCAN, a density-based clustering method, on pairwise cosine distances, with a minimum cluster size of K/2+1. An accepted cluster therefore contains more than half of the updates, and under the assumption that fewer than half of the clients are malicious it consists mostly of benign models. FLAME then clips the surviving updates to the median ℓ<sub>2</sub> norm and adds noise that is calibrated to this bound.\n"
"DeepSight [34] enriches the feature space instead of the procedure. It clusters on three quantities at once: pairwise cosine distances, the normalized update energies of the neurons of the output layer, and the differences between the predictions of a client model and of the global model on random inputs. A threshold classifier flags suspicious models, and a whole cluster is rejected if the share of flagged members exceeds a threshold.\n"
"CerP (Section 2.5.2) attacks this family directly. It adds a term that keeps the poisoned models of the colluders from being too similar to each other, and so it creates the diversity that the defense expects from benign clients. "
+ N("The assumption of FoolsGold and that of Section 2.6.2 also pull in opposite directions. Krum presupposes that benign updates lie close together, and FoolsGold presupposes that they differ from each other, so that only colluders are alike. Each presupposition holds in some federations and fails in others, and neither defense measures the heterogeneity of the clients that it presupposes. Applying both to the same federation exposes the tension. A later section of this chapter argues that the degree of heterogeneity in the setting of this thesis decides which of the two presuppositions, if any, is closer to the truth."))
F2_EN=F2_EN.replace("The assumption of this class is that the similarity structure among the updates reveals the malicious ones. FoolsGold assumes that colluders are too similar to each other, and FLAME and DeepSight assume that malicious updates fall into clusters of their own.",
 N("The assumption of this class is that the similarity structure among the updates reveals the malicious ones. FoolsGold assumes that colluders are too similar to each other, and FLAME and DeepSight assume that malicious updates fall into clusters of their own."))
F2_ZH=("2.6.3 相似度与聚类\n"
+ N("这一类的假设是：更新之间的相似结构暴露了恶意更新。FoolsGold 假设共谋者彼此过于相像，FLAME 与 DeepSight 假设恶意更新落入它们自己的簇。")+"\n"
"FoolsGold [32] 为每个客户端保存它过去更新的总和，并计算这些历史之间两两的余弦相似度。它降低那些历史反复彼此相像的客户端的学习率，保留那些贡献独特方向的客户端的学习率。一个赦免项重新缩放相似度得分，使得碰巧与攻击者相像的诚实客户端不至于受到同样重的惩罚。\n"
"FLAME [33] 结合了三个步骤。它对两两余弦距离用 HDBSCAN（一种基于密度的聚类方法）对更新聚类，最小簇大小为 K/2+1。因此，被接受的簇包含超过一半的更新，在恶意客户端不到一半的假设下，它主要由良性模型组成。FLAME 随后把幸存的更新裁剪到中位数 ℓ<sub>2</sub> 范数，并加入按这个边界校准的噪声。\n"
"DeepSight [34] 丰富的是特征空间而不是流程。它同时在三个量上聚类：两两余弦距离、输出层神经元的归一化更新能量，以及客户端模型与全局模型在随机输入上的预测差异。一个阈值分类器标出可疑模型，如果被标记的成员所占比例超过阈值，整个簇被拒绝。\n"
"CerP（2.5.2 节）直接攻击这一类防御。它加入一项，使共谋者的投毒模型彼此不至于太相似，从而制造出防御期望良性客户端具有的那种多样性。"
+ N("FoolsGold 的假设与 2.6.2 节的假设也朝相反的方向拉。Krum 预设良性更新彼此靠得近，FoolsGold 预设它们彼此不同，所以只有共谋者才相像。每一种预设在有些联邦里成立、在另一些里不成立，而且两种防御都没有度量它们所预设的客户端异质性。把两者用到同一个联邦上，这种张力就暴露出来。本章后面有一节论证：在本文设定下，异质性的程度决定这两种预设中哪一种更接近事实，如果有的话。"))
cards.append(card("F2","2.6.3 相似度与聚类（你标「要改」的 P3；先看右栏答复）","新 tex 2.6.3（P3 按你的批注改写）",F2_ZH,F2_EN,
 [("M","答复你的问题：那段说法不够准确，「proxy」用得也不对","你问的那两句是：「它们在文献里并不矛盾，因为各自都是一个二者都没有度量的量的代理（proxy）……」。<b>我检查后认为有三处不对：</b>\n① <b>「proxy」词不达意。</b>代理变量指一个能测量的量，拿来替代另一个测不到的目标量。Krum 与 FoolsGold 并不「测量」异质性，也不是异质性的替身；它们是<b>预设</b>了良性客户端之间异质性的某个水平（Krum 预设低：良性成簇；FoolsGold 预设高：良性彼此不同，只有共谋者相像）。现改成 presuppose（预设）。\n② <b>「在文献里并不矛盾」「两种说法描述同一个群体」也站不稳。</b>这两种防御是为不同场景设计的（Krum：少数行为任意的拜占庭客户端；FoolsGold：协同行动的 sybil），各自在自己的前提下并不矛盾；冲突只在把二者用到同一个联邦上才出现。现已改成这个说法。这是我对两种方法设计思路的概括，仓库里没有这两篇原文，不能说核过。\n③ <b>这是我自己查出来的另一个错：</b>类别开头那句假设「良性彼此不同、共谋者彼此相像」只适用于 FoolsGold。FLAME 与 DeepSight 的做法恰恰相反——它们让良性更新占多数、成簇，把恶意的当作落入自己簇的东西，更接近 Krum 一类。所以我把类别假设改成「更新之间的相似结构暴露了恶意更新」，三种方法各写各的假设；与 Krum 的对立也收窄成「只指 FoolsGold」，不再说整个类。\n另外，末句「异质性决定哪一种预设更接近事实」是<b>本文自己的论点</b>，不是文献结论；写成「本章后面有一节论证」没问题，但那一节还没写，写时要给出证据。","你若觉得改后还是重——例如想把最后一段缩成两句——在 ✎ 里告诉我。"),
  ("C","其余句子与你审过的改写相同","FoolsGold、FLAME、DeepSight、CerP 四段未动。DeepSight 三个量、FoolsGold pardoning 仍没有原文核。","")]))

# ---------- F3 ----------
F3_EN=("2.6.4 Reference-Based and Sign-Based Filtering\n"
"The assumption of this class is that the server has an independent reference for what a healthy update looks like.\n"
"FLTrust [35] assumes that the server holds a small clean root dataset. The server computes its own update on this dataset, scales every client update to the length of this update, and weights it by a trust score. The score is the cosine similarity between the client update and the server update, truncated at zero by a ReLU, so that an update pointing away from the server update gets weight zero.\n"
"The robust learning rate [36] needs no external data. For each coordinate, it sums the signs of the updates that it receives. If the absolute value of this sum is below a threshold, which means that the clients disagree on the direction, it reverses the sign of the learning rate in that coordinate. The model then moves away from the aggregate direction where the clients disagree, and the pull of a minority is actively cancelled.\n"
"The root dataset of FLTrust is a strong assumption. It is often unavailable in exactly the settings in which FL is chosen, because the server cannot obtain representative data. Under heterogeneity there is a further problem. The trust score measures the similarity to the root distribution and not benignity. Honest clients whose data differ from the root distribution are therefore penalized systematically. The resulting False Positive Rate (FPR) is structured and not random, which makes it a fairness problem in the sense of the metrics in Chapter 3. Sign-based voting inherits the assumptions of Section 2.6.2 at the granularity of a single coordinate, and heterogeneity makes the sign agreement among benign clients the weakest of them.\n"
"2.6.5 Post-Aggregation Repair\n"
"The assumption of this class is that the backdoor and the main task use separable parts of the network. These defenses do not filter updates but repair the aggregated model. Fine-pruning [37], which was proposed for centralized training, removes the neurons that stay dormant on clean data and then fine-tunes the remaining network. The reasoning is that neurons dedicated to the trigger are inactive when the trigger is absent, so that removing the dormant neurons removes the backdoor and leaves the main task intact.\n"
"The separation is imperfect. Pruning enough to remove the backdoor also removes capacity that the main task uses. Neurotoxin (Section 2.5.2) challenges the premise more directly, because it places the backdoor in coordinates that benign training rarely changes. Post-aggregation repair also needs clean data at the server, which raises the same objection as for FLTrust.")
F3_ZH=("2.6.4 参照式与符号式过滤\n"
"这一类的假设是：服务器对健康更新长什么样有一个独立的参照。\n"
"FLTrust [35] 假设服务器持有一个小的干净根数据集。服务器在这个数据集上计算它自己的更新，把每个客户端更新缩放到这个更新的长度，并按信任分加权。信任分是客户端更新与服务器更新之间的余弦相似度，在零处被 ReLU 截断，所以背离服务器更新的更新权重为零。\n"
"鲁棒学习率 [36] 不需要外部数据。对每个坐标，它把收到的更新的符号求和。如果这个和的绝对值低于阈值，也就是客户端在方向上不一致，它就把该坐标上学习率的符号反转。模型于是在客户端不一致的地方背离聚合方向，少数派的拉力被主动抵消。\n"
"FLTrust 的根数据集是一个很强的假设。它在恰恰选择联邦学习的场景里往往得不到，因为服务器无法获得有代表性的数据。在异质性之下还有另一个问题。信任分度量的是与根分布的相似度，而不是良性。数据与根分布不同的诚实客户端因此被系统性地惩罚。由此产生的误报率（FPR）是有结构的而不是随机的，这使它成为第 3 章指标意义上的公平性问题。符号式投票在单个坐标的粒度上继承了 2.6.2 节的假设，而异质性使良性客户端之间的符号一致性成为其中最弱的一环。\n"
"2.6.5 聚合后修复\n"
"这一类的假设是：后门与主任务使用网络中可分离的部分。这些防御不过滤更新，而是修复聚合后的模型。Fine-pruning [37] 最初是为集中式训练提出的，它去掉在干净数据上保持休眠的神经元，然后对剩下的网络微调。其理由是：专用于触发器的神经元在触发器不存在时是不活跃的，所以去掉休眠的神经元就去掉了后门，而主任务不受影响。\n"
"这种分离并不完美。剪枝到足以去掉后门，也会去掉主任务所用的容量。Neurotoxin（2.5.2 节）更直接地挑战这个前提，因为它把后门放在良性训练很少改动的坐标里。聚合后修复还需要服务器上有干净数据，这引出与 FLTrust 相同的反对意见。")
cards.append(card("F3","2.6.4、2.6.5","新 tex 2.6.4 与 2.6.5（P4、P5 已 ✔）",F3_ZH,F3_EN,
 [("ok","与你审过的改写相同","按 Q2 没有加「边缘服务器持有干净集」那一句。「第 3 章指标」写成 Chapter 3（不写死节号）。FPR 第一次用术语表，会展开成 False Positive Rate (FPR)。","")]))

# ---------- F4 ----------
F4_EN=("Table 2.4: Defenses against backdoor attacks in FL, grouped by the assumption on which they tell benign updates from malicious ones.\n"
"Class | Representative methods | Assumption | Failure mode\n"
"Norm bounds and noise | norm clipping with noise [28] | malicious updates have a larger norm | the attacker trains within the bound; more noise also lowers main-task accuracy\n"
"Byzantine-robust aggregation | Krum, Multi-Krum, coordinate-wise median, trimmed mean, RFA | benign updates form a cluster, malicious updates are outliers | a backdoor update need not be an outlier; no majority direction under heterogeneity\n"
"Similarity and clustering | FoolsGold, FLAME, DeepSight | " + N("the similarity structure reveals the malicious updates") + " | " + N("attackers create diversity on purpose (CerP); the presupposition of FoolsGold that benign updates differ conflicts with that of the previous class") + "\n"
"Reference-based and sign-based filtering | FLTrust, robust learning rate | the server has an independent reference for a healthy update | needs a root dataset; penalizes honest clients that differ from the reference\n"
"Post-aggregation repair | fine-pruning | the backdoor and the main task use separable parts of the network | pruning also removes capacity of the main task; needs clean data")
F4_ZH=("表 2.4：联邦学习中针对后门攻击的防御，按它们区分良性与恶意更新所依据的假设分组。\n"
"类别 | 代表方法 | 假设 | 失效模式\n"
"范数边界与噪声 | 带噪声的范数裁剪 [28] | 恶意更新的范数更大 | 攻击者在边界内训练；噪声加大也会降低主任务精度\n"
"拜占庭鲁棒聚合 | Krum、Multi-Krum、坐标中位数、截尾均值、RFA | 良性更新成簇，恶意更新是离群点 | 后门更新不必是离群点；异质性下没有多数方向\n"
"相似度与聚类 | FoolsGold、FLAME、DeepSight | " + N("相似结构暴露了恶意更新") + " | " + N("攻击者有意制造多样性（CerP）；FoolsGold 预设良性更新彼此不同，与上一类的预设冲突") + "\n"
"参照式与符号式过滤 | FLTrust、鲁棒学习率 | 服务器对健康更新有独立参照 | 需要根数据集；惩罚与参照不同的诚实客户端\n"
"聚合后修复 | fine-pruning | 后门与主任务使用网络中可分离的部分 | 剪枝也去掉主任务的容量；需要干净数据")
cards.append(card("F4","表 2.4","2.6 末尾的表（P6 已 ✔，四列）",F4_ZH,F4_EN,
 [("M","第三行随 2.6.3 同步改了","与你审过的表相比，只有「相似度与聚类」一行的假设与失效模式改了（黄色）：原来写「良性更新彼此不同，共谋者彼此相像」只适用于 FoolsGold。其余四行不变。表在编译后浮到本节末尾、第 3 章之前，位置没有问题。","")]))
write(sys.argv[1],cards,[])
