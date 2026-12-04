import sys; sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
cards=[]

cards.append(card("A","怎么看这一页（先看这一条）","2.6.1–2.6.5 防御 审读稿",
 "这是新的 <b>2.6 防御</b> 的前五小节：2.6.1 范数边界与噪声、2.6.2 拜占庭鲁棒聚合、2.6.3 相似度与聚类、2.6.4 参照式与符号式过滤、2.6.5 聚合后修复。材料来自旧第 3 章的「The Defence Landscape」（现稿，英文栏照抄 tex 里的文字，所以有些地方读起来别扭，那正是要改的）与上一轮写好的英文底稿（<code>drafts/ch3-part-a-draft.md</code> 3.5）。每张卡：左 = 现稿中文全译，中 = 现稿英文，右 = 我发现的问题，下 = 我建议的改写（英文｜中文）。共 5 张内容卡（P1 = 2.6 开头 + 2.6.1，P2–P5 = 其余四类）加一张总结表卡 P6，3 个问题。\n这一轮的改法：①节首加路线图，并把「按假设分类」的理由说清；②现稿的机翻腔与残句（「positive updates」「conspirators」「subsection{…}」混进正文等）全部重写；③每类防御加一两个<b>公式或一句话白话解释</b>（Krum 的得分式、范数裁剪式），公式后用「Here」交代变量；④失效模式只陈述，不下「所以本文的设定必然失败」的结论——那一论证放在本章后面专门一节；⑤现稿里有三处我认为没有证据的说法已弱化或删去（下面卡里逐条标出）。\n<b>2.6.6 批归一化与 2.6.7 对抗样本</b>：按你之前的安排，等你发这两部分的论文 PDF 再写，本页不含。",
 "（本条无英文。）",
 [("M","这一页里别人论文的描述，我没有读过原文","Sun 等人（范数裁剪）、Krum / Multi-Krum、坐标中位数 / 截尾均值、RFA、FoolsGold、FLAME、DeepSight、FLTrust、鲁棒学习率、Fine-pruning：描述来自现稿与我对这些论文的了解，写得保守，但<b>仓库里没有这些原文</b>，我不能逐句核。核得最少的是 DeepSight 的三个量与 FoolsGold 的「赦免」项。","你若能发这几篇的 PDF，我对着核；不发的话，正文里这些描述保持目前的保守程度，并在 FACTCHECK.md 标「未对原文核」。")]))

