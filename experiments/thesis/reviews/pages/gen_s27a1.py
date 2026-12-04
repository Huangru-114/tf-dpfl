import sys; sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
cards = []

cards.append(card("A", "怎么看这一页（先看这一条）", "2.7 异质性与分层 审读稿（旧 3.3 节搬到第 2 章）",
 "这是新的 <b>2.7 节</b>：<b>异质性与分层如何动摇 2.6 里五类防御的假设</b>。2.6.3 末尾和 2.6 开头各答应过一句「本章后面有一节论证……」，这一节就是兑现那两句。\n材料：现稿第 3 章的「Impacts of Heterogeneity and Hierarchy Architecture on Backdoor Defenses」（<code>03_adversary.tex</code> 第 55–76 行，439 字，四条机制），加上草稿 3.6 里你 12-03 定过「缩成一段保留」的<b>分层</b>一段（现稿 tex 里没有，我放在 P5 左栏供对照）。\n结构：P1 开头 + 机制一「可分性丧失」；P2 机制二「处方互相矛盾」；P3 机制三「异质性成为掩护」；P4 机制四「公平」+ 收尾；P5 分层一段。三个问题。\n我这次按你上一轮的两条原则处理旧稿：<b>不留没有出处的一般性断言，不用没有人用过的词</b>。结果是旧稿里不少句子被删或改成「逻辑上的推论」，在每张卡的审稿意见里逐条写明。<mark>新写的论证句都是从各防御已写明的假设推出来的；外部引用只有 4 处：CCS、Zawad 等、Edge-case、Kairouz 等。</mark>\n式号、节号编译后以 PDF 为准；这一节我暂称 2.7，原「Related Work」会顺延成 2.8，等 2.8–2.9 重排时一起定。",
 "（本条无英文。）",
 [("M", "Zawad 等与 Kairouz 等两处我只见过摘要 / 摘要级要点", "Zawad 等（AAAI 2021）：我读了 AAAI 页面的摘要；Kairouz 等（《联邦学习的进展与开放问题》）：我只见到它「开放问题」列表里的一句，没有读正文。所以这两处的措辞都写成「据其摘要 / 它指出」，不引更多。原文不在容器里。", "问题 1 决定怎么处理。"),
  ("M", "Edge-case、Krum、FoolsGold 的描述沿用 2.5.2 与 2.6.2–2.6.3 已写好的句子", "它们是你已经审过的（那些页面的 M 项里已经标过「没读原文」）；本节没有新增对这些论文的断言。", ""),
  ("C", "这一节的论断强度要和 2.6 两处前向承诺一致", "2.6 开头现在写「本章后面有一节论证：在本文的设定下，失效的是这些假设」；2.6.3 末尾写「本章后面有一节论证：在本文设定下，异质性的程度决定这两种预设中哪一种更接近事实」。我把这一节写成「由防御设计推出的论证，不是测量」，它撑不起「在本文设定下确实失效」。你选哪种见问题 2。", "")]))

