import sys; sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
N = lambda s: "<mark>" + s + "</mark>"
cards=[]
cards.append(card("A","怎么看这一页（先看这一条）","2.6.3 末段 落实稿",
 "上一页 <code>s26f1</code> 读回：F1（2.6 开头、2.6.1、2.6.2）、F3（2.6.4、2.6.5）、F4（表 2.4）✔；<b>F2（2.6.3）你标「要改」</b>，批注：「“in some federations” 是真实存在的说法吗？」。这一页只有一张卡 F1：2.6.3 的最后一段，已按批注改完。<mark>黄色底</mark>是改动的句子。",
 "（本条无英文。）",
 [("M","答复你的问题：不是文献里的说法，是我加的，而且没有出处","「in some federations」（「每一种预设在有些联邦里成立、在另一些里不成立」）是我自己加的概括，没有任何引用支撑——我没有读过这两篇论文的原文，不能说它们各自「在哪些联邦里成立」。同一句里的「两种防御都没有度量它们所预设的异质性」也站不稳：FoolsGold 本身就在算客户端之间的两两余弦相似度，说它「没度量」容易被反驳。两处都删。留下的只有从两条预设本身的字面意思就能推出的东西：它们是关于良性客户端的相反陈述，所以不能同时描述同一个联邦。","")]))
EN=("CerP (Section 2.5.2) attacks this family directly. It adds a term that keeps the poisoned models of the colluders from being too similar to each other, and so it creates the diversity that the defense expects from benign clients. The assumption of FoolsGold and that of Section 2.6.2 also pull in opposite directions. Krum presupposes that benign updates lie close together, and FoolsGold presupposes that they differ from each other, so that only colluders are alike. "
 + N("These are opposite statements about the benign clients, so they cannot both describe the same federation.") + " A later section of this chapter argues that the degree of heterogeneity in the setting of this thesis decides which of the two presuppositions, if any, is closer to the truth.")
ZH=("CerP（2.5.2 节）直接攻击这一类防御。它加入一项，使共谋者的投毒模型彼此不至于太相似，从而制造出防御期望良性客户端具有的那种多样性。FoolsGold 的假设与 2.6.2 节的假设也朝相反的方向拉。Krum 预设良性更新彼此靠得近，FoolsGold 预设它们彼此不同，所以只有共谋者才相像。"
 + N("这是关于良性客户端的两个相反的陈述，所以它们不能同时描述同一个联邦。") + "本章后面有一节论证：在本文设定下，异质性的程度决定这两种预设中哪一种更接近事实，如果有的话。")
cards.append(card("F1","2.6.3 最后一段","新 tex 2.6.3 末段（F2 按你的批注改）",ZH,EN,
 [("M","删掉的两句，以及这一段还剩的论点","删：「每一种预设在有些联邦里成立、在另一些里不成立，而且两种防御都没有度量……」和「把两者用到同一个联邦上，这种张力就暴露出来」（后一句是前一句的转述，没有独立内容）。新句只做一件事：两条预设互相矛盾，所以不能同时描述同一个联邦。末句「异质性的程度决定哪一种预设更接近事实」仍是本文自己的论点（本章后面一节要论证），没有改。","本段其余句子与 s26f1 相同。若你觉得末句也该删到只剩「后面论证」，在 ✎ 里说。")]))
write(sys.argv[1],cards,[])
