import sys
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write, ok
M = lambda n, s, f="": ("M", n, s, f)
S = lambda n, s, f="": ("S", n, s, f)
C = lambda n, s, f="": ("C", n, s, f)

cards = []
cards.append(card("A", "总览与「证据状态」（请先看这一条）", "提纲 2.9（`outlines/ch2-ch3-reorg.md`）+ `LITERATURE.md` + 4.3.2 已审文字",
"<b>这一页审什么：</b>2.9「分层与个性化设定下的防御」的英文初稿（六段 + 节首路线图）。底稿是你审过的提纲 9a–9f（全部 ✔，其中 9c 你批注删掉 He 等 2026 那一句，已删）、旧草稿 3.8、第 2 章现有「Related Work」里你写的 Hier-pFedMe 与 PHE-FL，以及第 4 章 4.3.2 里已审过的 FLVaccin 与 FeatShield 描述。\n"
"<b>要先说清的限制：</b>这一节讲的论文，<b>这个会话我一篇原文都没有读</b>（你这次只发了 Qin 与 Bad-PFL）。下面每个细节都来自三处之一：(1) 你审过的文字；(2) <code>LITERATURE.md</code> 里更早的会话对原文的记录（其中 SHIELD、Alqattan、FLVaccin、FoggyTrust 记为「已读全文」，RoHFL、DARCS 只有摘要或检索片段，Al-Maslamani 与 RaSA 的读取状态没有记录）；(3) 题名与摘要。我在每张卡里逐条标了属于哪一种。按你之前定的规则，<b>只见摘要的，正文只写摘要明说的内容</b>；我没有替没读过的论文编结论。\n"
"<b>状态一览：</b>\n"
"<b>SHIELD</b>：已读全文（旧记录，本会话未重读）。<b>Alqattan 等</b>：已读全文（旧记录）。<b>FLVaccin</b>：旧记录说已对着你发的 PDF 核过。<b>FeatShield</b>：描述来自 4.3.2 你审过的文字，原文本会话未读。<b>RoHFL、DARCS</b>：只有摘要级信息。<b>Al-Maslamani</b>、<b>RaSA</b>：读取状态无记录。<b>Hier-pFedMe、PHE-FL</b>：来自你自己写的现有文字。\n"
"<b>缺的 bib 条目：</b>SHIELD、RoHFL、DARCS（HaghighiFard 与 Coleri）、Al-Maslamani、Alqattan 2024 / 2025 在 <code>main.bib</code> 里还没有；我不编造条目，正文里用占位引用键。FLVaccin、FeatShield、RaSA、Hier-pFedMe、PHE-FL、CCS、BNGuard 已有。\n"
"<b>落实时要连带做的（审过之后）：</b>现有「Related Work」一节里与 2.1–2.4 重复的通用部分删掉，只保留 Hier-pFedMe / PHE-FL 的内容并入本节 ¶5（它的标签 <code>sec:rw</code> 被 4.3.2 引用，要改成指向 2.9）；4.3.2 里 FLVaccin 与 FeatShield 的描述压成一句并指向这里（见问题 3）。",
"", [
 S("没有读过原文的地方我都标了 [待核]", "卡里的「意见」栏会写每个细节属于「你审过的文字」「旧记录」还是「摘要」。你上传原文后，我可以把「旧记录」一项项对原文复核，复核结果写进事实核对表。", "见问题 1。"),
]))

# I
i_en = ("This section reviews what has been done to defend the two settings that this thesis combines. "
"It starts with defenses for hierarchical FL, turns next to the work that brings hierarchy and personalization together, and ends with defenses for personalized FL in a flat setting and with personalization at the edge. "
"For each work, we state the attack that it was evaluated against, because this decides what its result says about an optimized trigger such as that of Bad-PFL.")
i_zh = ("本节回顾为这篇论文所结合的两种设定所做的防御工作。"
"它先讲针对分层联邦学习的防御，接着讲把分层与个性化结合起来的工作，最后讲平面设定下针对个性化联邦学习的防御，以及边缘处的个性化。"
"对每一项工作，我们都说明它是针对哪种攻击评估的，因为这决定了它的结果对 Bad-PFL 那样的优化型触发器能说明什么。")
cards.append(card("I", "节首路线图（新）", "新写（往届论文每节都有，STYLE 9.7 第 1 条）", i_zh, i_en,
 [S("这一句是我新加的", "提纲里没有这一句。「说明评估时用的攻击」是这一节的主线（提纲 ¶1 的最后一句、2.10 的研究空白都靠它），所以在开头先告诉读者。", "")]))