# ---------------- P1 ----------------
P1_EN=("Below is an introduction to defense based on assumptions about how each type of defense distinguishes between benign and malicious updates. This organizational approach is deliberate: the arguments in Section [heterogeneity impacts] are not due to poor design of any single mechanism, but rather, under the context studied in this paper, these assumptions themselves become untenable.\n"
"2.6.1 Norm boundary and noise\n"
"Assumption: The norm of malicious updates is greater than that of positive updates. Sun et al. [sun2019can] Before aggregation, each update is clipped to a fixed ℓ<sub>2</sub> boundary, and Gaussian noise can optionally be added, which is a weak form of differential privacy. This defense is low-cost, requires no client-to-client comparison, and can directly offset model replacement, since the impact of the attack comes entirely from magnitude.\n"
"Failure mode. The boundaries are public, or can be inferred from the impact of clipping on the global model. Attackers trained under constraints rather than violating them can retain backdoors within the allowed norm; At this point, the defense only limits the speed of the backdoor implantation, not stops it. Increasing noise to the point where it eliminates backdoors compromises the accuracy of the main task, whereas with heterogeneous data, this appears earlier because the positive updates themselves are large and divergent.")
P1_ZH=("下面是基于「每类防御如何区分良性更新与恶意更新」的假设对防御所做的介绍。这种组织方式是有意为之：[异质性影响一节]中的论证并不是由于任何单一机制的设计不佳，而是在本文所研究的情境下，这些假设本身变得站不住脚。\n"
"2.6.1 范数边界与噪声\n"
"假设：恶意更新的范数大于正向（positive）更新的范数。Sun 等人 [sun2019can] 在聚合之前把每个更新裁剪到一个固定的 ℓ<sub>2</sub> 边界，还可以选择加入高斯噪声，这是一种弱形式的差分隐私。这种防御成本低，不需要客户端之间的比较，并且能直接抵消模型替换，因为这种攻击的影响完全来自幅度。\n"
"失效模式。边界是公开的，或者可以从裁剪对全局模型的影响推断出来。在约束之下训练、而不是违反约束的攻击者，可以把后门保留在允许的范数之内；此时防御只是限制了后门植入的速度，并没有阻止它。把噪声加大到足以消除后门，会损害主任务的精度，而在异质数据下，这一点出现得更早，因为正向更新本身就大而且发散。")
P1_RW_EN=("This section reviews defenses against backdoor attacks in FL. We group them by the assumption on which each one tells benign updates from malicious ones, and not by mechanism. This gives five classes, which Sections 2.6.1 to 2.6.5 present and Table 2.4 summarizes. The grouping is deliberate. A later section of this chapter argues that, in the setting of this thesis, it is these assumptions that fail, and not the design of any single defense. Two further ingredients on which the defenses of the later chapters build, batch normalization statistics and adversarial examples, are introduced at the end of this section.\n"
"2.6.1 Norm Bounds and Noise\n"
"The assumption of this class is that malicious updates have a larger norm than benign updates. Sun et al. [sun2019can] clip every update to a fixed ℓ<sub>2</sub> bound M before aggregation,\n"
"Δ̃<sub>i</sub> = Δ<sub>i</sub> · min(1, M / ‖Δ<sub>i</sub>‖<sub>2</sub>),\n"
"and optionally add Gaussian noise to the aggregate, which is a weak form of differential privacy. Here, Δ<sub>i</sub> = θ<sub>i</sub><sup>(t+1)</sup> − θ<sup>(t)</sup> is the update of client i, that is, the difference between its trained model and the global model it started from, and ‖·‖<sub>2</sub> is the Euclidean length. An update shorter than M is left unchanged, and a longer one is scaled down to length M. The defense is cheap and needs no comparison between clients. It limits model replacement (Section 2.5.2) directly, because that attack draws its influence from magnitude alone.\n"
"The bound is public, or it can be inferred from the effect of clipping on the global model. An attacker that trains under the constraint instead of violating it keeps the backdoor within the allowed norm [pmlr-v108-bagdasaryan20a]. The defense then limits only the speed of implantation. Adding enough noise to remove the backdoor also lowers the accuracy of the main task, and with heterogeneous data this happens earlier, because the benign updates are themselves large and divergent.")
P1_RW_ZH=("本节回顾联邦学习中针对后门攻击的防御。我们按每种防御区分良性更新与恶意更新所依据的假设来分组，而不是按机制分。由此得到五类，2.6.1 至 2.6.5 节依次介绍，表 2.4 作了概括。这样分组是有意的。本章后面有一节论证：在本文的设定下，失效的是这些假设，而不是任何单一防御的设计。后面各章的防御所依赖的另外两个要素——批归一化统计量与对抗样本——在本节末尾介绍。\n"
"2.6.1 范数边界与噪声\n"
"这一类的假设是：恶意更新的范数大于良性更新。Sun 等人 [sun2019can] 在聚合之前把每个更新裁剪到固定的 ℓ<sub>2</sub> 边界 M，\n"
"Δ̃<sub>i</sub> = Δ<sub>i</sub> · min(1, M / ‖Δ<sub>i</sub>‖<sub>2</sub>)，\n"
"并可以选择给聚合结果加高斯噪声，这是一种弱形式的差分隐私。这里，Δ<sub>i</sub> = θ<sub>i</sub><sup>(t+1)</sup> − θ<sup>(t)</sup> 是客户端 i 的更新，即它训练后的模型与它出发时的全局模型之差，‖·‖<sub>2</sub> 是欧氏长度。短于 M 的更新保持不变，更长的被缩放到长度 M。这种防御成本低，不需要客户端之间的比较。它直接限制模型替换（2.5.2 节），因为那种攻击的影响力完全来自幅度。\n"
"边界是公开的，或者可以从裁剪对全局模型的影响推断出来。在约束之下训练、而不是违反约束的攻击者，把后门保持在允许的范数之内 [pmlr-v108-bagdasaryan20a]。防御于是只限制了植入的速度。把噪声加大到足以消除后门，也会降低主任务的精度；在异质数据下这出现得更早，因为良性更新本身就大而且发散。")
cards.append(card("P1","2.6 开头 + 2.6.1 范数边界与噪声","现稿「The Defence Landscape」开头与 Norm boundary and noise 小节",P1_ZH,P1_EN,
 [("M","「positive updates」是错词","整页多处把 benign（良性）写成 positive / 「positive update」，读者会理解成「正向的更新」。机翻遗留。","全部改成 benign。"),
  ("M","开头一句读不通，且有两处措辞问题","「Below is an introduction to defense based on assumptions about how…」不通；「this paper」应为「this thesis」；引用异质性一节写成「Section [sec: NONIIDBAck]」，而那一节在本章之后（旧第 3 章），本章里还没有它。","改成路线图（本节讲什么、五类、表 2.4），并说明论证在「本章后面一节」（不写死节号）。"),
  ("S","范数裁剪没有公式，也没有说清「裁剪」是什么","往届论文每个关键机制配一个式子加「Here」。ℓ<sub>2</sub> 裁剪只需要一行：Δ̃<sub>i</sub> = Δ<sub>i</sub>·min(1, M/‖Δ<sub>i</sub>‖<sub>2</sub>)。我对 Sun 等人的了解是他们叫它 norm difference clipping，并给聚合加弱高斯噪声，与此一致；但没有读原文。","加公式 + Here + 一句白话（短的不动，长的缩到 M）。"),
  ("S","「Sun et al. [..] Before aggregation…」缺动词；「Attackers trained under constraints」","「Sun et al.」后面直接接「Before aggregation」，语法断了。「受约束训练」的攻击指 Bagdasaryan 等人的 constrain-and-scale（2.5.2 已介绍），底稿已补引用。","照底稿改，并让这句回指 2.5.2。"),
  ("C","「失效模式」我没有证据「影响出现得更早」","「异质数据下加噪声的代价出现得更早」是现稿的论断，理由（良性更新本身大而发散）合理，但本仓库没有对这一点的实验（阶段三没有跑范数裁剪）。我保留原句但只保留到「因为…」的因果句，没有加任何数字。","你若想弱化成「可能更早」，在 ✎ 里写。")],
 P1_RW_EN,P1_RW_ZH))