# ---------------- P1 ----------------
P1_OLD_EN = ("Each defense in Section 2.6 is based on the claim that benign updates perform well as a group under some metric. Data heterogeneity fundamentally undermines this claim, and it does so through four different mechanisms.\n"
"Loss of separability.\n"
"Under IID data, benign updates form tight clusters, and any deviation is informative. As local distribution differences increase, the dispersion of benign groups also increases, until the distance from a malicious update to the benign centroid is no longer greater than the distance between two benign updates. Detection is a hypothesis test, and the two distributions start to overlap: at a fixed TPR, FPR rises, and no threshold choice can restore separability because the information is no longer present in the statistics. Empirical studies confirm that the robustness of federated learning under attacks strongly depends on the degree of heterogeneity [zawad2021curse].")
P1_OLD_ZH = ("2.6 节中的每一种防御都基于这样一个主张：良性更新作为一个群体，在某种度量下表现良好。数据异质性从根本上动摇了这个主张，并且是通过四种不同的机制做到的。\n"
"可分性丧失。\n"
"在 IID 数据下，良性更新形成紧密的簇，任何偏离都携带信息。随着本地分布差异增大，良性群体的离散程度也随之增大，直到恶意更新到良性质心的距离不再大于两个良性更新之间的距离。检测是一种假设检验，两个分布开始重叠：在固定的 TPR 下，FPR 上升，而且任何阈值的选择都无法恢复可分性，因为信息已不再存在于统计量之中。实证研究证实，联邦学习在攻击下的鲁棒性强烈依赖于异质性的程度 [zawad2021curse]。")
P1_RW_EN = ("2.7 Heterogeneity and Hierarchy Under the Defense Assumptions\n"
"Each class of defenses in Section 2.6 assumes that benign updates behave as a group in some respect: they are small, they lie close together, they differ from each other, or they resemble a reference. This section asks what becomes of these assumptions when the data of the clients are heterogeneous (Section 2.2) and when the system is hierarchical (Section 2.4). It describes four mechanisms for heterogeneity and one for the hierarchy. They are arguments from the design of the defenses and not measurements. Chapters 4 and 5 report how the defenses behave in the setting of this thesis.\n"
"Loss of separability. A defense that filters updates can be seen as giving every update a score, for example its distance to the other updates, and flagging the updates whose score lies outside the range that benign updates take. If the benign updates lie close together, a malicious update that deviates from them gets a score outside this range. The authors of CCS call this the assumption of a compact cluster of benign updates and report that the divergence of the parameters across clients under non-IID data violates it [cui2026ccs]. As the benign updates spread out, the scores of malicious updates can fall inside the benign range. At a fixed true-positive rate, the share of malicious updates that are flagged, the false-positive rate, the share of benign updates that are flagged, then rises. No choice of the threshold restores the separation, because the score no longer carries the information.")
P1_RW_ZH = ("2.7 防御假设之下的异质性与分层\n"
"2.6 节中每一类防御都假设良性更新在某个方面表现得像一个群体：它们很小、彼此靠得近、彼此不同，或者与某个参照相像。本节问的是：当客户端的数据是异质的（2.2 节）、系统是分层的（2.4 节）时，这些假设会变成什么样。它描述了异质性的四种机制和分层的一种机制。它们是从防御的设计出发的论证，而不是测量。第 4、5 章报告这些防御在本文设定下的表现。\n"
"可分性丧失。过滤更新的防御可以被看作给每个更新打一个分，例如它到其他更新的距离，并标记分数落在良性更新所取范围之外的更新。如果良性更新彼此靠得近，偏离它们的恶意更新就会得到落在这个范围之外的分数。CCS 的作者把这称为良性更新紧凑成簇的假设，并报告非独立同分布下客户端之间参数的发散违反了它 [cui2026ccs]。随着良性更新散开，恶意更新的分数可能落进良性的范围之内。在固定的真阳性率（被标记的恶意更新的占比）下，假阳性率（被标记的良性更新的占比）于是上升。任何阈值的选择都恢复不了分离，因为这个分数已不再携带这一信息。")
P1_RV = [
 ("M", "旧稿的机翻与概念错误", "「perform well as a group」不通（良性更新不「表现好」，是「表现得像一个群体」）；「any deviation is informative」「benign groups」「benign centroid」是术语混用；「Detection is a hypothesis test」把检测与统计检验等同起来，我没有出处，所以改成「可以被看作给每个更新打分」。", "照改写。"),
 ("M", "「在 IID 数据下良性更新形成紧密的簇」是没有出处的一般性断言", "旧稿直接断言。我换成 CCS 论文引言里自己写的话：它把「良性更新紧凑成簇」叫做关键假设，并说非 IID 下参数发散违反了它（Cui 等 2026，引言第二段，PDF 第 1 页，已读）。这样是引文，不是我的断言。", ""),
 ("M", "「实证研究证实……强烈依赖」超出我能核的范围", "Zawad 等的摘要（AAAI 页面）说：异质性是攻击有效性的主导因素，可能反而对防守方有利（使攻击效率变低、结果更难预测），但也会使良性客户端在本地训练里过拟合，攻击者可以利用它伪装。「证实……鲁棒性强烈依赖」把这个结论的方向省掉了（它说的不全是对防守不利）。我把这一句移到机制三，并改成「据其摘要」。", "问题 1。"),
 ("S", "「标记」「分数」「真阳性率 / 假阳性率」要先定义再用", "旧稿直接写 TPR、FPR。第 2 章的读者还没读到第 3 章的指标节，所以我在句内给了定义：真阳性率 = 被标记的恶意更新占比，假阳性率 = 被标记的良性更新占比。这与第 3 章 3.1 的式 TPR = |ℱ∩ℳ|/|ℳ|、FPR = |ℱ∩ℬ|/|ℬ| 一致。", ""),
 ("C", "新加的路线图句：「它们是论证而不是测量」", "这是我加的，用来把论断强度压到我能撑起的程度：下面四条都是从防御各自写明的假设推出来的。你若觉得第 2 章不该有这种自我限定，可删去那两句，但那样 2.6 两处前向承诺就必须靠这一节撑起（问题 2）。", "问题 2 决定。")]
