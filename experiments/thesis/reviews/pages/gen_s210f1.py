import sys
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write, ok
S = lambda n, s, f="": ("S", n, s, f)
M = lambda n, s, f="": ("M", n, s, f)
cards = [card("F0", "改了什么（请先看这一条）", "落实 s210a1 与 s29c1",
"<b>落实了你的全部选择。</b>s210a1 全部点 ✔；问题 1 选 (a)：2.9 ¶1 加了 SHFL 一句；问题 2 选 (a)：对照表 7 行；问题 3 选 (a)：写「2026 年 12 月上旬」的检索日期。s29c1 全部点 ✔；问题 1 选 (c)：永远不写「DARCS 那一类」（所以那半句不会加回去，我也不再向你要那一篇）；问题 2 选 (a)：¶6 保留「SHIELD 与 Al-Maslamani 也假设边缘可信」。\n"
"<b>tex 的改动：</b>(1) 第 2 章新增 2.10「Research Gap and Hypotheses」，含表 2.6（对照表）与表 2.7（假设表）；(2) 章导读重写成 4 句；(3) 2.9 ¶1 加 SHFL 一句，bib 加 SHFL 条目（作者取自 arXiv 列表：Tavallaie、Thilakarathna、S. Seneviratne、A. Seneviratne、Zomaya）；(4) 第 3 章里残留的半句「Research Gap」节删除，标签 <code>sec:research-gap</code> 由 2.10 接管；(5) 表 2.6 的列宽调过，免得最后一列被挤成一个字一行。\n"
"<b>编译：</b>0 个错误，4 个未定义引用（基线），1 个未定义文献（<code>TODO-RoHFL2023</code>，等你给 RoHFL 的摘要）；论文测试照旧。表 2.6、2.7 目前都漂到本章末（第 34–35 页），留到全章版面统一处理。\n"
"<b>说明：</b>2.9 的落实稿 <code>s29f1</code> 里没有任何状态记录，所以 ¶1、¶2、¶6 以外的几段（路线图、FLVaccin、平面设定、边缘级个性化）我按你在 <code>s29a1</code> 上的 ✔ 处理——文字与那一版相同。如果你想再看一遍，说一声。", "", [])]

add_en = ("SHFL [53] selects clients at the edge level and aggregates at the cloud with a method based on convex optimization.")
add_zh = ("SHFL [53] 在边缘层选择客户端，并在云端用一种基于凸优化的方法进行聚合。")
cards.append(card("F1", "2.9 ¶1 新增的一句（SHFL）", "s210a1 问题 1 (a)", add_zh, add_en, [
 S("依据只是搜索结果摘要", "摘要写的是「边缘层的客户端选择算法 + 云端基于凸优化的聚合方法，针对分层联邦学习中的投毒攻击」。我没有读全文，也没写它用的是什么攻击；LITERATURE 的旧记录说「无干净数据参照、非优化触发器后门」，我没有写进正文。[待核：SHFL 原文]", "这一句放在 Al-Maslamani 之后、FoggyTrust 之前。")]))

i_en = ("This chapter gives the background of the thesis and reviews the work on which it builds. "
"Section 2.1 to Section 2.5 introduce federated learning, data heterogeneity, personalization, the hierarchical architecture, and backdoor attacks. "
"Section 2.6 to Section 2.9 review the defenses and argue that heterogeneity and hierarchy weaken their assumptions, ask whether personalization defends by itself, and survey the related work. "
"Section 2.10 states the research gap and the two hypotheses that the experiments test.")
i_zh = ("本章给出本论文的背景，并回顾本论文所依托的工作。"
"第 2.1 节至第 2.5 节介绍联邦学习、数据异质性、个性化、分层架构和后门攻击。"
"第 2.6 节至第 2.9 节回顾各种防御，论证异质性与分层结构会削弱它们的假设，询问个性化本身是否构成防御，并综述相关工作。"
"第 2.10 节陈述研究空白，并提出实验所检验的两个假设。")
cards.append(card("F2", "章导读（第 2 章开头）", "最终文字（编译出的 PDF 第 2 页）", i_zh, i_en, [
 S("与你审过的稿相同，只有一处排版", "「Section 2.1 to Section 2.5」是 \\Cref 自动生成的写法，带两个「Section」，读起来略重复。想写成「Sections 2.1 to 2.5」可以改，但那要手写节号，节号一变就错。", "要不要改，你定；我倾向不改。")]))

