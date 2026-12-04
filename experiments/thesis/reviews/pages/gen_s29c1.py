import sys
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write, ok
M = lambda n, s, f="": ("M", n, s, f)
S = lambda n, s, f="": ("S", n, s, f)
C = lambda n, s, f="": ("C", n, s, f)
cards = []
cards.append(card("A", "你给的摘要查出了什么（请先看这一条）", "你发来的五篇摘要：SHIELD、SCHFL（101055）、Al-Maslamani、Alqattan 2024、FoggyTrust",
"<b>结论：五篇里有三篇让我改了 2.9 的句子，其中两处是错的，一处是整篇对不上。</b>改动已经写进 tex 并编译（0 错误；未定义文献从 6 个降到 1 个，只剩 RoHFL）。\n"
"<b>(1) Alqattan 的描述不准，已改。</b>摘要说：对非定向攻击，分层系统比平面系统<b>更</b>稳健；只有对定向标签翻转后门，四层最脆弱、三层次之。我原来写成「最深的层级最脆弱」，漏掉了前半，而且把平面系统（2 层）当成了「两层的分层」。<b>好消息：</b>第二句（更深的层级在同样云轮数内多做边缘聚合）被证实，而且有精确的数：云轮 20 次，三层 40 次、四层 120 次边缘聚合。我之前标「没有证据」，现在有了。\n"
"<b>(2) SHIELD 的系统规模写错，已改。</b>摘要说：MNIST / KDD / 5G-NIDD 用 250 个客户端、25 个用户网络，层数是 0 到 3 共四层；CIFAR-10 只用了 100 个客户端、三层。我原来写「三层系统、250 个客户端、25 个网络」，把 CIFAR-10 的层数当成了全部，也没提 CIFAR-10 的规模。\n"
"<b>(3) 「DARCS」这条整篇对不上，已撤掉。</b>你发的这篇（Vehicular Communications，文章号 101055）讲的是<b>秘密共享 + 差分隐私的安全聚合</b>，保护的是「簇头（路边单元）看不到车辆的本地模型」，摘要里没有任何投毒检测或信誉分。而我之前对它的描述（范数 z 分数、余弦、信誉分、攻击是高斯噪声）来自仓库里更早的记录——很可能那是同一作者的另一篇（记录里有一篇 2024 年的版本）。所以我把「信誉分」那半句从 ¶1 删掉（只剩 RoHFL），把这篇挪到 ¶6，作为「边缘服务器不可信」那一类的例子。见问题 1。\n"
"<b>(4) FoggyTrust 基本证实，小改措辞。</b>两层、雾节点持 100 个根数据点、组内 FLTrust、假设组内近似同分布、CIFAR-10 最高 0.5501（SCAFFOLD 在放大攻击下 0.5559）、攻击是 Trim / Krum / 放大 / 标签翻转：与我写的一致。「信任分在组内差异大时不可靠」在摘要里是作者的「注意事项」，不是实验结论，所以我把「报告」改成「指出…可能」。\n"
"<b>(5) Al-Maslamani 基本证实</b>（每个边缘 FoolsGold + MADDPG 信誉；MNIST、10 个边缘、300 客户端、40% 恶意）。<b>但摘要只说「投毒攻击」</b>，没说是后门。我的「后门都是基础的」那句对它未证实，已改成「其中的后门是基础的」。\n"
"<b>(6) 顺带得到一条对我们有用的事实：</b>SHIELD 与 Al-Maslamani 都<b>明说假设中间聚合器 / 边缘服务器是诚实的</b>（SHIELD：假设所有中间聚合器诚实、中心服务器可信；Al-Maslamani：信誉计算阶段假设协作的边缘服务器可信）。这正是我们 3.4 假设的先例，我把它写进了 ¶6（见 C3，需要你同意）。\n"
"<b>摘要没覆盖、仍待核的：</b>RoHFL（你没给）、FLVaccin、FeatShield、RaSA、Hier-pFedMe、PHE-FL，以及 SHIELD「不需要参考数据 / 不假设良性占多数」「六种非定向攻击 + 一个强度可变的后门」（摘要只确认了系统规模与诚实聚合器假设）。", "", [
 S("摘要的限度", "这些是学术网站生成的摘要，不是原文；规模、数字与「明说假设」可以用，细节性的论断我只用了摘要明确写出的。", "")]))