cards.append(card("P1", "2.7 开头 + 机制一：可分性丧失", "现稿 03_adversary.tex 第 55–62 行",
 P1_OLD_ZH, P1_OLD_EN, P1_RV, P1_RW_EN, P1_RW_ZH))

# ---------------- P2 ----------------
P2_OLD_EN = ("Contradictory prescriptions. As discussed in Section 2.6.3, distance-based and similarity-based defenses require opposite properties of the benign group. Heterogeneity determines which approach is closer to the truth, and both extremes favor the attacker. When benign data is nearly homogeneous, benign updates look alike, and FoolsGold will penalize them; when benign data is highly heterogeneous, benign updates are dispersed, and Krum will discard them. There's no regime where both families hold simultaneously, which explains why composite defenses like FLAME combine multiple statistics—and why attackers like those against CerP, who regularize across all statistics, are so effective.")
P2_OLD_ZH = ("处方互相矛盾。如 2.6.3 节所讨论的，基于距离的防御和基于相似度的防御对良性群体要求相反的性质。异质性决定哪一种方法更接近真相，而且两个极端都对攻击者有利。当良性数据近乎同质时，良性更新看起来彼此相像，FoolsGold 会惩罚它们；当良性数据高度异质时，良性更新是分散的，Krum 会丢弃它们。不存在两类防御同时成立的状态，这解释了为什么像 FLAME 这样的复合防御要结合多种统计量，也解释了为什么像针对 CerP 的那些在所有统计量上做正则化的攻击者如此有效。")
P2_RW_EN = ("Contradictory prescriptions. Section 2.6.3 showed that Krum presupposes that benign updates lie close together and FoolsGold presupposes that they differ from each other. The degree of heterogeneity bears on both. If the benign data are nearly homogeneous, benign updates resemble each other, and FoolsGold, which lowers the learning rate of clients whose update histories resemble each other, would lower it for benign clients. If the benign data are strongly heterogeneous, benign updates are dispersed, and the presupposition of Krum that they lie close together fails. The two presuppositions are opposite statements about the benign clients, so in a given setting at most one of them holds, and the degree of heterogeneity decides which one, if any.")
P2_RW_ZH = ("处方互相矛盾。2.6.3 节表明，Krum 预设良性更新彼此靠得近，FoolsGold 预设它们彼此不同。异质性的程度对两者都有影响。如果良性数据近乎同质，良性更新彼此相像，而 FoolsGold 会降低更新历史彼此相像的客户端的学习率，它就会降低良性客户端的学习率。如果良性数据强烈异质，良性更新是分散的，Krum 关于它们靠得近的预设就不成立。这两个预设是关于良性客户端的相反陈述，所以在给定的设定下它们至多有一个成立，由异质性的程度决定是哪一个，如果有的话。")
P2_RV = [
 ("M", "旧稿四处没有出处或不成立", "①「both extremes favor the attacker」没有出处，也没有论证，删；②「explains why composite defenses like FLAME combine multiple statistics」是我无法核实的因果解释（FLAME 的设计动机在它自己的论文里，我没读过），删；③「why attackers like those against CerP … are so effective」不通（CerP 是攻击，不是被攻击的对象），且「如此有效」没有出处，删；④「FoolsGold will penalize them / Krum will discard them」写得太绝对：FoolsGold 是降低相似历史的学习率，Krum 是在得分上选一个，不是「丢弃全部」。", ""),
 ("ok", "FoolsGold 的描述回指 2.6.3，与已审过的句子一致", "「降低更新历史彼此相像的客户端的学习率」取自 2.6.3 已写的 FoolsGold 一句（Fung 等，我没读过原文，M 项已标）；Krum 的预设取自 2.6.2。", ""),
 ("S", "「至多有一个成立」是逻辑结论，不是实证结论", "它由两个预设互为相反推出（2.6.3 末段已这样写，你审过）。我没有写「哪一端更接近事实」，也没有写它们对攻击者的利弊。", "")]