# P1
p1_en = ("Defenses for hierarchical FL are few, and most were evaluated against weak attacks. "
"SHIELD [TODO-SHIELD2025] applies HDBSCAN recursively at each level. "
"Lower aggregators upload several cluster means instead of a single aggregate, and only the top level chooses among them. "
"The method needs no reference data and does not assume a benign majority. "
"It was evaluated on a three-level system with 250 clients and 25 networks, against source-to-target label flipping, six untargeted attacks, and one model-poisoning backdoor whose strength varies. "
"RoHFL [TODO-RoHFL2023] and the cluster-based scheme of HaghighiFard and Coleri [TODO-DARCS2026] add reputation scores to norm and similarity checks in vehicular networks. "
"Al-Maslamani et al. [TODO-AlMaslamani2023] run FoolsGold at each edge server and select clients by reinforcement learning. "
"The attacks in these studies range from label flipping and Gaussian noise to attacks designed against Krum and trimmed mean, and the backdoors are basic ones. "
"None of them evaluates an optimized trigger.")
p1_zh = ("分层联邦学习的防御很少，而且大多数是针对较弱的攻击评估的。"
"SHIELD [TODO-SHIELD2025] 在每一层递归地使用 HDBSCAN。"
"下层的聚合器上传若干个簇均值，而不是一个聚合结果，只有顶层在它们之间做选择。"
"这个方法不需要参考数据，也不假设良性客户端占多数。"
"它在一个三层系统上评估，系统有 250 个客户端和 25 个网络，攻击包括源到目标的标签翻转、六种非定向攻击，以及一个强度可变的模型投毒后门。"
"RoHFL [TODO-RoHFL2023] 与 HaghighiFard 和 Coleri 的基于聚类的方案 [TODO-DARCS2026]，在车联网中为范数检查和相似度检查加上了信誉分。"
"Al-Maslamani 等人 [TODO-AlMaslamani2023] 在每个边缘服务器上运行 FoolsGold，并用强化学习来选择客户端。"
"这些研究里的攻击从标签翻转、高斯噪声，到针对 Krum 和截尾均值设计的攻击，后门也都是基础的后门。"
"它们都没有评估优化型触发器。")
cards.append(card("P1", "¶1 分层联邦学习的防御：SHIELD、RoHFL、DARCS、Al-Maslamani", "提纲 9a ✔｜旧草稿 3.8 ¶1｜LITERATURE.md 方向二表", p1_zh, p1_en, [
 ok("SHIELD 的描述", "递归 HDBSCAN、下层上传多个簇均值、顶层选择、不需要参考数据、不假设良性占多数：提纲与 LITERATURE 一致，LITERATURE 记为「已读全文」。我新补的细节（三层、250 客户端、25 个网络、源到目标标签翻转加六种非定向攻击、一个只变强度的模型投毒后门）也取自 LITERATURE 同一条记录。[待核：本会话没有读 SHIELD 原文]"),
 M("RoHFL 与 DARCS 只能写摘要明说的内容", "你的批注（9a、9d、9e、9f）要求「只写摘要明说的」。我只写了「在车联网中为范数与相似度检查加上信誉分」，这是旧草稿的表述。LITERATURE 里有更多细节（RoHFL：四层、100 辆车 / 20 个路侧单元 / 4 个基站、对数归一化、双重信誉；DARCS：范数 z 分数 + 余弦 + 跨簇一致性），我<b>没有写</b>，因为它们是否出自摘要无记录。", "你能给这两篇的 PDF，我就把这两句扩成「谁、做了什么、一个关键数字」。"),
 M("最后两句里的攻击列表要核", "旧草稿写的是「标签翻转、符号翻转、高斯噪声或基础后门」；其中「符号翻转」其实是 Alqattan 的攻击，不是这四篇的。LITERATURE 的记录是：RoHFL 用标签翻转、针对 Krum 的攻击、针对截尾均值的攻击；DARCS 用高斯噪声与梯度上升；Al-Maslamani 有定向后门但只在 MNIST + 多层感知机上；SHIELD 有一个基础后门。我据此把句子改成「从标签翻转、高斯噪声，到针对 Krum 与截尾均值的攻击，后门是基础的」。[待核：RoHFL、DARCS、Al-Maslamani 的攻击来自旧记录，需对原文]"),
 S("缺 bib 与占位引用键", "SHIELD、RoHFL、DARCS、Al-Maslamani 在 main.bib 里没有条目，我用 TODO- 占位。要补：作者、会议或期刊、年份、页码。", "你能提供这四条的出处信息（或 PDF）吗？见问题 1。"),
]))