c1_en = ("Defenses for hierarchical FL are few, and most were evaluated against weak attacks. "
"SHIELD [51] applies HDBSCAN recursively at each level. Lower aggregators upload several cluster means instead of a single aggregate, and only the top level chooses among them. "
"The method needs no reference data and does not assume a benign majority. "
"It was evaluated on hierarchies with 250 clients in 25 user networks, and with 100 clients for CIFAR-10, against source-to-target label flipping, six untargeted attacks, and one model-poisoning backdoor whose strength varies. "
"RoHFL [TODO-RoHFL2023] adds reputation scores to norm and similarity checks in vehicular networks. "
"Al-Maslamani et al. [52] run FoolsGold at each edge server and select clients by reinforcement learning, and they evaluated this on MNIST. "
"FoggyTrust [53] gives each aggregation node below the root a small set of clean data and runs FLTrust within its group, for groups of clients that it assumes to be alike. "
"Rassou and Gonzalez note that the trust scores may become unreliable when the clients of a group differ strongly from each other. "
"The attacks in these studies range from label flipping to attacks designed against Krum and trimmed mean, and the backdoors among them are basic ones. "
"None of them evaluates an optimized trigger.")
c1_zh = ("分层联邦学习的防御很少，而且大多数是针对较弱的攻击评估的。"
"SHIELD [51] 在每一层递归地使用 HDBSCAN。下层的聚合器上传若干个簇均值，而不是一个聚合结果，只有顶层在它们之间做选择。"
"这个方法不需要参考数据，也不假设良性客户端占多数。"
"它在这样的分层结构上评估：250 个客户端分在 25 个用户网络里，CIFAR-10 则用 100 个客户端；攻击包括源到目标的标签翻转、六种非定向攻击，以及一个强度可变的模型投毒后门。"
"RoHFL [TODO-RoHFL2023] 在车联网中为范数检查和相似度检查加上了信誉分。"
"Al-Maslamani 等人 [52] 在每个边缘服务器上运行 FoolsGold，并用强化学习来选择客户端，他们是在 MNIST 上评估的。"
"FoggyTrust [53] 给根节点以下的每个聚合节点一小份干净数据，并在该节点的组内运行 FLTrust，它假设各组内的客户端彼此相似。"
"Rassou 和 Gonzalez 指出，当一组内的客户端彼此差异很大时，信任分可能变得不可靠。"
"这些研究里的攻击从标签翻转，到针对 Krum 和截尾均值设计的攻击，其中的后门也都是基础的后门。"
"它们都没有评估优化型触发器。")
cards.append(card("C1", "¶1 分层联邦学习的防御（改了 4 处）", "你发的 SHIELD / Al-Maslamani / FoggyTrust 摘要", c1_zh, c1_en, [
 M("SHIELD 的规模", "改成「250 客户端分在 25 个用户网络，CIFAR-10 用 100 个客户端」，删掉「三层」。摘要的层数写法（L = 3、层号 0–3）容易读成三层也容易读成四层，所以我不在正文里数层，只写规模。", "你若坚持要写层数，请看原文的图 2。"),
 M("删掉 DARCS（高斯噪声也随之删掉）", "原句「RoHFL 和 HaghighiFard 与 Coleri 的基于聚类的方案加上信誉分」与你发的这篇不符，已撤；「高斯噪声」那一项只由这条记录支撑，也一并删掉。RoHFL 一句不变（仍待核）。", "见问题 1。"),
 S("Al-Maslamani 加「在 MNIST 上评估」", "摘要明确给出 MNIST、10 个边缘、300 客户端。这一句让读者看到评估规模小，不需要我们再评论。", ""),
 S("FoggyTrust 两处措辞", "「假设组内相似」是摘要的设计前提；「信任分可能变得不可靠」在摘要里是「注意事项」，所以由「报告」改成「指出…可能」。", "")]))

