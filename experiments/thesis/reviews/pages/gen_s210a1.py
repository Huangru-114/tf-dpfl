import sys
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write, ok
M = lambda n, s, f="": ("M", n, s, f)
S = lambda n, s, f="": ("S", n, s, f)
C = lambda n, s, f="": ("C", n, s, f)
cards = []
cards.append(card("A", "总览：第 2 章还剩什么（请先看这一条）", "`outlines/ch2-ch3-reorg.md` 的 2.10 与章导读；草稿 3.11；`LITERATURE.md` 第 3 部分",
"<b>第 2 章还剩两处没写：2.10「研究空白与假设」，和章导读（最后写）。</b>2.1–2.9 都已写进 tex。写完这两处，第 2 章的文字就全部到位；之后还有两件事不属于「写」：(1) 2.9 里 [待核] 的文献（清单在 <code>reviews/ch2-s29-literature-todo.md</code>，等你的 PDF）；(2) 全章统一的版面（表漂移）与第 3 章导读（第 3 章审读时一起改）。\n"
"<b>这一页审什么：</b>2.10 的四个部分（¶1 三点观察、对照表、¶2 新颖性表述、¶3 假设与假设表）+ 章导读。英文底稿来自你没审过的草稿 3.11，我按 2.9 已经写成的内容重新核了一遍。\n"
"<b>要先说的一个修正：</b>草稿 3.11 的最后一句是「我们没找到把边缘层当作防御作用位置的工作」。写 2.9 之后这句<b>不成立了</b>：SHIELD（每一层的聚合器）与 FoggyTrust（根以下的聚合节点，带干净数据）都在中间层做防御。所以我把这一句改成：中间层的防御有，但都不是为个性化模型设计的，也没有用优化型触发器检验过（见 P1）。\n"
"<b>今天（12-04）重新检索了三次</b>（网页检索，只读到搜索摘要，没读全文）：没有找到同时占「分层、个性化、优化型触发器」的工作。看到但没有放进 2.9 的：SHFL（arXiv 2409.15067，边缘选客户端 + 云端聚合规则，LITERATURE 已记）、一篇 2023 年 Sensors 的边缘—云协同防御（不分层个性化）、BDpFL（arXiv 页面显示已撤稿，不引）。见问题 1。", "", [
 S("证据状态", "2.10 本身是论证，不引入新的事实数字；表里的每个单元格都来自 2.8–2.9 已经写出的句子（出处同 2.9 的 [待核] 状态）。", "")]))

p1_en = ("Three observations from this chapter define the gap. "
"First, personalization alone is not a structural defense, because Bad-PFL passes through it (\\Cref{sec:def-pfl}). "
"Second, the assumptions behind the defenses of \\Cref{sec:defence-landscape} weaken under heterogeneity and under hierarchy (\\Cref{sec:hetero-defense}). "
"Third, work on hierarchical FL has evaluated defenses against weak or untargeted attacks, and the one defense that combines hierarchy and personalization reports accuracy only (\\Cref{sec:rw}). "
"Defenses at the intermediate level do exist, as SHIELD and FoggyTrust show, but none was built for personalized models, and none was tested against an optimized personalized trigger. "
"The edge layer, for its part, has so far served to save communication or to raise accuracy (\\Cref{sec:edge-statistical}).")
p1_zh = ("本章的三点观察界定了研究空白。"
"第一，个性化本身不是结构性的防御，因为 Bad-PFL 能穿透它（第 2.8 节）。"
"第二，第 2.6 节中那些防御所依赖的假设，在异质性和分层结构下会减弱（第 2.7 节）。"
"第三，针对分层联邦学习的工作，评估防御时用的都是较弱的或非定向的攻击，而唯一把分层与个性化结合起来的防御只报告精度（第 2.9 节）。"
"中间层的防御确实存在，SHIELD 与 FoggyTrust 就是例子，但没有一个是为个性化模型设计的，也没有一个用优化型的个性化触发器检验过。"
"至于边缘层，它到目前为止的作用是节省通信或提高精度（第 2.4.2 节）。")
cards.append(card("P1", "¶1 三点观察 + 中间层防御（改过）", "草稿 3.11 ¶1；改动依据 2.9", p1_zh, p1_en, [
 M("删掉草稿的「没有找到把边缘层当作防御作用位置的工作」，换成「中间层的防御有，但…」", "原句与 2.9 ¶1 自相矛盾：2.9 刚写了 SHIELD（每层聚合器）和 FoggyTrust（雾节点），它们都是在中间层防御。新句子只说它们<b>没有做的两件事</b>（没为个性化模型设计、没用优化型触发器检验），这两件事 2.9 里都有依据（SHIELD / FoggyTrust 的攻击见 ¶1，FLVaccin 的触发器是 3×3 白块）。", "要不要这样改，请你确认。"),
 S("第三点里「唯一把分层与个性化结合的防御只报精度」", "指 FLVaccin（2.9 ¶3）。Hier-pFedMe 与 PHE-FL 也把两者结合，但它们不是防御，所以这句话成立。FLVaccin 只报精度是 4.3.2 你审过的文字与旧记录，仍标 [待核]。", ""),
 C("节号", "写 tex 时用 \\Cref；「第 2.4.2 节」是 <code>sec:edge-statistical</code>。", "")]))