# P2
p2_en = ("Alqattan et al. [TODO-Alqattan2024] compare two-, three-, and four-layer hierarchies under label flipping, sign flipping, and backdoor attacks, and find the deepest hierarchy the most vulnerable. "
"In their setup, a deeper hierarchy also performs more edge aggregations within the same number of cloud rounds, so the comparison mixes depth with the amount of training. "
"For this reason, we compare settings at equal effective rounds (Section 3.2).")
p2_zh = ("Alqattan 等人 [TODO-Alqattan2024] 比较了两层、三层和四层的分层结构在标签翻转、符号翻转和后门攻击下的表现，发现最深的层级结构最脆弱。"
"在他们的设置里，更深的层级结构在相同的云轮数内也进行了更多次边缘聚合，所以这个比较把深度与训练量混在了一起。"
"因此，我们在相同的有效轮数下比较各种设置（第 3.2 节）。")
cards.append(card("P2", "¶2 Alqattan 等：层数越多越脆弱，但混了训练量", "提纲 9b ✔｜旧草稿 3.8 ¶2", p2_zh, p2_en, [
 M("第二句（混杂）是旧草稿的判断，我没有证据", "「更深的层级在同样云轮数内做更多边缘聚合」是旧草稿写的，LITERATURE 对 Alqattan 只记了「2L/3L/4L 下的标签翻转、符号翻转、目标后门；重叠区攻击者」，没记他们是否固定云轮数。这一句如果原文不支持，会把一个批评安到别人头上。[待核：Alqattan 原文]", "要原文才能保留这一句；没有原文，我建议删掉第二句，只保留「我们按有效轮比较」那一句并另写理由（5.1 已有）。见问题 1。"),
 S("节号", "(Section 3.2) 是系统模型一节（有效轮的定义在那里，按 12-03 重组后的节号）；写 tex 时用 \\cref。", ""),
 ok("第一句", "「两层 / 三层 / 四层、三类攻击、最深最脆弱」与 LITERATURE 的记录一致（已读全文，旧记录）。"),
]))

# P3
p3_en = ("FLVaccin [FLVaccin2026] builds on FedPer in a hierarchy with 100 clients and 25 aggregation nodes. "
"It quarantines clients adaptively by depth and round, and its root rejects a backbone whose validation trend deteriorates. "
"Its setting is the closest to ours. "
"However, it reports accuracy only, and its backdoor is a small white patch of 3 by 3 pixels. "
"Without a defense, five mixed attacks lower its accuracy to about 21%, which shows that a private head does not protect by itself, but these attacks are untargeted.")
p3_zh = ("FLVaccin [FLVaccin2026] 在一个分层结构上建立在 FedPer 之上，结构有 100 个客户端和 25 个聚合节点。"
"它按深度和轮次自适应地隔离客户端，它的根节点会拒绝验证趋势变差的主干。"
"它的设定与我们的最接近。"
"然而，它只报告精度，它的后门是一个 3 乘 3 像素的小白块。"
"在没有防御时，五种混合攻击把它的精度降到约 21%，这说明私有的分类头本身并不提供保护，但这些攻击是非定向的。")
cards.append(card("P3", "¶3 FLVaccin：设定最接近，但只报精度", "提纲 9c ✔（He 等 2026 一句已删）｜4.3.2 已审文字｜LITERATURE 方向二、方向三", p3_zh, p3_en, [
 ok("机制两句与 4.3.2 一致", "「按深度与轮次自适应隔离、根节点拒绝验证趋势变差的主干」就是 4.3.2 你审过的原句。"),
 S("新加的数字取自 LITERATURE，需要核", "「100 个客户端、25 个聚合节点」「五类混合攻击使精度降到约 21%」「3×3 白块」来自 LITERATURE 的记录；那条记录 11-30 曾对着你发来的 PDF 更正过（见交接里的教训）。我这个会话没有重读。[待核]", "你确认这几个数仍然与 PDF 一致即可，或上传 PDF 让我核。"),
 S("最后一句是我的推论", "「私有头本身不提供保护」是从「无防御时精度崩到约 21%」推出的，而那是精度不是 ASR；原文没有这样说。我写成了「说明…，但这些攻击是非定向的」。如果你觉得这句越过了证据，删掉后半句。", ""),
 ok("He 等 2026 那一句已删", "按你 9c 的批注（「删掉这一句」）。"),
]))