c2_en = ("Alqattan et al. [54] compare a flat system with three- and four-level hierarchies under label flipping, sign flipping, and a targeted label-flipping backdoor. "
"Against the untargeted attacks the hierarchies were more robust than the flat system, but against the backdoor the four-level hierarchy was the most vulnerable, followed by the three-level one. "
"In their setup, a deeper hierarchy also performs more rounds of edge aggregation within the same 20 cloud rounds, 40 for three levels and 120 for four, so the comparison mixes depth with the number of aggregation rounds. "
"For this reason, we compare settings at equal effective rounds (Section 3.3).")
c2_zh = ("Alqattan 等人 [54] 把一个平面系统与三层、四层的分层结构放在标签翻转、符号翻转和一个定向标签翻转后门下比较。"
"面对非定向攻击，分层结构比平面系统更稳健；但面对后门，四层结构最脆弱，三层结构次之。"
"在他们的设置里，更深的层级结构在相同的 20 个云轮内也进行了更多轮边缘聚合，三层是 40 轮，四层是 120 轮，所以这个比较把深度与聚合轮数混在了一起。"
"因此，我们在相同的有效轮数下比较各种设置（第 3.3 节）。")
cards.append(card("C2", "¶2 Alqattan 等（改了，并证实了「混杂」那句）", "你发的 Alqattan 摘要", c2_zh, c2_en, [
 M("原稿漏了一半结论，还把「平面」当成了「两层的分层」", "摘要：对非定向攻击分层更稳健；对后门四层最脆弱、其次三层、最后平面（2 层）。原稿只写了「最深最脆弱」。现在两半都写，并说明比较对象是「平面系统」。这对我们的叙事有用：分层并非一概更脆弱。", ""),
 ok("「混杂」一句证实了", "摘要原文：100 个客户端、云聚合 20 轮；三层 20 个区域边缘服务器各接 5 个客户端、每次做 2 轮聚合（共 40）；四层 4 个边缘服务器各接 5 个区域边缘服务器、做 3 轮聚合（共 120）。所以「同样 20 个云轮内聚合轮数不同」成立。我把「训练量」改成了「聚合轮数」，因为摘要给的是聚合轮数，没有直接给训练量。", ""),
 S("「后门」的种类", "摘要里的后门是 TLF（定向标签翻转），是基础后门；这与 2.9 ¶1 的「分层的后门都是基础的」一致。", "")]))

c3_en = ("A different line of work studies secure aggregation in hierarchical FL, in which the edge servers are not trusted with the updates of the clients. "
"HaghighiFard and Coleri [59] use secret sharing and differential privacy so that the cluster heads of a vehicular network cannot read the local models, and RaSA [60] also studies secure aggregation for edge-assisted hierarchical FL. "
"We assume instead that the edge servers are trustworthy, as SHIELD and Al-Maslamani et al. do (Section 3.4).")
c3_zh = ("另一类工作研究分层联邦学习中的安全聚合，其中边缘服务器不被信任去接触客户端的更新。"
"HaghighiFard 和 Coleri [59] 使用秘密共享和差分隐私，使车联网中的簇头无法读取本地模型，RaSA [60] 同样研究边缘辅助的分层联邦学习中的安全聚合。"
"我们则假设边缘服务器是可信的，SHIELD 与 Al-Maslamani 等人也是这样假设的（第 3.4 节）。")
cards.append(card("C3", "¶6 边缘不可信的另一条线（重写，新增一句需要你同意）", "你发的 SCHFL、SHIELD、Al-Maslamani 摘要；RaSA 仅题名", c3_zh, c3_en, [
 M("用 SCHFL 替换了原来无依据的 RaSA 后半句", "原稿「RaSA 不假设边缘可信」只有题名为据。现在这类的例子换成有摘要依据的 SCHFL（秘密共享保护车辆的本地模型不被路边单元读到）；RaSA 只保留「也研究安全聚合」，这是题名能支撑的。", ""),
 S("新增：「SHIELD 与 Al-Maslamani 也假设边缘可信」", "摘要明确写了：SHIELD 假设所有中间聚合器诚实、中心服务器可信，并说「没有考虑中间聚合器也是恶意的情形」；Al-Maslamani 在信誉计算阶段假设协作的边缘服务器可信。这给我们的 3.4 假设找到了直接先例，所以我写进了这句。", "这一句是新加的，请你确认是否保留。"),
 C("SCHFL 的「vehicular」限定", "摘要说它是为车联网设计的、两层结构（路边单元 + 中心服务器）。我只写了「车联网中的簇头」，没有写「分层」之外的评价。", "")]))