p1_en = ("Three observations from this chapter define the gap. "
"First, personalization alone is not a structural defense, because Bad-PFL passes through it (Section 2.8). "
"Second, the assumptions behind the defenses of Section 2.6 weaken under heterogeneity and under hierarchy (Section 2.7). "
"Third, work on hierarchical FL has evaluated defenses against weak or untargeted attacks, and the one defense that combines hierarchy and personalization reports accuracy only (Section 2.9). "
"Defenses at the intermediate level do exist, as SHIELD and FoggyTrust show, but none was built for personalized models, and none was tested against an optimized personalized trigger. "
"The edge layer, for its part, has so far served to save communication or to raise accuracy (Section 2.4.2). "
"Table 2.6 places the closest studies on four dimensions.")
p1_zh = ("本章的三点观察界定了研究空白。"
"第一，个性化本身不是结构性的防御，因为 Bad-PFL 能穿透它（第 2.8 节）。"
"第二，第 2.6 节中那些防御所依赖的假设，在异质性和分层结构下会减弱（第 2.7 节）。"
"第三，针对分层联邦学习的工作，评估防御时用的都是较弱的或非定向的攻击，而唯一把分层与个性化结合起来的防御只报告精度（第 2.9 节）。"
"中间层的防御确实存在，SHIELD 与 FoggyTrust 就是例子，但没有一个是为个性化模型设计的，也没有一个用优化型的个性化触发器检验过。"
"至于边缘层，它到目前为止的作用是节省通信或提高精度（第 2.4.2 节）。"
"表 2.6 把最接近的几项研究放在四个维度上做了比较。")
cards.append(card("F3", "2.10 ¶1 三点观察", "最终文字（PDF 第 33 页起）", p1_zh, p1_en, [ok("与你审过的稿相同", "")]))

t_en = ("Table 2.6: Position of this thesis relative to the closest studies.\n"
"Study | Hierarchy | Personalized | Attack in the evaluation | Where the defense acts\n"
"Qin et al. (Simple-Tuning) | no | yes | four fixed-trigger black-box attacks | client\n"
"Cui et al. (CCS) | no | yes | optimized triggers, including Bad-PFL | client and server\n"
"SHIELD | yes | no | label flipping, untargeted attacks, a basic backdoor | aggregators at every level\n"
"FoggyTrust | yes | no | label flipping, attacks against Krum and trimmed mean, scaling | each aggregation node below the root\n"
"FLVaccin | yes | yes | a fixed 3 by 3 patch, mixed untargeted attacks | root and lower aggregators\n"
"Hier-pFedMe, PHE-FL | yes | yes | none (no defense) | none\n"
"This thesis | yes | yes | Bad-PFL | edge server")
t_zh = ("表 2.6：本论文相对于最接近的几项研究的位置。\n"
"研究 | 分层 | 个性化 | 评估中的攻击 | 防御作用的位置\n"
"Qin 等（Simple-Tuning） | 否 | 是 | 四种固定触发器的黑盒攻击 | 客户端\n"
"Cui 等（CCS） | 否 | 是 | 优化型触发器，包括 Bad-PFL | 客户端和服务器\n"
"SHIELD | 是 | 否 | 标签翻转、非定向攻击、一个基础后门 | 每一层的聚合器\n"
"FoggyTrust | 是 | 否 | 标签翻转、针对 Krum 和截尾均值的攻击、放大攻击 | 根以下的每个聚合节点\n"
"FLVaccin | 是 | 是 | 固定的 3 乘 3 补丁、混合的非定向攻击 | 根节点和下层聚合器\n"
"Hier-pFedMe、PHE-FL | 是 | 是 | 无（没有防御） | 无\n"
"本论文 | 是 | 是 | Bad-PFL | 边缘服务器")
cards.append(card("F4", "表 2.6 对照表（7 行）", "最终文字（PDF 第 34 页）", t_zh, t_en, [
 S("列标题小改", "「Personalization」改成「Personalized」，是为了让这一列在窄栏里放得下。内容不变。", ""),
 S("版面", "表目前漂到本章末，与表 2.3–2.5 一样，留到全章版面统一处理。", "")]))

