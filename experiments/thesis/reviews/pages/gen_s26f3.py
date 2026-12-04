import sys; sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
N = lambda s: "<mark>" + s + "</mark>"
cards=[]
cards.append(card("A","怎么看这一页（先看这一条）","「federation」换词 落实稿",
 "上一页 <code>s26f2</code> 读回：F1 标「要改」，批注：「把 federation 这个词换掉，除非你能给我找到证据有人这样使用过」。<b>答复：我没有证据，所以换掉。</b>「federation」当作「一次联邦学习里的客户端集合」用，是我顺手用的，我没有查到任何引用里这样用；你的 2.1–2.5 里也没有用它。第 2 章现在<b>一处都不剩</b>（原来两处：2.6.2 末段、2.6.3 末段）。这一页两张卡，各是一处替换。<mark>黄色底</mark>是改动的词。\n顺带：第 3 章旧稿 <code>03_adversary.tex</code> 第 70 行还有一处「In heterogeneous federations」，是旧文字，我没动，第 3 章重写时再换。",
 "（本条无英文。）",
 [("C","换词的选择","2.6.2：「代表整个联邦」→「代表所有客户端」；2.6.3：「同一个联邦」→「同一组良性客户端」。没有引入新词，也没有改论点。","")]))
cards.append(card("F1","2.6.2 失效模式段的末句","新 tex 2.6.2 末段",
 "第二是异质性。当良性更新分散开时，多数方向不再存在。Krum 于是选择一个客户端来" + N("代表所有客户端") + "，在非独立同分布数据下，即使没有攻击，它也会丢弃大部分信息。",
 "The second is heterogeneity. When benign updates are spread out, a majority direction no longer exists. Krum then selects one client to " + N("represent all clients") + ", and under non-IID data it discards most of the information even without an attack.",
 [("ok","只换了一个词组","原来是「represent the federation」。","")]))
cards.append(card("F2","2.6.3 最后一段","新 tex 2.6.3 末段",
 "CerP（2.5.2 节）直接攻击这一类防御。它加入一项，使共谋者的投毒模型彼此不至于太相似，从而制造出防御期望良性客户端具有的那种多样性。FoolsGold 的假设与 2.6.2 节的假设也朝相反的方向拉。Krum 预设良性更新彼此靠得近，FoolsGold 预设它们彼此不同，所以只有共谋者才相像。这是关于良性客户端的两个相反的陈述，所以它们不能同时描述" + N("同一组良性客户端") + "。本章后面有一节论证：在本文设定下，异质性的程度决定这两种预设中哪一种更接近事实，如果有的话。",
 "CerP (Section 2.5.2) attacks this family directly. It adds a term that keeps the poisoned models of the colluders from being too similar to each other, and so it creates the diversity that the defense expects from benign clients. The assumption of FoolsGold and that of Section 2.6.2 also pull in opposite directions. Krum presupposes that benign updates lie close together, and FoolsGold presupposes that they differ from each other, so that only colluders are alike. These are opposite statements about the benign clients, so they cannot both describe " + N("the same set of benign clients") + ". A later section of this chapter argues that the degree of heterogeneity in the setting of this thesis decides which of the two presuppositions, if any, is closer to the truth.",
 [("ok","只换了一个词组","原来是「the same federation」。","")]))
write(sys.argv[1],cards,[])