cards.append(card("P2", "机制二：处方互相矛盾", "现稿 03_adversary.tex 第 64–68 行",
 P2_OLD_ZH, P2_OLD_EN, P2_RV, P2_RW_EN, P2_RW_ZH))

# ---------------- P3 ----------------
P3_OLD_EN = ("Heterogeneity as camouflage. Attackers don't just have to tolerate heterogeneity; it can be hidden within it. In heterogeneous federations, poisoned updates are just one of many anomalous updates, whose anomaly scores are bounded by the most eccentric honest participant. Edge-case backdoors [wang2020attack] reinforce this as a design principle by selecting targets in the tails of the distribution, where benign data—and thus opposition in benign gradients—is scarce.")
P3_OLD_ZH = ("异质性成为掩护。攻击者不仅必须容忍异质性；它还可以藏在异质性里。在异质的联邦中，中毒更新只是众多异常更新中的一个，其异常分数以最古怪的诚实参与者为界。Edge-case 后门 [wang2020attack] 把这一点作为设计原则加以强化，它在分布的尾部选择目标，那里良性数据，因而良性梯度中的反对力量，都很稀少。")
P3_RW_EN = ("Heterogeneity as camouflage. When benign updates are dispersed, a malicious update that lies within this spread cannot be flagged without also flagging benign clients. According to its abstract, the study of Zawad et al. [zawad2021curse], which uses synthetic data and the LEAF benchmarks, finds that heterogeneity can make benign clients overfit during local training, and that attackers can exploit this to disguise themselves against defenses that look for skewed features. Edge-case attacks (Section 2.5.2) choose the backdoor inputs from the tail of the data distribution, where benign clients hold few samples, so that their gradients hardly oppose the backdoor.")
P3_RW_ZH = ("异质性成为掩护。当良性更新是分散的，一个落在这一分散范围之内的恶意更新，不同时标记良性客户端就无法被标记。根据其摘要，Zawad 等 [zawad2021curse] 的研究使用合成数据和 LEAF 基准，发现异质性会使良性客户端在本地训练中过拟合，攻击者可以利用这一点，针对寻找偏斜特征的防御来伪装自己。Edge-case 攻击（2.5.2 节）从数据分布的尾部选择后门输入，那里良性客户端持有的样本很少，所以它们的梯度几乎不与后门对抗。")
P3_RV = [
 ("M", "旧稿的「federations」与「anomaly scores are bounded by the most eccentric honest participant」", "「federations」是你上一轮要我删的那个词，这里是它的另一处（旧稿第 70 行，我当时说留到第 3 章重写）；「异常分数以最古怪的诚实参与者为界」没有出处，也没有论证（攻击者并不必然落在诚实者的范围内）。两处都删。", ""),
 ("M", "「Edge-case 把这一点作为设计原则加以强化」是对该论文的解释，我没读原文", "旧稿替作者说了「设计原则」。我只留 2.5.2 已写好的事实句（从分布尾部选后门输入、良性客户端样本少所以梯度几乎不对抗），把「强化」之类的评价删掉。", ""),
 ("M", "Zawad 等一句只来自摘要", "摘要要点（AAAI 页面，已核）：用合成数据与 LEAF 基准；异质性是攻击有效性的主导因素，可能对防守方有利；但它会使良性客户端在本地训练里过拟合，攻击者可以利用它伪装并躲过「寻找偏斜特征」的防御。原文 PDF 是 arXiv:2102.00655，没读。我只写了其中「过拟合 → 伪装」这一半，因为它与本机制对应；另一半（对防守有利）我放在审稿意见里告诉你，没有写进正文。", "问题 1。"),
 ("C", "我把「对防守有利」那一半留在正文之外，这对你是一个值得知道的选择", "Zawad 等的摘要首先说的是「异质性可能对防守方有利」。这一节的整体论点是「异质性动摇防御假设」，只引它不利的一半有选择性引用的嫌疑。你若觉得该写出来，我可以在机制一末尾加一句「同一研究也报告，异质性使攻击效率降低」。", "问题 1 包含这个选择。")]
