import sys, io, contextlib
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write, ok
_out = sys.argv[1]
sys.argv = [sys.argv[0], "/tmp/_s266a1_unused.js"]
with contextlib.redirect_stdout(io.StringIO()):
    import importlib.util
    spec = importlib.util.spec_from_file_location("a1", "/home/user/tf-dpfl/experiments/thesis/reviews/pages/gen_s266a1.py")
    a1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(a1)
M = lambda s: "<mark>" + s + "</mark>"
cards = []

cards.append(card("A", "怎么看这一页（先看这一条）", "2.6.6–2.6.7 落实稿",
 "上一页 <code>s266a1</code> 读回：P1–P7 全部打 ✔；<b>Q1 = (a) 每小节一句指路；Q2 = (b) 写一句、标明据摘要；Q3 = (a) 放表 2.5</b>。没有 ✎ 批注，所以我只做了这三个选择带来的改动。\n这一页是写进 <code>02_preliminaries_and_rw.tex</code> 并编译后的<b>最终文字</b>（从 PDF 取，节号、式号、表号都是编译出来的），英文栏 + 中文全译。<mark>黄色底</mark> = 与你审过的稿不同、或我新加的内容。其余与 <code>s266a1</code> 的改写逐字相同。\n编译：<b>0 个错误、4 个未定义引用（与之前相同的 4 个）、0 个未定义文献</b>；thesis 测试 46 passed、1 skipped。\n本页 5 张卡：F1 = 2.6 开头与 FedBN 段的两处补丁；F2 = 2.6.6；F3 = 2.6.7；F4 = 表 2.5；F5 = 术语表与 bib 的改动（无正文）。",
 "（本条无英文。）",
 [("M", "Q2 只落了 Weng 等一句", "你选的是「写一句，标明据摘要」。我只写了 Weng 等（NeurIPS 2020）一句，并核了它的摘要（NeurIPS 论文页面：作者 Weng、Lee、Wu；摘要说「提高对网络对抗样本的鲁棒性会使它更容易受后门攻击」）。FAT / CalFAT 没有写——你的选项说的是「一句」，而它们的摘要我没有核。", "想加联邦对抗训练不稳定那一句，告诉我，我先核摘要再写。"),
  ("C", "表 2.5 与表 2.4 都漂到本章末尾", "编译后表 2.4、2.5 在第 28–29 页（本章 2.6 小节文字在第 20–24 页），页上方留大块空白。是 <code>[t]</code> 浮动体的老问题（2.4 一直如此），我把 2.5 改成 <code>[htbp]</code> 仍没有靠近。留到全章版面最后统一处理。", "")]))