# ---------------- P2 ----------------
P2_EN=("2.6.2 Byzantine robust aggregation\n"
"Assumption: Positive update cluster; Malicious updates are the outlier. Krum [blanchard2017machine] chooses a single update that minimizes the sum of the squared distances of its K−f−2 nearest neighbors, where f limits the number of Byzantine participants and requires K ≥ 2f+3; Multi-Krum averages the m updates with the highest score. Coordinate median and truncated mean [yin2018byzantine] apply robust univariate statistics to each coordinate; RFA [pillutla2022robust] uses geometric median instead of arithmetic mean.\n"
"Failure Modes. There are two distinct issues. First is the mismatch of objectives: these rules are designed to limit the damage arbitrary updates can do to convergence, and they succeed in that regard. However, backdoor updates do not have to be outliers—they can sit entirely within the convex hull of benign updates yet still carry trigger associations because the main task components dominate their geometry. The second issue is that under heterogeneity, benign updates are no longer concentrated, making the idea of a “majority direction” meaningless. Specifically, Krum selects a single client update to represent the whole group, and under non-IID data, it discards most of the information in the federation even without attacks.")
P2_ZH=("2.6.2 拜占庭鲁棒聚合\n"
"假设：正向（positive）更新成簇；恶意更新是离群点。Krum [blanchard2017machine] 选出一个更新，使它到其 K−f−2 个最近邻的距离平方和最小，其中 f 限定拜占庭参与者的数量，并要求 K ≥ 2f+3；Multi-Krum 对得分最高的 m 个更新取平均。坐标中位数与截尾均值 [yin2018byzantine] 对每个坐标施加鲁棒的单变量统计量；RFA [pillutla2022robust] 用几何中位数代替算术平均。\n"
"失效模式。有两个不同的问题。第一是目标不匹配：这些规则被设计成限制任意更新对收敛能造成的损害，而它们在这一点上是成功的。然而，后门更新不必是离群点——它们可以完全位于良性更新的凸包之内，却仍然带有触发器关联，因为主任务的成分主导了它们的几何结构。第二个问题是，在异质性之下，良性更新不再集中，使「多数方向」的概念失去意义。具体地说，Krum 选择单个客户端的更新来代表整个群体，在非独立同分布数据下，即使没有攻击，它也会丢弃联邦中的大部分信息。")
P2_RW_EN=("2.6.2 Byzantine-Robust Aggregation\n"
"The assumption of this class is that benign updates form a cluster and malicious updates are outliers. A Byzantine client is one that may send an arbitrary update. Krum [blanchard2017machine] scores each of the K received updates by the sum of squared distances to its K−f−2 nearest neighbors,\n"
"s(i) = Σ<sub>j ∈ N<sub>i</sub></sub> ‖Δ<sub>i</sub> − Δ<sub>j</sub>‖<sub>2</sub><sup>2</sup>,\n"
"and selects the update with the smallest score. Here, N<sub>i</sub> is the set of the K−f−2 updates closest to Δ<sub>i</sub>, and f is the assumed maximal number of Byzantine clients, for which the rule requires K ≥ 2f+3. An update in the middle of a dense group has a small score, and an isolated one has a large score. Multi-Krum averages the m updates with the smallest scores instead of taking one. The coordinate-wise median and the trimmed mean [yin2018byzantine] apply a robust statistic to each coordinate separately: the median takes the middle value, and the trimmed mean discards the largest and the smallest values before averaging. RFA [pillutla2022robust] replaces the arithmetic mean by the geometric median, the point with the smallest total distance to all updates. The coordinate-wise median is the defense that we use as a baseline in Chapter 4.\n"
"These rules have two failure modes. The first is a mismatch of goals. They limit the damage that arbitrary updates can do to convergence, and they succeed at that. A backdoor update, however, does not have to be an outlier. It can look like a benign update in every respect that these rules measure and still carry the trigger association, because the components of the main task dominate its geometry. The second is heterogeneity. When benign updates are spread out, a majority direction no longer exists. Krum then selects one client to represent the federation, and under non-IID data it discards most of the information even without an attack.")
P2_RW_ZH=("2.6.2 拜占庭鲁棒聚合\n"
"这一类的假设是：良性更新成簇，恶意更新是离群点。拜占庭客户端是指可能发送任意更新的客户端。Krum [blanchard2017machine] 对收到的 K 个更新各打一个分，得分是它到其 K−f−2 个最近邻的距离平方和，\n"
"s(i) = Σ<sub>j ∈ N<sub>i</sub></sub> ‖Δ<sub>i</sub> − Δ<sub>j</sub>‖<sub>2</sub><sup>2</sup>，\n"
"并选出得分最小的更新。这里，N<sub>i</sub> 是离 Δ<sub>i</sub> 最近的 K−f−2 个更新的集合，f 是假设的拜占庭客户端数量上限，该规则要求 K ≥ 2f+3。位于一个密集群中间的更新得分小，孤立的更新得分大。Multi-Krum 不是只取一个，而是对得分最小的 m 个更新取平均。坐标中位数与截尾均值 [yin2018byzantine] 对每个坐标分别施加一个鲁棒统计量：中位数取中间值，截尾均值先去掉最大和最小的值再取平均。RFA [pillutla2022robust] 用几何中位数代替算术平均，即到所有更新的总距离最小的那个点。坐标中位数是我们在第 4 章中用作基线的防御。\n"
"这些规则有两种失效模式。第一是目标不匹配。它们限制任意更新对收敛能造成的损害，在这一点上是成功的。然而，后门更新不必是离群点。它可以在这些规则所度量的每一方面都像良性更新，却仍然带有触发器关联，因为主任务的成分主导了它的几何结构。第二是异质性。当良性更新分散开时，多数方向不再存在。Krum 于是选择一个客户端来代表整个联邦，在非独立同分布数据下，即使没有攻击，它也会丢弃大部分信息。")
cards.append(card("P2","2.6.2 拜占庭鲁棒聚合","现稿 Byzantine robust aggregation 小节",P2_ZH,P2_EN,
 [("M","「convex hull（凸包）」我没有证据，已弱化","现稿说后门更新「完全位于良性更新的凸包之内」。凸包是一个具体的几何断言（每个后门更新都是良性更新的凸组合），没有人证明过，本仓库也没有测。底稿已改成「看上去像良性更新」。我进一步改成「在这些规则所度量的每一方面」，只说这些规则看不出区别，不说几何上在凸包里。","照改写；你若坚持保留凸包，请给出处。"),
  ("M","Multi-Krum：「highest score（得分最高）」方向写反","Krum 的得分是距离和，<b>越小越好</b>。现稿写「得分最高的 m 个」读起来像取离群最远的。底稿改成「得分最小」。","改。"),
  ("M","「truncated mean」应为 trimmed mean","Yin 等人的术语是 trimmed mean（截尾均值）。现稿也漏了对「坐标中位数」「几何中位数」的白话解释。","改，并各加一个从句。"),
  ("S","Krum 缺公式；K、f 没有交代","照往届论文，加得分式 + Here。K = 本轮收到的更新数；K ≥ 2f+3 是 Krum 原文的条件（2f+2 &lt; K），我对原文的了解与此一致，但没读全文。","加。"),
  ("S","末尾加一句：坐标中位数是本文的基线","提纲写了「坐标中位数是本文的基线（4.3.6），其余说明为何不用」。我只加了前半句（指向第 4 章，不写死节号）；为何不用其他几种，我没有已核实的理由文字，不替你编。见问题 1。","问题 1。")],
 P2_RW_EN,P2_RW_ZH))