tab_en = ("Table 2.7: Position of this thesis relative to the closest studies.\n"
"Study | Hierarchy | Personalization | Attack in the evaluation | Where the defense acts\n"
"Qin et al. (Simple-Tuning) | no | yes | four fixed-trigger black-box attacks | client\n"
"Cui et al. (CCS) | no | yes | optimized triggers, including Bad-PFL | client and server\n"
"SHIELD | yes | no | label flipping, untargeted attacks, a basic backdoor | aggregators at every level\n"
"FoggyTrust | yes | no | label flipping, attacks against Krum and trimmed mean, scaling | each aggregation node below the root\n"
"FLVaccin | yes | yes | a fixed 3 by 3 patch, mixed untargeted attacks | root and lower aggregators\n"
"Hier-pFedMe, PHE-FL | yes | yes | none (no defense) | none\n"
"This thesis | yes | yes | Bad-PFL | edge server")
tab_zh = ("表 2.7：本论文相对于最接近的几项研究的位置。\n"
"研究 | 分层 | 个性化 | 评估中的攻击 | 防御作用的位置\n"
"Qin 等（Simple-Tuning） | 否 | 是 | 四种固定触发器的黑盒攻击 | 客户端\n"
"Cui 等（CCS） | 否 | 是 | 优化型触发器，包括 Bad-PFL | 客户端和服务器\n"
"SHIELD | 是 | 否 | 标签翻转、非定向攻击、一个基础后门 | 每一层的聚合器\n"
"FoggyTrust | 是 | 否 | 标签翻转、针对 Krum 和截尾均值的攻击、放大攻击 | 根以下的每个聚合节点\n"
"FLVaccin | 是 | 是 | 固定的 3 乘 3 补丁、混合的非定向攻击 | 根节点和下层聚合器\n"
"Hier-pFedMe、PHE-FL | 是 | 是 | 无（没有防御） | 无\n"
"本论文 | 是 | 是 | Bad-PFL | 边缘服务器")
cards.append(card("T", "表 2.7 对照表（行比草稿多了 FoggyTrust 与 Hier-pFedMe / PHE-FL）", "草稿表 3.3；加行依据 2.9", tab_zh, tab_en, [
 S("加了两行", "草稿表有 5 行（Qin、Cui、SHIELD、FLVaccin、本文）。2.9 现在讲了 FoggyTrust（最接近「中间层持干净数据」）和 Hier-pFedMe / PHE-FL（分层 + 个性化但没有防御），不在表里读者会问。见问题 2。", ""),
 S("单元格的依据", "Qin：2.8 ¶1（四种攻击都只改自己客户端的训练数据、触发器固定）。Cui：Bad-PFL 与 PFedBA 的实验出自你上传的 CCS 全文（LITERATURE 2.2 表 1）。SHIELD、FoggyTrust、FLVaccin：LITERATURE 旧记录，[待核]。", ""),
 C("表号", "写 tex 时是自动编号，PDF 里现在应是表 2.7 或接近；浮动体位置待全章统一调整。", "")]))