# F1
cards.append(card("F1", "2.6 开头新加一句；FedBN 段加指向 2.6.6 的 \\cref", "新 tex 2.6 开头、2.3 FedBN 段",
 "这一节回顾联邦学习中针对后门攻击的防御。我们按每种防御区分良性更新与恶意更新所依据的假设来分组，而不是按机制分。由此得到五类，2.6.1 至 2.6.5 节依次介绍，表 2.4 作了概括。这样分组是有意的。本章后面有一节论证：在本文的设定下，失效的是这些假设，而不是任何单一防御的设计。" + M("最后两小节，即 2.6.6 和 2.6.7 节，性质不同。它们介绍 BN 层的统计量和对抗样本，其中一些防御和 2.5.2 节的攻击依赖于它们。") + "\n（2.3 节，FedBN 段全文）基于局部批归一化的非独立同分布特征联邦学习（FedBN）[14] 让所有批归一化（BN）层保持私有，其余参数像 FedAvg 一样聚合。BN 层" + M("（2.6.6 节）") + "用均值和方差对一层的特征做归一化，它在训练时在当前批上估计这两个量，并为推理保留它们的滑动平均。BN 层的统计量概括了一个客户端特征的一阶矩和二阶矩。把它们在特征分布不同的客户端之间取平均，得到的归一化常数与任何一个客户端都不吻合。让 BN 层保持本地，就在共享权重起作用之前对齐了每个客户端的特征。在本文中，BN 运行统计量是私有的，含义见第 3.5 节。",
 "This section reviews defenses against backdoor attacks in FL. We group them by the assumption on which each one tells benign updates from malicious ones, and not by mechanism. This gives five classes, which Sections 2.6.1 to 2.6.5 present and Table 2.4 summarizes. The grouping is deliberate. A later section of this chapter argues that, in the setting of this thesis, it is these assumptions that fail, and not the design of any single defense. " + M("The last two subsections, Sections 2.6.6 and 2.6.7, are of a different kind. They introduce the statistics of BN layers and adversarial examples, on which some of these defenses and the attacks of Section 2.5.2 rely.") + "\n(Section 2.3, full FedBN paragraph) Federated Learning on NON-IID Features Via Local Batch Normalization (FedBN) [14] keeps all Batch Normalization (BN) layers private and aggregates the other parameters as in FedAvg. A BN layer " + M("(Section 2.6.6)") + " normalizes the features of one layer by their mean and variance, which it estimates on the current batch during training and keeps as running averages for inference. The statistics of a BN layer summarize the first and second moments of the features of one client. Averaging them across clients with different feature distributions gives normalization constants that fit none of the clients. Keeping the BN layers local aligns the features of each client before the shared weights act. In this thesis, the BN running statistics are private in the sense defined in Section 3.5.",
 [("ok", "回答你的批注：之前的「……」只是我在页面卡片里的省略写法，tex 里没有省略号", "你问「normalizes the features of one layer by their mean and variance, …」的省略号是不是真写进去了。<b>没有</b>：tex 里这一段是完整的句子，是我在上一页卡片里为了短而缩写，违反了你要求的「给完整文字」。这一版把 FedBN 段全文贴出来，唯一改动是黄色的「(Section 2.6.6)」。", ""),
  ("ok", "两处都是原来的 TODO 的落实", "2.6 开头的 TODO 与 FedBN 段的 TODO 都已清除。", ""),
  ("C", "「其中一些防御和 2.5.2 节的攻击依赖于它们」要你确认", "BN 统计量被 BNGuard / CCS 用、FedBN 动它；对抗样本被 Bad-PFL（2.5.2 节）与 CCS / SAU 用——这句与两节内容一致，但措辞是我写的。", "")]))

# F2: 2.6.6 final
en2 = (a1.P1_EN.replace("introduces batch normalization (BN), because", "introduces " + M("BN") + ", because")
       + "\n" + a1.P2_EN + "\n" + a1.P3_EN + " " + M("Section 4.3.4 uses BN statistics at the edge server for clustering and reference-based filtering."))
zh2 = (a1.P1_ZH.replace("本小节介绍批归一化（BN），因为", "本小节介绍 " + M("BN") + "，因为")
       + "\n" + a1.P2_ZH + "\n" + a1.P3_ZH + " " + M("第 4.3.4 节在边缘服务器上用 BN 统计量做聚类与参照过滤。"))
cards.append(card("F2", "2.6.6 批归一化及其统计量（最终文字）", "新 tex 2.6.6，PDF 第 19–22 页",
 zh2, en2,
 [("ok", "与审过的稿相同，除两处", "① 末尾加了 Q1 的指路句（黄色）；② 「batch normalization (BN)」在编译后只印成「BN」——缩写在 2.3 的 FedBN 段已经展开过，术语表只在首次使用时展开。节标题里仍是全称 Batch Normalization。", ""),
  ("ok", "引用号", "编译后的引用号：Ioffe & Szegedy [38]、Hsieh 等 [39]、BNGuard [40]、CCS [41]、HDBSCAN [42]。", ""),
  ("C", "「Non-IID」的大小写", "术语表把它印成「Non-IID」（句中与你前几节一致）；这里的 IID 印成「IID」。", "")]))

# F3: 2.6.7 final
en3 = (a1.P4_EN.replace("fast gradient sign method (FGSM)", M("Fast Gradient Sign Method (FGSM)")).replace("projected gradient descent (PGD)", M("Projected Gradient Descent (PGD)"))
       + "\n" + a1.P5_EN + "\n" + a1.P6_EN.replace("SAU [wei2023sau]", M("Shared Adversarial Unlearning (SAU)") + " [wei2023sau]")
       .replace("Chapter 4 studies adversarial training", M("Adversarial training also has a cost for the backdoor side. According to its abstract, the study of Weng et al. [weng2020tradeoff] finds that increasing the robustness of a network to adversarial examples makes it more vulnerable to backdoor attacks.") + "\n" + M("Section 4.3.3") + " studies adversarial training"))