cards.append(card("P3", "机制三：异质性成为掩护", "现稿 03_adversary.tex 第 70–72 行",
 P3_OLD_ZH, P3_OLD_EN, P3_RV, P3_RW_EN, P3_RW_ZH))

# ---------------- P4 ----------------
P4_OLD_EN = ("Fairness. False positives caused by heterogeneity are not random distributions. They fall on clients whose data is least like the majority, usually representing minority groups or operating conditions with exceptions. Therefore, improving the defense against FPR under heterogeneity is not only less accurate but also has discriminatory errors, silently replicating the exclusion behaviors it performs at the federal level into the model [kairouz2021advances]. This is why Section 3.2.1 elevates FPR to the main indicator, and also explains why this article reports its distribution rather than just its mean. In summary, these four mechanisms mean that if the heterogeneity of the underlying divisions is not specified, the performance of reporting defenses is informative. Therefore, the evaluation protocol in this paper explicitly treats heterogeneity as an experimental factor rather than fixing it.")
P4_OLD_ZH = ("公平。由异质性造成的假阳性不是随机分布。它们落在数据最不像多数的客户端身上，这些客户端通常代表少数群体或有例外的运行条件。因此，在异质性下针对 FPR 改进防御，不仅不够准确，而且带有歧视性的错误，把它在联邦层面所做的排除行为悄悄复制进了模型 [kairouz2021advances]。这就是 3.2.1 节把 FPR 提升为主要指标的原因，也解释了为什么本文报告它的分布而不只是均值。总之，这四种机制意味着，如果没有说明底层划分的异质性，报告防御的表现是有信息量的。因此，本文的评估协议明确把异质性当作实验因子，而不是固定它。")
P4_RW_EN = ("Fairness. A filtering defense rejects the updates that lie farthest from the others, and under heterogeneity these include the updates of benign clients whose data differ most from the rest. Kairouz et al. [kairouz2021advances] name a tension between robustness and fairness: methods that discard updates far from the median may also discard the updates of a long tail of legitimate users. A client that is rejected does not contribute to the model in that round. For this reason, this thesis reports the false-positive rate of filtering defenses as a distribution over benign clients and not only as a mean.\n"
"Taken together, the four mechanisms mean that a defense result can be read only together with the heterogeneity of the data partition on which it was obtained. This thesis therefore reports results under more than one partition (Section 4.5).")
P4_RW_ZH = ("公平。过滤型防御会拒绝离其他更新最远的更新，而在异质性下，这些更新里包括数据与其余客户端差别最大的良性客户端的更新。Kairouz 等 [kairouz2021advances] 指出了鲁棒性与公平性之间的张力：丢弃远离中位数的更新的方法，也可能丢弃长尾中合法用户的更新。被拒绝的客户端在该轮不对模型作出贡献。因此，本文把过滤型防御的假阳性率报告为良性客户端上的分布，而不只是均值。\n"
"综合起来，这四种机制意味着：一个防御结果只有连同它所取得时所用数据划分的异质性一起，才能被解读。本文因此在不止一种划分下报告结果（4.5 节）。")
P4_RV = [
 ("M", "旧稿的几处错误", "①「False positives … are not random distributions」「usually representing minority groups or operating conditions with exceptions」没有出处，删；②「improving the defense against FPR … is not only less accurate but also has discriminatory errors, silently replicating the exclusion behaviors it performs at the federal level」是机翻，意思不清，且「歧视性」「联邦层面」都没有支撑，删；③「if the heterogeneity … is not specified, the performance of reporting defenses is informative」意思与上下文相反（应是「没有信息量」，读不通）；④「this article / this paper」应为「this thesis」；⑤「Fairness. 」后有多余空格。", ""),
 ("ok", "Kairouz 等一句已核到摘要级", "Kairouz 等的开放问题列表里有一句（检索核到）：鲁棒性与公平性之间存在张力，因为倾向于丢弃远离中位数的更新的机器学习方法，在联邦设定下，可能把长尾用户误当成噪声更新。我只写了这一句的内容，没有用「少数群体」「歧视」。", "问题 1。"),
 ("ok", "「报告为分布」已核", "第 5 章有一张「被错误过滤的良性客户端」的图（<code>05_evaluation.tex</code> 第 705–709 行，图注写明是「良性客户端上被丢弃上传占比的经验分布」），已核。第 3 章指标节现在只写了「FPR 是主要指标」，没有写「报告为分布」，所以正文里「（3.1 节）」只指 FPR 的定义；若你觉得该在 3.1 加一句，那是 I 项的事。", ""),
 ("M", "「评估协议明确把异质性当作实验因子，而不是固定它」改成「在不止一种划分下报告」", "这是你 12-03 在 2.7.7 上已经同意的修改（原话是「现稿把异质性当实验因子是过度承诺」）。第 4 章 4.5 节有五种划分（<code>tab:split-map</code>），所以「不止一种」属实。", ""),
 ("S", "节号：4.5", "4.5 指数据划分一节（<code>sec:data-partition</code>）；定稿时用 \\cref，编译后以 PDF 为准。", "")]