p2_en = ("To our knowledge, no study evaluates a defense in a hierarchical personalized system against an optimized personalized trigger. "
"This thesis studies this combination. "
"Our last search for such work was in early December 2026.")
p2_zh = ("据我们所知，没有任何研究在分层的个性化系统中，针对一个优化型的个性化触发器评估过防御。"
"本论文研究的就是这种组合。"
"我们最近一次检索这类工作是在 2026 年 12 月上旬。")
cards.append(card("P2", "¶2 新颖性表述与检索日期", "草稿 3.11 末段（草稿里是 [Check before submission]）", p2_zh, p2_en, [
 M("检索的限度要对你说清", "11-17 与 11-19 的检索、今天的三次检索，都是网页检索，<b>只读到搜索摘要，没有读全文</b>（容器连不上 arxiv 等站点）。所以「据我们所知」是诚实的限定，但我不能说「已穷尽」。投稿前最好你在自己的机器上用 Google Scholar 与 arXiv 再查一次关键词组合，把日期改成那次的。", "见问题 3。"),
 S("删掉了草稿的后半句", "草稿还说「没有任何研究让边缘服务器对离开机构的东西采取行动」。FoggyTrust 的雾节点就是在组内对上传采取行动，所以这半句不能留。", ""),
 S("日期是我加的", "草稿要求「写明检索日期」。我写了「2026 年 12 月上旬」（今天的三次检索）；英文里写月份不写具体日。", "")]))

p3_en = ("Each ingredient of our approach has a precedent, and we claim only the combination. "
"Edge-level personalization exists, but only for accuracy (Hier-pFedMe and PHE-FL). "
"Detection from the statistics of the batch-normalization layers exists in flat settings (CCS and BNGuard). "
"A clean reference at an intermediate node exists in FoggyTrust, a preprint in which the accuracy on CIFAR-10 stays near 0.55 and whose trust scores rely on the clients of a group being similar. "
"What this thesis adds is a test of what these ingredients achieve together against Bad-PFL in a personalized three-tier system, including the cases in which they fail.")
p3_zh = ("我们方法的每个组成部分都有先例，我们只主张它们的组合。"
"边缘级个性化已经存在，但只是为了精度（Hier-pFedMe 与 PHE-FL）。"
"利用批归一化层的统计量做检测，在平面设定下已经存在（CCS 与 BNGuard）。"
"在中间节点上用一份干净数据作参照，在 FoggyTrust 里已经存在，那是一篇预印本，它在 CIFAR-10 上的精度停在 0.55 左右，它的信任分依赖于一组内的客户端彼此相似。"
"本论文增加的是一项检验：在个性化的三层系统中，这些组成部分合在一起对 Bad-PFL 能达到什么效果，包括它们失效的情形。")
cards.append(card("P3", "¶3 措辞底线：每个成分都有先例（新写，一段）", "`INTEGRATION-PLAN.md` 第 110 行的措辞底线；提纲 2.10 ¶2", p3_zh, p3_en, [
 S("FoggyTrust 一句里的数", "「CIFAR-10 精度约 0.55」「预印本」「信任分依赖组内相似」来自 LITERATURE 对 FoggyTrust 全文的记录（提醒「引用时如实描述」）。我没有重读，[待核]。如果你觉得对一篇别人的论文写「精度停在 0.55」太直白，可以删这半句，只留「预印本」与「依赖组内相似」。", ""),
 S("最后一句的措辞", "这一句把本文的贡献说成「检验」，包括失效的情形。这与第 6 章的结果一致（边缘视角没有检测优势、检测式防御有反馈回路）；我没有把「提出新防御」写成贡献，因为你们的结果是「无检测的边缘防御有效，检测式的不够」，这样写更稳。", "你若想把贡献写得更强，在这里改。"),
 C("为什么单独成段", "提纲 2.10 ¶2 就是「措辞底线」一段；它防止评审说「你们的结构没有新意」。", "")]))