# ---------------- P3 ----------------
P3_EN=("2.6.3 Similarity and Clustering\n"
"Assumption: Benign updates are dissimilar from each other because each client’s data is unique; conspirators are similar to each other because they share objectives.\n"
"FoolsGold [fung2020limitations] is a typical example. It keeps track of each client’s historical aggregated updates, calculates pairwise cosine similarities between these histories, and reduces the learning rate of clients whose updates repeatedly resemble each other while retaining the learning rate of clients contributing unique directions. A forgiveness term readjusts the similarity scores to limit penalizing honest clients that happen to resemble the attackers.\n"
"FLAME [nguyen2022flame] combines three layers: HDBSCAN clustering on pairwise cosine distances, with a minimum cluster size of K/2+1 to ensure clusters are kept under the assumption that malicious clients are less than half composed of benign models; clipping surviving updates to the median ℓ<sub>2</sub> norm; and adding noise calibrated to that boundary.\n"
"DeepSight [rieger2022deepsight] enriches the feature space rather than the process, clustering on three statistics simultaneously—pairwise cosine distances, normalized update energy of output layer neurons, and differences in client model predictions compared to the global model on random inputs—and accepts or rejects the entire cluster based on the proportion of members flagged as suspicious by a threshold classifier.\n"
"Failure mode. This family is directly targeted by CerP, which adds pairs of dissimilarities to attacker targets, thereby creating the diversity desired by defense. More fundamentally, the assumption here is a logical negation of the Section 2.6.2 assumption: Krum requires positive updates to be tightly clustered, while FoolsGold requires them to be tightly clustered. Both are described as the nature of the same group. This is not a contradiction in the literature, but rather that both are agents of an unmeasured quantity, and Section [heterogeneity impacts] argues that heterogeneity determines which agent (if any) holds. subsection{Reference-based and symbol-based filtering}")
P3_ZH=("2.6.3 相似度与聚类\n"
"假设：良性更新彼此不相似，因为每个客户端的数据是独特的；共谋者彼此相似，因为它们共享目标。\n"
"FoolsGold [fung2020limitations] 是一个典型例子。它记录每个客户端的历史聚合更新，计算这些历史之间两两的余弦相似度，并降低那些更新反复彼此相像的客户端的学习率，同时保留那些贡献独特方向的客户端的学习率。一个宽恕项重新调整相似度得分，以限制惩罚那些碰巧与攻击者相像的诚实客户端。\n"
"FLAME [nguyen2022flame] 结合了三层：对两两余弦距离做 HDBSCAN 聚类，最小簇大小为 K/2+1，以保证在恶意客户端不到一半的假设下被保留的簇由良性模型组成；把幸存的更新裁剪到中位数 ℓ<sub>2</sub> 范数；并加入按该边界校准的噪声。\n"
"DeepSight [rieger2022deepsight] 丰富的是特征空间而不是流程，它同时在三个统计量上聚类——两两余弦距离、输出层神经元的归一化更新能量，以及客户端模型相对于全局模型在随机输入上的预测差异——并根据被阈值分类器标为可疑的成员所占比例，接受或拒绝整个簇。\n"
"失效模式。这一类防御被 CerP 直接针对，它给攻击者的目标加上成对的相异性，从而制造出防御所期望的多样性。更根本的是，这里的假设是 2.6.2 节假设的逻辑否定：Krum 要求正向更新紧密成簇，而 FoolsGold 要求它们紧密成簇。两者都被描述为同一群体的性质。这在文献里并不矛盾，而是二者都是一个未被度量的量的代理，而[异质性影响一节]论证了异质性决定哪一个代理（如果有的话）成立。subsection{Reference-based and symbol-based filtering}")
P3_RW_EN=("2.6.3 Similarity and Clustering\n"
"The assumption of this class is that benign updates differ from each other, because the data of each client are unique, and that colluders resemble each other, because they share an objective.\n"
"FoolsGold [fung2020limitations] keeps for each client the sum of its past updates and computes the pairwise cosine similarities between these histories. It lowers the learning rate of clients whose histories keep resembling each other and keeps the rate of clients that contribute unique directions. A pardoning term rescales the similarity scores so that an honest client that happens to resemble an attacker is not penalized as much.\n"
"FLAME [nguyen2022flame] combines three steps. It clusters the updates with HDBSCAN, a density-based clustering method, on pairwise cosine distances, with a minimum cluster size of K/2+1. An accepted cluster therefore contains more than half of the updates, and under the assumption that fewer than half of the clients are malicious it consists mostly of benign models. FLAME then clips the surviving updates to the median ℓ<sub>2</sub> norm and adds noise that is calibrated to this bound.\n"
"DeepSight [rieger2022deepsight] enriches the feature space instead of the procedure. It clusters on three quantities at once: pairwise cosine distances, the normalized update energies of the neurons of the output layer, and the differences between the predictions of a client model and of the global model on random inputs. A threshold classifier flags suspicious models, and a whole cluster is rejected if the share of flagged members exceeds a threshold.\n"
"CerP (Section 2.5.2) attacks this family directly. It adds a term that keeps the poisoned models of the colluders from being too similar to each other, and so it creates the diversity that the defense expects from benign clients. The assumption of this class also conflicts with the one in Section 2.6.2. Krum assumes that benign updates lie close together, while FoolsGold assumes that they point in different directions. Both statements describe the same population. They do not contradict each other in the literature, because each is a proxy for a quantity that neither measures, namely how heterogeneous the clients are. A later section of this chapter argues that heterogeneity decides which proxy, if any, holds.")
P3_RW_ZH=("2.6.3 相似度与聚类\n"
"这一类的假设是：良性更新彼此不同，因为每个客户端的数据是独特的；共谋者彼此相像，因为它们共享一个目标。\n"
"FoolsGold [fung2020limitations] 为每个客户端保存它过去更新的总和，并计算这些历史之间两两的余弦相似度。它降低那些历史反复彼此相像的客户端的学习率，保留那些贡献独特方向的客户端的学习率。一个赦免项重新缩放相似度得分，使得碰巧与攻击者相像的诚实客户端不至于受到同样重的惩罚。\n"
"FLAME [nguyen2022flame] 结合了三个步骤。它对两两余弦距离用 HDBSCAN（一种基于密度的聚类方法）对更新聚类，最小簇大小为 K/2+1。因此，被接受的簇包含超过一半的更新，在恶意客户端不到一半的假设下，它主要由良性模型组成。FLAME 随后把幸存的更新裁剪到中位数 ℓ<sub>2</sub> 范数，并加入按这个边界校准的噪声。\n"
"DeepSight [rieger2022deepsight] 丰富的是特征空间而不是流程。它同时在三个量上聚类：两两余弦距离、输出层神经元的归一化更新能量，以及客户端模型与全局模型在随机输入上的预测差异。一个阈值分类器标出可疑模型，如果被标记的成员所占比例超过阈值，整个簇被拒绝。\n"
"CerP（2.5.2 节）直接攻击这一类防御。它加入一项，使共谋者的投毒模型彼此不至于太相似，从而制造出防御期望良性客户端具有的那种多样性。这一类的假设也与 2.6.2 节中的假设冲突。Krum 假设良性更新彼此靠得近，而 FoolsGold 假设它们指向不同方向。两种说法描述的是同一个群体。它们在文献中并不互相矛盾，因为各自都是一个二者都没有度量的量的代理，这个量就是客户端有多异质。本章后面有一节论证：异质性决定哪一个代理（如果有的话）成立。")
cards.append(card("P3","2.6.3 相似度与聚类","现稿 Similarity and Clustering 小节",P3_ZH,P3_EN,
 [("M","现稿把 FoolsGold 的假设写成与 Krum 的「一样」，自相矛盾","现稿：「Krum requires positive updates to be tightly clustered, while FoolsGold requires them to be tightly clustered」——两边写成了同一句话，而本段的论点正是二者相反。FoolsGold 要求良性更新<b>彼此不同</b>（指向不同方向）。底稿已改正。另外「logical negation（逻辑否定）」过强：两条假设不是互相的否定，而是互不相容的代理；我改成「冲突」。","照底稿改。"),
  ("M","正文里混进了残句「subsection{Reference-based and symbol-based filtering}」","这是 tex 里一个没写完的标题漏进了段末（第 83 行），会直接印在书里。","删。"),
  ("M","FLAME 一句的因果写反了","「最小簇大小 K/2+1，以保证……恶意客户端不到一半的假设下被保留的簇由良性模型组成」读不通。意思是：簇大小要超过一半，所以被接受的簇里多数是良性的（在恶意不过半的前提下）。底稿改成这个意思。","照改。"),
  ("M","「CerP adds pairs of dissimilarities to attacker targets」不通","CerP 在 2.5.2 已介绍：约束之一是各共谋者的投毒模型彼此不要太相似。这里改成「加一项使共谋者的投毒模型彼此不至于太相似」，并回指 2.5.2。我的依据是对 CerP 摘要的记忆，没有原文。","照改。"),
  ("S","术语第一次出现缺白话","HDBSCAN 加一个从句（基于密度的聚类）；「conspirators」换成「colluders」（2.5.2 已解释）；「forgiveness」→「pardoning」（FoolsGold 论文用语，我记得是 pardoning，没有核）。","照改。"),
  ("C","DeepSight 的三个量是我最没把握的一段","现稿与底稿都写「余弦距离、输出层神经元的归一化更新能量、客户端与全局模型在随机输入上预测的差异」。我对 DeepSight 的记忆（DDifs / NEUPs / 余弦距离、阈值分类器）与此大体一致，但没有原文，不能说「核过」。","你若能发 DeepSight 的 PDF，我对着核。")],
 P3_RW_EN,P3_RW_ZH))