cards.append(card("L2", "文献清单的新状态", "更新 `reviews/ch2-s29-literature-todo.md`",
"<b>已处理（用你的摘要）：</b>SHIELD（规模与诚实聚合器假设已核；方法细节与攻击列表仍按旧记录）、Al-Maslamani、Alqattan、FoggyTrust、SCHFL。这五篇的 bib 条目已加进 <code>main.bib</code>（作者只有首字母的，名字拼写与页码标在注释里，PDF 里不会显示）。\n"
"<b>仍待你给：</b>(1) RoHFL（Zhou 等，IEEE TITS 24(5), 2023）——正文里还剩一个 <code>[TODO-RoHFL2023]</code>；(2) 真正的 DARCS——你若要保留「信誉分 + 余弦」那类描述，需要找到那一篇（建议搜索 <code>HaghighiFard Coleri reputation hierarchical federated learning vehicular</code>）；(3) FLVaccin、FeatShield、RaSA、Hier-pFedMe、PHE-FL 的摘要，其中 Hier-pFedMe 与 PHE-FL 我最想看（「没有参数划分」那句）。", "", []))

qs = [
 dict(id="Q1", title="问题 1：「DARCS」那类描述怎么处理",
      why="<b>背景</b>：你发的 101055 那篇是安全聚合（秘密共享 + 差分隐私），不是投毒防御。仓库旧记录里的「信誉分、余弦、高斯噪声」很可能属于同一作者的另一篇。<b>三个办法</b>：(a) 先把这一类描述从 2.9 撤掉，等你找到那一篇再补（我倾向；已按这个改了 tex）；(b) 你确认 101055 的全文里确实也有投毒检测，我再把 ¶1 的句子加回去；(c) 永久不写这一类。<b>你要判断</b>：选哪个。",
      opts=[dict(v="drop", t="(a) 先撤掉，找到再补", rec=True), dict(v="back", t="(b) 全文里有，加回去"), dict(v="never", t="(c) 不写")]),
 dict(id="Q2", title="问题 2：¶6 要不要保留新增的「SHIELD 与 Al-Maslamani 也假设边缘可信」",
      why="<b>背景</b>：见卡 C3。这一句让我们的「边缘可信」假设有了先例，评审问「为什么假设边缘可信」时可以用；代价是多一句、多两处引用，而这两处的依据只是摘要。<b>三个办法</b>：(a) 保留（我倾向）；(b) 删掉，回到「我们假设它们可信」；(c) 保留，但不点名 SHIELD 与 Al-Maslamani，只写「大多数分层防御也这样假设」（这样更宽泛，反而更需要证据，不推荐）。<b>你要判断</b>：选哪个。",
      opts=[dict(v="keep", t="(a) 保留", rec=True), dict(v="cut", t="(b) 删掉"), dict(v="general", t="(c) 写成「大多数」")]),
]
write("/tmp/s29c1-data.js", cards, qs)
print("ok")