# P4
p4_en = ("For personalized FL in a flat setting, defenses act on the clients or on the whole population. "
"FeatShield [Tan2025FeatShield] keeps on each client a local feature extractor that is never aggregated, and aligns it with the global extractor. "
"CCS [cui2026ccs] and BNGuard [xu2025bnguard] use the statistics of the batch-normalization layers to detect malicious clients, and Section 2.6.6 describes them. "
"All three act in a flat setting. "
"Section 4.3 explains how we use CCS and BNGuard as comparators.")
p4_zh = ("对于平面设定下的个性化联邦学习，防御作用于客户端，或作用于整个客户端群体。"
"FeatShield [Tan2025FeatShield] 在每个客户端上保留一个从不被聚合的本地特征提取器，并把它与全局提取器对齐。"
"CCS [cui2026ccs] 与 BNGuard [xu2025bnguard] 利用批归一化层的统计量来检测恶意客户端，第 2.6.6 节对它们做了说明。"
"这三项工作都作用于平面设定。"
"第 4.3 节说明我们如何把 CCS 与 BNGuard 用作对照。")
cards.append(card("P4", "¶4 平面设定下的个性化防御：FeatShield、CCS、BNGuard", "提纲 9d ✔｜4.3.2 与 2.6.6 已审文字", p4_zh, p4_en, [
 ok("CCS 与 BNGuard 不重复", "两者的细节已经在 2.6.6（你审过、已写进 tex）里，这里只用一句指过去，避免第三处重复。"),
 S("FeatShield 的描述只来自 4.3.2", "「保留从不被聚合的本地特征提取器并与全局对齐」是 4.3.2 你审过的原句；原文本会话没读。[待核]", ""),
 C("节号与引用", "「Section 2.6.6」「Section 4.3」写 tex 时用 \\cref（检测式对照的标签是 sec:Detection-based-comparators）。", ""),
]))

# P5
p5_en = ("Two works bring personalization into hierarchical FL. "
"Hier-pFedMe [liu2025hier] extends pFedMe to a three-level nested problem that is built on Moreau envelopes and that optimizes the personalized models, the edge models, and the global model separately. "
"PHE-FL [lee2026personalizing] gives each edge a model that merges the edge aggregate with a cloud aggregate that excludes this edge, with a weight chosen from the accuracy on the validation set of the edge. "
"Both works treat the edge layer as an optimization tool and aim at accuracy under heterogeneity. "
"Neither splits the parameters into a shared and a private part (Category III in Section 2.3).")
p5_zh = ("有两项工作把个性化引入分层联邦学习。"
"Hier-pFedMe [liu2025hier] 把 pFedMe 扩展成一个三层嵌套的问题，该问题建立在 Moreau 包络之上，并分别优化个性化模型、边缘模型和全局模型。"
"PHE-FL [lee2026personalizing] 为每个边缘构造一个模型，它把边缘聚合结果与一个排除了该边缘的云聚合结果合并，权重由该边缘验证集上的精度确定。"
"两项工作都把边缘层当作一种优化工具，目标是在异质性下提高精度。"
"两者都没有把参数划分成共享部分和私有部分（第 2.3 节的第三类）。")
cards.append(card("P5", "¶5 边缘级个性化：Hier-pFedMe、PHE-FL", "提纲 9e ✔｜第 2 章现有「Related Work」里你写的两段（压缩）", p5_zh, p5_en, [
 ok("内容来自你自己的现有文字", "三层嵌套的 Moreau 包络、边缘模型与不含自己的云聚合模型按边缘验证集精度加权合并，都是你现有「Related Work」里的描述；我只压缩，没有加新事实。"),
 S("「两者都没有用参数划分」是我加的判断", "提纲 9e 写的是「没有用『参数划分』这条路」。现有文字没有明说这一点。若原文某一篇确实用了私有层，这句就错了。[待核：Hier-pFedMe、PHE-FL 原文]", "你确认一下这个判断，或上传原文。"),
 C("删掉了「验证了有效性与鲁棒性」之类的评价", "现有文字里「experiments demonstrate … validating its effectiveness and robustness」是论文自己的结论，不是我们要转述的信息。", ""),
]))