zh3 = (a1.P4_ZH.replace("快速梯度符号法（FGSM）", M("快速梯度符号法（FGSM）")).replace("投影梯度下降（PGD）", M("投影梯度下降（PGD）"))
       + "\n" + a1.P5_ZH + "\n" + a1.P6_ZH.replace("SAU [wei2023sau]", M("共享对抗遗忘（SAU）") + " [wei2023sau]")
       .replace("第 4 章研究在上传之前", M("对抗训练对后门一侧也有代价。根据其摘要，Weng 等 [weng2020tradeoff] 的研究发现，提高网络对对抗样本的鲁棒性会使它更容易受到后门攻击。") + "\n" + M("第 4.3.3 节") + "研究在上传之前"))
cards.append(card("F3", "2.6.7 对抗样本与对抗训练（最终文字）", "新 tex 2.6.7，PDF 第 22–24 页",
 zh3, en3,
 [("ok", "与审过的稿相同，除三类改动", "① Q2：加了 Weng 等一句（黄色，句中标明「根据其摘要」）；② Q1：末句由「第 4 章」改成编译出的「第 4.3.3 节」；③ 术语表在首次使用时展开 FGSM、PGD、SAU 的全称（黄色），所以句子里第一次出现的缩写前多了全称。", ""),
  ("ok", "引用号", "Szegedy 等 [43]、Goodfellow 等 [44]、Madry 等 [45]、Wang 等 [46]、SAU [47]、Weng 等 [48]。", ""),
  ("M", "SAU 与 Weng 等两句仍是摘要级 / 笔记级", "见 A 卡与上一页：SAU 一句来自仓库笔记与实现，Weng 等一句来自摘要。", "")]))

# F4
cards.append(card("F4", "表 2.5（最终）", "新 tex，PDF 第 57 页（本章第 29 页）",
 a1.P7_ZH.replace("表 2.5：", "表 2.5：").replace("\n", "\n"), a1.P7_EN,
 [("ok", "内容与审过的表相同", "六列、两行；列宽调过两次，使表不超出版心。", ""),
  ("C", "表在本章末尾，与它的文字隔 8 页", "见 A 卡。", "")]))

# F5
cards.append(card("F5", "术语表与 bib 的改动（无正文）", "<code>00_acronyms.tex</code>、<code>main.bib</code>",
 "术语表：新增 FGSM（Fast Gradient Sign Method）。\nbib：新增 <code>ioffe2015batch</code>（ICML 2015，PMLR 37:448–456）、<code>hsieh2020non</code>（ICML 2020，PMLR 119；<b>页码未核，没写</b>）、<code>szegedy2014intriguing</code>（ICLR 2014）、<code>goodfellow2015explaining</code>（ICLR 2015）、<code>wang2019neural</code>（IEEE S&P 2019，pp.707–723）、<code>weng2020tradeoff</code>（NeurIPS 33，2020；<b>页码未核，没写</b>）。\n改：<code>cui2026ccs</code> 作者补全名（Cui, Qi; Wang, Xuebo; Chen, Xianyi; Wang, Qianqian; Fu, Zhangjie）；<code>xu2025bnguard</code> 由 arXiv 条目改成 MobiHoc 2025（pp.181–190，DOI 10.1145/3704413.3764465）。",
 "（本条无英文。）",
 [("ok", "页码", "Ioffe & Szegedy 的 448–456 取自 BNGuard 论文参考文献 [15]（它在 PDF 里给了页码）；Neural Cleanse 的 707–723 来自上一轮的核对。Hsieh 与 Weng 的页码我没有可靠出处，留空。", ""),
  ("ok", "作者列表已对 PDF 首页", "Szegedy 等七位、Goodfellow 等三位、Neural Cleanse 的七位（Wang、Yao、Shan、Li、Viswanath、Zheng、Zhao，PDF 首页已核）、Ioffe & Szegedy 两位、Hsieh 等四位、Madry 等五位，都取自上传的 PDF 首页；Weng 等三位取自 NeurIPS 论文页面。", "")]))
write(_out, cards, [])
print(len(cards))