p4_en = ("Two hypotheses guide the experiments. "
"Hypothesis~1 states that clients under one edge are more alike than clients drawn from the whole population (\\cref{eq:edge-homogeneity}), and that a detector at the edge therefore separates malicious from honest updates better than a detector in the cloud. "
"Hypothesis~2 states that an attack that begins late in training is harder to implant, because a converged model is more stable. "
"\\Cref{tab:hypotheses} gives the origin of each hypothesis and the section in which it is tested.\n"
"Table 2.8: The two hypotheses.\n"
"Hypothesis | Logical source | Tested in\n"
"H1: a detector at the edge is stronger than one in the cloud, because clients under one edge are more alike | Section 2.4.2 | Section 4.x (the premise), Section 5.2 (the detection)\n"
"H2: an attack that begins late in training is harder to implant | a converged model is more stable | Section 5.1.2")
p4_zh = ("有两个假设指导实验。"
"假设 1 指出，同一个边缘下的客户端，比从整个客户端群体中抽取的客户端彼此更相似（式 2.x），因此边缘处的检测器比云端的检测器能更好地把恶意更新与诚实更新区分开。"
"假设 2 指出，在训练后期才开始的攻击更难植入，因为收敛后的模型更稳定。"
"表 2.8 给出每个假设的来源，以及检验它的章节。\n"
"表 2.8：两个假设。\n"
"假设 | 逻辑来源 | 检验位置\n"
"H1：边缘处的检测器比云端的更强，因为同一边缘下的客户端彼此更相似 | 第 2.4.2 节 | 第 4.x 节（前提）、第 5.2 节（检测）\n"
"H2：在训练后期才开始的攻击更难植入 | 收敛后的模型更稳定 | 第 5.1.2 节")
cards.append(card("P4", "¶4 两个假设（H1、H2）与假设表", "提纲 2.10 ¶3（12-03 你定：只提 H1、H2，不放结果列）", p4_zh, p4_en, [
 ok("按你的决定", "只提 H1、H2，不列 H3；表里没有「结果」列，不剧透（H1 与 H2 都被结果否定，结果留给 5.1.2、5.2、第 6 章）。", ""),
 S("H1 的「前提」与「检测」分开写", "H1 实际包含两层：前提（边缘内更相似，式 2.4.2 的那条不等式）和结论（检测更强）。4.x 节测前提（总变差 0.79 / 0.54 / 1.00），5.2 节测检测。表里分开写，是因为正是这两层的结果不一致（前提成立但弱、检测优势不存在）。", ""),
 S("H2 的「逻辑来源」是推理，不是文献", "「收敛后的模型更稳定所以更难植入」是你的假设背后的理由，我没有找到引文。如果你有理由引用某篇，请说；否则按「合理的预期」写，不装作文献结论。", ""),
 C("节号", "表里的「4.x」是数据划分一节（<code>sec:data-partition</code>，编译后填真实号）；H1 的检验节 <code>sec:observability</code>、H2 的 <code>sec:implantation</code>。", "")]))