# ---------------- P4 ----------------
P4_EN=("2.6.4 Reference-based and symbol-based filtering\n"
"Assumption: The server has independent references to the appearance of healthy updates.\n"
"FLTrust [cao2020fltrust] Suppose the server holds a small clean root dataset, calculates its own updates, and after normalizing all updates to the common amplitude, assigns each client a trust score, which is given by the ReLU-truncated cosine similarity between client and server updates. Robust Learning Rate Method [ozdayi2021defending]. No external data is required: for each parameter dimension, it sums the received updated symbols. If the consistency is below the threshold, it reverses the learning rate symbol in that dimension, causing the minority's pulling direction to be actively canceled.\n"
"Failure mode. FLTrust's root dataset is a strong assumption, which happens to occur in scenarios where federated learning is chosen—where the server cannot obtain representative data. Worse still, under heterogeneity, trust scores measure similarity to the root distribution rather than benevolence, so honest clients whose data differs from the root distribution are systematically penalized—this is a structured, not random FPR, thus a fairness issue in the sense of the [metrics] section. The symbol-based approach inherits most assumptions at a single coordinate granularity in the Section 2.6.2 section, while heterogeneity makes benign sign consistency the weakest.")
P4_ZH=("2.6.4 参照式与符号式过滤\n"
"假设：服务器拥有关于健康更新长什么样的独立参照。\n"
"FLTrust [cao2020fltrust] 假设服务器持有一个小的干净根数据集，计算它自己的更新，并在把所有更新归一化到共同幅度之后，给每个客户端分配一个信任分，信任分由客户端更新与服务器更新之间经 ReLU 截断的余弦相似度给出。鲁棒学习率方法 [ozdayi2021defending]。不需要外部数据：对每个参数维度，它把收到的更新的符号求和。如果一致性低于阈值，它就把该维度上的学习率符号反转，使少数派的拉动方向被主动抵消。\n"
"失效模式。FLTrust 的根数据集是一个很强的假设，而它恰好出现在选择联邦学习的场景里——在那里服务器无法获得有代表性的数据。更糟的是，在异质性之下，信任分度量的是与根分布的相似度而不是善意，所以数据与根分布不同的诚实客户端被系统性地惩罚——这是一种有结构的、而非随机的误报率，因而是[指标]一节意义上的公平性问题。符号式方法在单个坐标的粒度上继承了 2.6.2 节中的大部分假设，而异质性使良性符号一致性成为其中最弱的一环。")
P4_RW_EN=("2.6.4 Reference-Based and Sign-Based Filtering\n"
"The assumption of this class is that the server has an independent reference for what a healthy update looks like.\n"
"FLTrust [cao2020fltrust] assumes that the server holds a small clean root dataset. The server computes its own update on this dataset, scales every client update to the length of this update, and weights it by a trust score. The score is the cosine similarity between the client update and the server update, truncated at zero by a ReLU, so that an update pointing away from the server update gets weight zero.\n"
"The robust learning rate [ozdayi2021defending] needs no external data. For each coordinate, it sums the signs of the updates that it receives. If the absolute value of this sum is below a threshold, which means that the clients disagree on the direction, it reverses the sign of the learning rate in that coordinate. The model then moves away from the aggregate direction where the clients disagree, and the pull of a minority is actively cancelled.\n"
"The root dataset of FLTrust is a strong assumption. It is often unavailable in exactly the settings in which FL is chosen, because the server cannot obtain representative data. Under heterogeneity there is a further problem. The trust score measures the similarity to the root distribution and not benignity. Honest clients whose data differ from the root distribution are therefore penalized systematically. The resulting false positive rate is structured and not random, which makes it a fairness problem in the sense of the metrics in Chapter 3. Sign-based voting inherits the assumptions of Section 2.6.2 at the granularity of a single coordinate, and heterogeneity makes the sign agreement among benign clients the weakest of them.")
P4_RW_ZH=("2.6.4 参照式与符号式过滤\n"
"这一类的假设是：服务器对健康更新长什么样有一个独立的参照。\n"
"FLTrust [cao2020fltrust] 假设服务器持有一个小的干净根数据集。服务器在这个数据集上计算它自己的更新，把每个客户端更新缩放到这个更新的长度，并按信任分加权。信任分是客户端更新与服务器更新之间的余弦相似度，在零处被 ReLU 截断，所以背离服务器更新的更新权重为零。\n"
"鲁棒学习率 [ozdayi2021defending] 不需要外部数据。对每个坐标，它把收到的更新的符号求和。如果这个和的绝对值低于阈值，也就是客户端在方向上不一致，它就把该坐标上学习率的符号反转。模型于是在客户端不一致的地方背离聚合方向，少数派的拉力被主动抵消。\n"
"FLTrust 的根数据集是一个很强的假设。它在恰恰选择联邦学习的场景里往往得不到，因为服务器无法获得有代表性的数据。在异质性之下还有另一个问题。信任分度量的是与根分布的相似度，而不是良性。数据与根分布不同的诚实客户端因此被系统性地惩罚。由此产生的误报率是有结构的而不是随机的，这使它成为第 3 章指标意义上的公平性问题。符号式投票在单个坐标的粒度上继承了 2.6.2 节的假设，而异质性使良性客户端之间的符号一致性成为其中最弱的一环。")
cards.append(card("P4","2.6.4 参照式与符号式过滤","现稿 Reference-based and sign-based filtering 小节",P4_ZH,P4_EN,
 [("M","标题与行文有「symbol」误译","「symbol-based」「updated symbols」「symbol」都是 sign（符号，正负号）的误译；读者会以为是别的东西。","全部改成 sign。"),
  ("M","「FLTrust [..] Suppose the server holds…」「Robust Learning Rate Method [..].」是残句","两处都缺主语或谓语，鲁棒学习率一句只剩名词。","重写成完整的句子。"),
  ("S","「ReLU 截断」「归一化到共同幅度」对读者不够清楚","加一个从句：背离服务器更新的更新权重为零；每个更新被缩放到服务器更新的长度。这与我对 FLTrust 的了解一致（没读全文）。","加。"),
  ("S","「公平性问题」指向旧第 3 章的指标一节","旧稿写「in the sense of Section [metrics]」，指向第 3 章 3.3。改成「第 3 章的指标」，不写死节号。","照改。"),
  ("C","底稿里还有一句「本文每个边缘服务器持有一个小干净集」，我没放进改写","底稿这一节末尾加了一句：「在本文的系统模型中，每个边缘服务器持有一个小干净集（3.10 节）。这使参照数据集比平面部署更合理，但公平性问题仍在。」你在 2.4 的批注（系统相关内容应写在下一章）已经给了方向，我倾向删；但这是提纲里写明「等作者定去留」的一句。","问题 2。")],
 P4_RW_EN,P4_RW_ZH))