cards.append(card("P4", "机制四：公平 + 收尾", "现稿 03_adversary.tex 第 74–76 行",
 P4_OLD_ZH, P4_OLD_EN, P4_RV, P4_RW_EN, P4_RW_ZH))

# ---------------- P5 ----------------
P5_OLD_EN = ("[Draft 3.6, not in the current tex. New paragraphs for the author to keep, rewrite, or drop.] Hierarchy. In a three-tier system, the cloud sees only the models that the edge servers have already averaged. A malicious update is mixed with benign ones before any cloud-level defense can inspect it, and when attackers are spread over several edges, all edge models are affected. A cloud-level filter therefore works on a handful of averaged models and not on individual updates.\n"
"An edge server sees the individual uploads, but only a few in each round. In the main setting of this thesis, two or three of the 25 clients of an edge take part in an edge round (Section 3.9). Statistics that need many samples, such as a median or a cluster structure, are unreliable at this size. Section 2.4.2 argued that the clients of one edge are more similar to each other than to the whole population, which would make a detector at the edge more reliable than one in the cloud. Whether this holds is an empirical question, and we test it in Section 5.2.")
P5_OLD_ZH = ("[草稿 3.6，现稿 tex 里没有。新段落，供作者保留、改写或删除。] 分层。在三层系统里，云只看到边缘服务器已经平均过的模型。恶意更新在任何云层防御能检查它之前就已与良性更新混在一起，而当攻击者分布在多个边缘上时，所有边缘模型都受到影响。因此云层过滤器处理的是少数几个平均过的模型，而不是单个更新。\n"
"边缘服务器看得到单个上传，但每轮只有少数几个。在本文的主要设定里，一个边缘的 25 个客户端中有两三个参加一次边缘轮（3.9 节）。需要很多样本的统计量，例如中位数或簇结构，在这个规模下不可靠。2.4.2 节论证过，同一边缘的客户端彼此比与整个总体更相似，这会使边缘处的检测器比云里的更可靠。这是否成立是一个经验问题，我们在 5.2 节检验它。")
P5_RW_EN = ("Hierarchy. A hierarchy changes where a defense can act (Section 2.4). The cloud sees only the models that the edge servers have already averaged, so a malicious update is mixed with benign ones before any cloud-level defense can inspect it, and a cloud-level filter works on a handful of averaged models and not on individual updates. An edge server sees the individual uploads, but when an edge has many clients and only a small share of them take part in a round, it sees few uploads in a round, and the median of two uploads is their mean. Section 2.4 expected that the clients of one edge are more alike than the whole population, which would make a detector at the edge more reliable than one in the cloud. Whether this holds is an empirical question, and Section 5.2 answers it for the partitions of this thesis.")
P5_RW_ZH = ("分层。分层改变了防御可以在哪里起作用（2.4 节）。云只看到边缘服务器已经平均过的模型，所以恶意更新在任何云层防御能检查它之前就已与良性更新混在一起，云层过滤器处理的是少数几个平均过的模型，而不是单个更新。边缘服务器看得到单个上传，但当一个边缘有很多客户端而每轮只有其中一小部分参加时，它每轮只看到少数几个上传，而两个上传的中位数就是它们的均值。2.4 节预期同一边缘的客户端彼此比与整个总体更相似，这会使边缘处的检测器比云里的更可靠。这是否成立是一个经验问题，5.2 节针对本文的数据划分回答它。")
P5_RV = [
 ("M", "草稿里有三处我现在要改", "①「when attackers are spread over several edges, all edge models are affected」是对结果的预告，第 2 章不剧透（你 12-03 定的原则），删；②「Statistics that need many samples, such as a median or a cluster structure, are unreliable at this size」是一般断言，没有出处。我换成一个可以直接验算的事实：<b>两个数的中位数就是它们的平均</b>（这也是第 4 章 MED / MEDF 实验设计的出发点）；③「Section 2.4.2 argued」→「Section 2.4 expected」：2.4.2 现在写成「可检验的前提」，不是论证。", ""),
 ("M", "「25 个客户端中有两三个」是本文系统的数字，要不要放在第 2 章", "你在 2.6.4 那一轮选过「第 2 章不出现本文系统，放到后面」（<code>s26a1</code>-Q2）。按同样的原则，我把数字拿掉，改成一般说法：「一个边缘客户端多、每轮只有一小部分参加」，并把「本文每轮两三个」留给 3.2 与第 4 章。问题 3。", "问题 3。"),
 ("ok", "你 12-03 的两项决定都已体现", "「两段分层缩成一段保留」「保留是否成立在 5.2 检验」：本段正是一段，末句指向 5.2。", ""),
 ("S", "引用", "「2.4 节预期」指 <code>eq:edge-homogeneity</code> 那一段（<code>sec:edge-statistical</code>），那里已经写明「作为待检验的前提，不当事实」；5.2 节的标签是 <code>sec:observability</code>。", "")]