p2_en = ("To our knowledge, no study evaluates a defense in a hierarchical personalized system against an optimized personalized trigger. "
"This thesis studies this combination. "
"Our last search for such work was in early December 2026.")
p2_zh = ("据我们所知，没有任何研究在分层的个性化系统中，针对一个优化型的个性化触发器评估过防御。"
"本论文研究的就是这种组合。"
"我们最近一次检索这类工作是在 2026 年 12 月上旬。")
cards.append(card("F5", "2.10 新颖性表述与检索日期", "最终文字", p2_zh, p2_en, [
 S("投稿前要做的一件事", "这句话的依据是网页检索，只读到摘要。投稿前请你在自己的机器上用 Google Scholar 与 arXiv 再查一次关键词组合（hierarchical、personalized、backdoor、Bad-PFL、edge），把「2026 年 12 月上旬」改成那次的月份。我已经在 current-focus 里记了这件事。", "")]))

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
cards.append(card("F6", "2.10 措辞底线（每个成分都有先例）", "最终文字", p3_zh, p3_en, [
 ok("与你审过的稿相同", "FoggyTrust 的「0.55」已被你发的摘要证实（CIFAR-10 最高 0.5501，放大攻击下 SCAFFOLD 0.5559）；「依赖组内相似」也是摘要写明的设计前提。")]))

p4_en = ("Two hypotheses guide the experiments. "
"Hypothesis 1 states that clients under one edge are more alike than clients drawn from the whole population (Equation (2.10)), and that a detector at the edge therefore separates malicious from honest updates better than a detector in the cloud. "
"Hypothesis 2 states that an attack that begins late in training is harder to implant, because a converged model is more stable. "
"Table 2.7 gives the origin of each hypothesis and the section in which it is tested.\n"
"Table 2.7: The two hypotheses.\n"
"Hypothesis | Logical source | Tested in\n"
"H1: a detector at the edge is stronger than one in the cloud, because clients under one edge are more alike | Section 2.4.2 | Section 4.6 (the premise), Section 5.2 (the detection)\n"
"H2: an attack that begins late in training is harder to implant | a converged model is more stable | Section 5.1.2")
p4_zh = ("有两个假设指导实验。"
"假设 1 指出，同一个边缘下的客户端，比从整个客户端群体中抽取的客户端彼此更相似（式 (2.10)），因此边缘处的检测器比云端的检测器能更好地把恶意更新与诚实更新区分开。"
"假设 2 指出，在训练后期才开始的攻击更难植入，因为收敛后的模型更稳定。"
"表 2.7 给出每个假设的来源，以及检验它的章节。\n"
"表 2.7：两个假设。\n"
"假设 | 逻辑来源 | 检验位置\n"
"H1：边缘处的检测器比云端的更强，因为同一边缘下的客户端彼此更相似 | 第 2.4.2 节 | 第 4.6 节（前提）、第 5.2 节（检测）\n"
"H2：在训练后期才开始的攻击更难植入 | 收敛后的模型更稳定 | 第 5.1.2 节")
cards.append(card("F7", "2.10 两个假设与表 2.7", "最终文字（PDF 第 34–35 页）", p4_zh, p4_en, [
 ok("按你的决定", "只提 H1、H2，不列 H3，不放结果列。节号都是编译出的真实号（4.6 = 数据划分；5.2 = 后门的可观测性；5.1.2 = 攻击者所在边缘的植入）。")]))

qs = [dict(id="Q1", title="问题：2.10 与章导读的最终文字是否通过",
           why="<b>背景</b>：上面 F1–F7 就是写进论文的最终文字。<b>你要判断</b>：每张卡点 ✔ 就算通过。第 2 章写完后，剩下的是：RoHFL 的摘要（正文还有一个占位引用）、2.9 里其余几篇的待核、全章的表格版面。",
           opts=[dict(v="ok", t="全部 ✔，第 2 章文字定稿（待核文献除外）", rec=True), dict(v="edit", t="有要改的（已在卡里写）")])]
write("/tmp/s210f1-data.js", cards, qs)
print("ok")