# ---------------- P5 ----------------
P5_EN=("2.6.5 Post-remittance\n"
"Assumption: backdoor and primary task functions occupy separable parts of the network. This family does not filter updates, but instead fixes the aggregated model. Pruning [liu2018fine] removes neurons that remain silent on clean data and then fine-tunes the remaining parts. The rationale is that neurons dedicated to the trigger are inactive when the trigger is absent.\n"
"Failure mode. The separation is not perfect, and aggressively pruning enough to remove the backdoor also removes capacity used for the primary task. Neurotoxin more directly refutes this premise: it places the backdoor in low-magnitude coordinates that are structurally indistinguishable from parameters unused by the main task. Post-hoc repair also requires the server to have clean data, thus facing the same objections as those raised against FLTrust.")
P5_ZH=("2.6.5 汇款之后（Post-remittance）\n"
"假设：后门与主任务的功能占据网络中可分离的部分。这一类防御不过滤更新，而是修复聚合后的模型。剪枝 [liu2018fine] 去掉在干净数据上保持沉默的神经元，然后对剩余部分微调。其理由是：专用于触发器的神经元在触发器不存在时是不活跃的。\n"
"失效模式。这种分离并不完美，激进地剪枝到足以去掉后门，也会去掉主任务所用的容量。Neurotoxin 更直接地反驳了这个前提：它把后门放在低幅度的坐标里，这些坐标在结构上与主任务未使用的参数无法区分。事后修复还要求服务器拥有干净数据，因而面临与针对 FLTrust 的反对意见相同的反对意见。")
P5_RW_EN=("2.6.5 Post-Aggregation Repair\n"
"The assumption of this class is that the backdoor and the main task use separable parts of the network. These defenses do not filter updates but repair the aggregated model. Fine-pruning [liu2018fine], which was proposed for centralized training, removes the neurons that stay dormant on clean data and then fine-tunes the remaining network. The reasoning is that neurons dedicated to the trigger are inactive when the trigger is absent, so that removing the dormant neurons removes the backdoor and leaves the main task intact.\n"
"The separation is imperfect. Pruning enough to remove the backdoor also removes capacity that the main task uses. Neurotoxin (Section 2.5.2) challenges the premise more directly, because it places the backdoor in coordinates that benign training rarely changes. Post-aggregation repair also needs clean data at the server, which raises the same objection as for FLTrust.")
P5_RW_ZH=("2.6.5 聚合后修复\n"
"这一类的假设是：后门与主任务使用网络中可分离的部分。这些防御不过滤更新，而是修复聚合后的模型。Fine-pruning [liu2018fine] 最初是为集中式训练提出的，它去掉在干净数据上保持休眠的神经元，然后对剩下的网络微调。其理由是：专用于触发器的神经元在触发器不存在时是不活跃的，所以去掉休眠的神经元就去掉了后门，而主任务不受影响。\n"
"这种分离并不完美。剪枝到足以去掉后门，也会去掉主任务所用的容量。Neurotoxin（2.5.2 节）更直接地挑战这个前提，因为它把后门放在良性训练很少改动的坐标里。聚合后修复还需要服务器上有干净数据，这引出与 FLTrust 相同的反对意见。")
cards.append(card("P5","2.6.5 聚合后修复","现稿 Post-remittance 小节",P5_ZH,P5_EN,
 [("M","标题「Post-remittance」是误译","remittance 是「汇款」。原意是 post-aggregation repair（聚合后修复）；正文里又写成 post-hoc repair，三处叫法不一致。","统一为 post-aggregation repair。"),
  ("M","「结构上与主任务未使用的参数无法区分」没有证据，已删","这是现稿对 Neurotoxin 的一句强断言。Neurotoxin 的论点（据我对摘要的记忆）是：把后门放在良性训练很少更新的坐标里，所以不容易被后续良性训练覆盖；它并没有（据我所知）说这些坐标在结构上与未用参数不可区分。底稿已删，我也不写。<b>没有原文。</b>","照底稿删；改成「良性训练很少改动的坐标」，并回指 2.5.2。"),
  ("S","「Pruning」没有说是哪篇、什么场景","[liu2018fine] 的方法叫 Fine-pruning，最初针对集中式训练的后门；底稿已补。","加。"),
  ("S","「汇款后」那一句的因果缺失","「理由是触发器专用神经元在无触发器时不活跃」后应接结论：所以去掉休眠神经元就去掉后门。补一个从句。","加。")],
 P5_RW_EN,P5_RW_ZH))