i_en = ("This chapter gives the background of the thesis and reviews the work on which it builds. "
"Sections 2.1 to 2.5 introduce federated learning, data heterogeneity, personalization, the hierarchical architecture, and backdoor attacks. "
"Sections 2.6 to 2.9 review the defenses and argue that heterogeneity and hierarchy weaken their assumptions, ask whether personalization defends by itself, and survey the related work. "
"Section 2.10 states the research gap and the two hypotheses that the experiments test.")
i_zh = ("本章给出本论文的背景，并回顾本论文所依托的工作。"
"第 2.1 至 2.5 节介绍联邦学习、数据异质性、个性化、分层架构和后门攻击。"
"第 2.6 至 2.9 节回顾各种防御，论证异质性与分层结构会削弱它们的假设，询问个性化本身是否构成防御，并综述相关工作。"
"第 2.10 节陈述研究空白，并提出实验所检验的两个假设。")
cards.append(card("I", "章导读（重写，4 句）", "提纲「章导读（≤ 4 句）」；现稿是 8 行逐节复述", i_zh, i_en, [
 S("现稿的两处不再成立", "(1) 现稿第 7 行指向旧的「简短相关工作」，已经过期。(2) 现稿最后一句「系统的正常运行留在本章，攻击与防御留给第 3 章」不对：第 3 章现在只有形式化与指标、系统模型、威胁模型，攻防文献全在第 2 章。", "已删。"),
 S("写成 4 句", "往届论文的章导读都是一段话、不逐节复述（STYLE 9.7）；这里一句交代目的，三句交代 2.1–2.10 的分组。", ""),
 C("节号", "写 tex 时用 \\Cref，不手写数字。", "")]))

qs = [
 dict(id="Q1", title="问题 1：要不要把 SHFL 加进 2.9 的 ¶1",
      why="<b>背景</b>：今天检索又看到 SHFL（Secure Hierarchical Federated Learning Framework for Edge Networks，arXiv 2409.15067，2024）。LITERATURE 的记录是：边缘选客户端过滤投毒、云端用凸优化聚合；没有干净数据参照，没用优化型触发器。它属于 2.9 ¶1 那一类（分层联邦学习的防御），目前没写进去。我没读过它的全文，只有搜索摘要与 LITERATURE 的一行。<b>三个办法</b>：(a) 在 ¶1 加一句「SHFL 在边缘层选择客户端，并在云端用一个新的聚合规则」（[待核]，我倾向，因为它最接近「边缘层选客户端」，漏掉评审会问）；(b) 不加，保持 2.9 现状；(c) 等你发 PDF 后再决定。<b>你要判断</b>：选哪个。",
      opts=[dict(v="add", t="(a) 加一句，标 [待核]", rec=True), dict(v="no", t="(b) 不加"), dict(v="wait", t="(c) 等 PDF")]),
 dict(id="Q2", title="问题 2：对照表要不要多两行",
      why="<b>背景</b>：草稿表只有 5 行（Qin、Cui、SHIELD、FLVaccin、本文）。2.9 之后读者会期待看到 FoggyTrust 与 Hier-pFedMe / PHE-FL。<b>三个办法</b>：(a) 用我上面的 7 行表（我倾向）；(b) 回到草稿的 5 行；(c) 去掉 Hier-pFedMe / PHE-FL 那行（它们没有防御，「评估中的攻击」与「防御位置」两栏都是「无」，信息少）。<b>你要判断</b>：选哪个。",
      opts=[dict(v="seven", t="(a) 7 行", rec=True), dict(v="five", t="(b) 5 行"), dict(v="six", t="(c) 6 行，去掉 Hier-pFedMe / PHE-FL")]),
 dict(id="Q3", title="问题 3：新颖性表述写到什么程度",
      why="<b>背景</b>：见 P2 的第一条意见。我写的是「据我们所知…；我们最近一次检索是在 2026 年 12 月上旬」。<b>三个办法</b>：(a) 就这样写，投稿前你在自己的机器上用 Google Scholar 与 arXiv 再查一次，把日期改成那次（我倾向）；(b) 不写检索日期，只写「据我们所知」；(c) 写成更弱的「我们没有找到」。<b>你要判断</b>：选哪个。",
      opts=[dict(v="date", t="(a) 写日期，投稿前你再查", rec=True), dict(v="noDate", t="(b) 只写「据我们所知」"), dict(v="weak", t="(c) 「我们没有找到」")]),
]
write("/tmp/s210a1-data.js", cards, qs)
print("ok")