# P6
p6_en = ("A different line of work studies secure aggregation in edge-assisted hierarchical FL, for example RaSA [RaSA2025], and does not assume that the edge servers are trustworthy. "
"We assume that they are (Section 3.3).")
p6_zh = ("另一类工作研究边缘辅助的分层联邦学习中的安全聚合，例如 RaSA [RaSA2025]，它不假设边缘服务器是可信的。"
"我们假设它们是可信的（第 3.3 节）。")
cards.append(card("P6", "¶6 边缘不可信的另一条线：RaSA", "提纲 9f ✔｜bib 注：RaSA 作者顺序与页码未核", p6_zh, p6_en, [
 M("RaSA 只见题名，后半句没有依据", "RaSA 的题名是「Robust and adaptive secure aggregation for edge-assisted hierarchical federated learning」；提纲写的「可验证聚合、边缘不可信」我没有来源，LITERATURE 对它的读取状态是空的。[待核]", "没有原文，建议只留前半句「研究安全聚合」，把「不假设边缘可信」删掉；或你给 PDF。见问题 1。"),
 S("bib 条目不完整", "main.bib 里 RaSA 的作者顺序、页码标着「未核」。", ""),
]))

qs = [
 dict(id="Q1", title="问题 1：没有读过原文的论文怎么办",
      why="<b>背景</b>：这一节涉及十几篇论文，这个会话我没有读过其中任何一篇的原文。最需要原文的有：SHIELD、Alqattan（P2 第二句的「混杂」判断）、RoHFL、DARCS、Al-Maslamani、RaSA（后半句）。<b>三个办法</b>：(a) 先按现在的写法落实，凡 [待核] 的地方在正文里只写摘要级内容（卡里已经按这个标准收窄），你有空再上传 PDF，我把 [待核] 一条条对原文核掉（我倾向，理由：你要快，而收窄后的写法不会替别人编结论）；(b) 你先上传 PDF，我读完再出落实稿，这一节暂停；(c) 删掉只有摘要的几篇（RoHFL、DARCS、Al-Maslamani、RaSA），正文只保留读过全文的。<b>你要判断</b>：选哪个。",
      opts=[dict(v="a", t="(a) 先落实，PDF 之后补核", rec=True), dict(v="b", t="(b) 你先传 PDF，这一节暂停"), dict(v="c", t="(c) 删掉只有摘要的几篇")]),
 dict(id="Q2", title="问题 2：FoggyTrust 放在 2.9 还是只放 2.10",
      why="<b>背景</b>：FoggyTrust（Rassou 与 Gonzalez，arXiv 2606.27622）是分层联邦学习里「中间层的节点各自持一小份干净数据，当作信任锚」的直接先例，LITERATURE 记为「已读全文」，并提醒这是本科生项目式预印本，CIFAR-10 精度约 0.55，引用要如实。提纲把它放在 2.10（研究空白）的措辞底线里，没放进 2.9。但它本身是分层联邦学习的防御，按「每篇两三句」的写法应该在 ¶1。<b>三个办法</b>：(a) 在 ¶1 加两句（每个雾节点用自己的 100 张根数据在组内做 FLTrust；前提是组内同质），2.10 再引用一次（我倾向）；(b) 只放 2.10，不改；(c) 两处都不放。<b>你要判断</b>：选哪个。",
      opts=[dict(v="both", t="(a) 2.9 ¶1 加两句，2.10 再引用", rec=True), dict(v="gap", t="(b) 只放 2.10"), dict(v="none", t="(c) 两处都不放")]),
 dict(id="Q3", title="问题 3：4.3.2 里 FLVaccin 与 FeatShield 的描述什么时候压缩",
      why="<b>背景</b>：你早先同意把 4.3.2 里对这两篇的详细描述挪到第 2 章，4.3.2 压短。现在这两篇已经在 2.9 ¶3 与 ¶4 里了，4.3.2「Relation to existing work」那一段与它重复。<b>三个办法</b>：(a) 本节落实时一并改：4.3.2 那一段压成两句，指向 2.9（我倾向，避免两处不一致）；(b) 先不动 4.3.2，等第 4 章统一复查时再改；(c) 4.3.2 保持原样，两处并存。<b>你要判断</b>：选哪个。",
      opts=[dict(v="now", t="(a) 落实 2.9 时一并压缩 4.3.2", rec=True), dict(v="later", t="(b) 先不动，之后统一"), dict(v="keep", t="(c) 两处并存")]),
]
write("/tmp/s29a1-data.js", cards, qs)
print("ok")