# ---------------- P6 table ----------------
P6_EN=("（现稿没有这张表。）")
P6_ZH=("（现稿没有这张表。）")
P6_RW_EN=("Table 2.4: Defenses against backdoor attacks in FL, grouped by the assumption on which they tell benign updates from malicious ones.\n"
"Class | Representative methods | Assumption | Failure mode\n"
"Norm bounds and noise | norm clipping with noise [sun2019can] | malicious updates have a larger norm | the attacker trains within the bound; more noise also lowers main-task accuracy\n"
"Byzantine-robust aggregation | Krum, Multi-Krum, coordinate-wise median, trimmed mean, RFA | benign updates form a cluster, malicious updates are outliers | a backdoor update need not be an outlier; no majority direction under heterogeneity\n"
"Similarity and clustering | FoolsGold, FLAME, DeepSight | benign updates differ, colluders resemble each other | attackers create diversity on purpose (CerP); conflicts with the assumption of the previous class\n"
"Reference-based and sign-based filtering | FLTrust, robust learning rate | the server has an independent reference for a healthy update | needs a root dataset; penalizes honest clients that differ from the reference\n"
"Post-aggregation repair | fine-pruning | backdoor and main task use separable parts of the network | pruning also removes capacity of the main task; needs clean data")
P6_RW_ZH=("表 2.4：联邦学习中针对后门攻击的防御，按它们区分良性与恶意更新所依据的假设分组。\n"
"类别 | 代表方法 | 假设 | 失效模式\n"
"范数边界与噪声 | 带噪声的范数裁剪 [sun2019can] | 恶意更新的范数更大 | 攻击者在边界内训练；噪声加大也会降低主任务精度\n"
"拜占庭鲁棒聚合 | Krum、Multi-Krum、坐标中位数、截尾均值、RFA | 良性更新成簇，恶意更新是离群点 | 后门更新不必是离群点；异质性下没有多数方向\n"
"相似度与聚类 | FoolsGold、FLAME、DeepSight | 良性更新彼此不同，共谋者彼此相像 | 攻击者有意制造多样性（CerP）；与上一类的假设冲突\n"
"参照式与符号式过滤 | FLTrust、鲁棒学习率 | 服务器对健康更新有独立参照 | 需要根数据集；惩罚与参照不同的诚实客户端\n"
"聚合后修复 | fine-pruning | 后门与主任务使用网络中可分离的部分 | 剪枝也去掉主任务的容量；需要干净数据")
cards.append(card("P6","五类防御一览表（表 2.4）","提纲 2.7 末尾的可选表（现稿没有）",
 "（现稿没有这张表。）\n本卡右栏与下面的改写是新写的。表里每一格都是上面 P1–P5 改写里已经有的内容，没有新增断言；是否要「本文是否使用」一列见问题 3。",
 "(No table in the current text.)",
 [("S","往届论文在相关工作末尾有一张一览表","STYLE 9.7 的建议：节末一张表，让读者一眼看到每类的假设与失效。五行四列、半页。","问题 3 决定列。"),
  ("C","「本文是否使用」一列我没放","提纲写「五类防御一览：假设、失效模式、本文是否使用」。「本文是否使用」我能确认的只有：坐标中位数是第 4 章基线、边缘参照过滤与加固在第 4 章，其余没有明确说明。放这一列要你给每一行的答案。","问题 3。")],
 P6_RW_EN,P6_RW_ZH))