cards.append(card("P5", "分层一段", "草稿 3.6 末两段（现稿 tex 里没有）",
 P5_OLD_ZH, P5_OLD_EN, P5_RV, P5_RW_EN, P5_RW_ZH))

QS = [
 dict(id="Q1", title="问题 1：Zawad 等与 Kairouz 等只见到摘要，怎么用",
  why="<b>背景</b>：旧稿引了这两篇。Zawad 等（AAAI 2021）我只读过摘要：它说异质性是攻击有效性的主导因素，<b>可能对防守方有利</b>，但会使良性客户端过拟合，攻击者可以利用它伪装。Kairouz 等的长篇综述我只见到「开放问题」里的一句：鲁棒性与公平性存在张力，丢弃远离中位数的更新的方法可能把长尾合法用户误当噪声。你没有发这两篇原文（这一批你只发了与 2.6.6–2.6.7 有关的）。<b>三个办法</b>：(a) 保留，两处都写成「据其摘要 / 指出」，并在机制一末尾补一句 Zawad 等「异质性也使攻击效率降低」的一半，避免只引不利的那一半（我倾向：照实、不隐瞒，与 Weng 那句同一做法）；(b) 保留，只写不利的那一半（我不建议：选择性引用）；(c) 你发这两篇原文，我读完再写。",
  opts=[dict(v="abstract", t="(a) 据摘要写，补上「也使攻击效率降低」一半", rec=True), dict(v="onesided", t="(b) 保留，只写不利的一半"), dict(v="send", t="(c) 我发原文")]),
 dict(id="Q2", title="问题 2：这一节的论断强度，与 2.6 两处前向承诺怎么对齐",
  why="<b>背景</b>：2.6 开头现在写「本章后面有一节论证：在本文的设定下，失效的是这些假设，而不是任何单一防御的设计」；2.6.3 末尾写「本章后面有一节论证：在本文设定下，异质性的程度决定这两种预设中哪一种更接近事实」。但这一节我只能写成「从防御设计推出的论证」：你的第 4 章说本文主划分的异质性只是轻度（<code>04_methodology.tex</code> 第 807 行附近），所以「在本文设定下确实失效」我撑不起，也没有放结果。<b>三个办法</b>：(a) 本节保留「它们是论证而不是测量」一句，并把 2.6 两处承诺改成「本章后面有一节检验这些假设在异质性和分层下是否仍然成立」，不下断言（我倾向：句子强度与本节实际内容一致）；(b) 保持 2.6 两处原样，本节补一两句说明本文设定下的程度——那需要引第 4 章数字，与「第 2 章不剧透」冲突；(c) 删去本节的自我限定句，保持 2.6 原样（我不建议：承诺大于内容）。",
  opts=[dict(v="soften", t="(a) 本节保留自我限定，2.6 两处承诺改成「检验是否仍成立」", rec=True), dict(v="keep26", t="(b) 2.6 原样，本节补本文设定的程度"), dict(v="drop", t="(c) 删自我限定句，2.6 原样")]),
 dict(id="Q3", title="问题 3：分层一段里要不要写本文的数字（每个边缘 25 个客户端、每轮两三个上传）",
  why="<b>背景</b>：草稿写了「本文主要设定里，一个边缘 25 个客户端中有两三个参加一次边缘轮」。这是本文系统的参数。你在 2.6.4 一轮选过：第 2 章里不出现本文系统，放到后面章节。<b>三个办法</b>：(a) 拿掉数字，写成一般说法「一个边缘客户端多而每轮只有一小部分参加」，并保留「两个数的中位数就是它们的均值」这一可验算的事实；具体数字在 3.2 与第 4 章（我倾向，与你之前的选择一致）；(b) 保留数字，用「本文」引出，写在括号里；(c) 把这半句整个删掉，只留云层那一半和 5.2 的指向。",
  opts=[dict(v="general", t="(a) 一般说法，数字留给后面章节", rec=True), dict(v="numbers", t="(b) 保留数字"), dict(v="cut", t="(c) 删这半句")]),
]
write(sys.argv[1] if len(sys.argv) > 1 else "data.js", cards, QS)
print(len(cards))