QS=[
 dict(id="Q1",title="问题 1：2.6.2 末尾要不要写「坐标中位数是本文基线」",
  why="<b>背景</b>：提纲写着「坐标中位数是本文的基线（第 4 章），其余几种说明为何不用」。第 2 章是文献回顾，按你在 2.4 的批注（系统相关内容放下一章），「为何不用」的理由更适合放在第 4 章基线一节。但读者读到五类防御时，知道哪一个后来会出场，往届论文通常会有一句交代。<b>三个办法</b>：(a) 只加一句「坐标中位数是我们在第 4 章中用作基线的防御」，理由留给第 4 章（我的改写已是这样，我倾向）；(b) 加这一句 + 一两句「为何不用其他几种」——但我没有已核实的理由文字，要你来给；(c) 一句都不加，第 2 章只讲文献。",
  opts=[dict(v="one",t="(a) 只加一句，理由留给第 4 章",rec=True),dict(v="why",t="(b) 加这一句 + 为何不用其他几种（我在 ✎ 里等你的理由）"),dict(v="none",t="(c) 不加")]),
 dict(id="Q2",title="问题 2：2.6.4 末尾那句「本文每个边缘服务器持有一个小干净集」留不留",
  why="<b>背景</b>：底稿在 2.6.4（参照式过滤）末尾加了一句：本文系统里每个边缘服务器持有一个小干净集，所以参照数据比平面部署更合理，但公平性问题仍在。这句话把后文（边缘参照过滤）引出来，但它描述的是<b>本文自己的系统</b>。你在 2.4 的批注说过「our system 的内容应该写在下一章」。<b>两个办法</b>：(a) 删去，第 2 章里不出现本文系统，这句话放到第 3 章或第 4 章对应位置（我倾向）；(b) 保留，作为 2.6.4 的最后一句，用「本文」引出但不展开。",
  opts=[dict(v="drop",t="(a) 删去，放到后面章节",rec=True),dict(v="keep",t="(b) 保留在 2.6.4 末尾")]),
 dict(id="Q3",title="问题 3：要不要放表 2.4（五类防御一览），以及放哪几列",
  why="<b>背景</b>：提纲里这张表标「可选」。往届论文常在相关工作末尾放一张一览表。P6 的改写是四列：类别、代表方法、假设、失效模式（内容全部来自上面五段，没有新断言）。「本文是否使用」一列需要你逐行给答案，而且它说的是本文自己的选择，同样可以放到第 4 章。<b>三个办法</b>：(a) 放，四列（我倾向）；(b) 放，四列 + 「本文是否使用」，你在 ✎ 里给每行的答案；(c) 不放。",
  opts=[dict(v="four",t="(a) 放，四列",rec=True),dict(v="five",t="(b) 放，加一列「本文是否使用」"),dict(v="none",t="(c) 不放")])
]
import sys as _s
write(_s.argv[1] if len(_s.argv)>1 else "<输出目录>/data.js",cards,QS)
print(len(cards))
