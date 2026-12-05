"""第 6 章英文拟稿 + 三处第 5 章 / 第 3 章的小改（块号 o6b1，2026-12-05）。
英文稿同时落盘 drafts/ch6-draft.md。用法：python3 gen_o6b1.py <输出 data.js>
所有数取自第 4、5 章已有的句子；节号取自 2026-12-05 编译的 PDF，tex 里一律用 \\cref。
"""
import sys, os, re
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write

cards = []
EN_ALL = []          # (标题, 英文) 用来写 drafts/ch6-draft.md


def html(en):
    """页面上的英文栏：LaTeX 记号换成网页记号（tex 版另存在 drafts/ch6-draft.md）。"""
    en = re.sub(r"\\textbf\{(.*?)\}", r"<b>\1</b>", en)
    en = re.sub(r"\\emph\{(.*?)\}", r"<i>\1</i>", en)
    en = re.sub(r"~?\\cite\{[^}]*\}", " [ref]", en)
    en = en.replace("$-0.07$", "\u22120.07")
    return en


def c(id, name, src, zh, en="", rv=None, rw_en=None, rw_zh=None, record=True, **kw):
    d = card(id, name, src, zh, html(en), rv or [], rw_en, rw_zh)
    d.update(kw)
    cards.append(d)
    if record and en:
        EN_ALL.append((name, en))


# ------------------------------------------------------------------ 说明
c("A", "怎么看这一页（先看这一条）", "块号 o6b1：第 6 章英文拟稿；另有第 3 章与第 5 章三处小改",
  "这一页取代 <code>o6a1</code> 里的第 6 章提纲卡（那一页的审查卡仍有效）。你还没有答 <code>o6a1</code> 的 5 个问题，我<b>按我的倾向写了默认稿</b>："
  "① 章名 Discussion and Conclusions，先答研究问题（6.1）再讨论（6.2）；② 附录只放重训探针（已写，本页不涉及）；③ 贡献三条、不带数字；"
  "④ 「协议重建的教训」只在 6.3 里用一句指回 4.5 的偏离表；⑤ 两个假设写「not supported in our setting」并带范围。你不同意哪一条，在对应卡上点 ✎ 写一句即可，我整段重写。"
  "<br><br><b>哪些我故意写成中性的</b>：加固是不是「提出的防御」、B = 1 还是 B = 2 做主推——你说要和导师谈完才定，所以这一稿只写事实（数字都在第 5 章），不做推荐。"
  "<br><b>哪些会因实验会话的结果而变</b>：6.3（局限）和 6.5（未来工作）里关于自适应攻击者、较弱基线攻击、加固只跑过一个配置的几句；实验结果回来后我再改。"
  "<br><br><b>数字出处</b>：每个数都能在第 4、5 章找到（我逐个对过）；节号取自当前编译的 PDF。第 6 章不引入第 5 章没有的数字。"
  "<br><b>卡片顺序</b>：A 说明 → I 章导读 → 6.1 三张 → 6.2 七张 → 6.3 两张 → 6.4 → 6.5 → 6.6 与收束 → 三张小改（F1–F3，不属于第 6 章）。",
  rv=[("M", "我没有读过的文献", "6.2 ⑤ 里「只投毒关键层」「触发器在反学习后仍有效」两处引用沿用现稿的 LP2024 与 A3FL，我没有读过这两篇原文，只写成「已有人提出」，不写它们的结果。", "")])

# ------------------------------------------------------------------ 章导读
c("I", "章导读（三句）", "替换第 6 章第 4 行；承接第 5 章",
  "第 5 章测量了 Bad-PFL 的后门在三层个性化系统里的行为，也测量了各个防御对它的效果。本章先回答三个研究问题（6.1 节）。"
  "然后讨论这些结果对「防御应该放在哪里」意味着什么（6.2 节），说明本研究的局限（6.3 节），列出贡献（6.4 节）和未来工作的方向（6.5 节），最后回到伦理与可持续性（6.6 节）。",
  "Chapter 5 measured how the backdoor of Bad-PFL behaves in a three-tier personalized system and how the defenses fare against it. "
  "This chapter first answers the three research questions (Section 6.1). "
  "It then discusses what the results mean for where a defense has to act (Section 6.2), states the limits of the study (Section 6.3), lists the contributions (Section 6.4) and the directions for future work (Section 6.5), and returns to ethics and sustainability (Section 6.6).",
  [("S", "章名改成 Discussion and Conclusions", "现稿叫 Conclusion；5.5 末句已承诺下一章讨论。", "")])

# ------------------------------------------------------------------ 6.1
c("6.1a", "6.1　RQ1（植入、扩散、衰减）", "取自 5.1.2、5.1.3、5.1.4",
  "<b>RQ1：</b>一个优化型的个性化后门如何被植入三层系统、如何在其中扩散、又如何消失？"
  "Bad-PFL 一开始投毒，攻击者所在边缘的良性客户端就饱和，在我们试过的每一个训练阶段都是如此（5.1.2 节）。"
  "它通过云聚合以锯齿的形式到达受害边缘。每次聚合灌入 0.13 到 0.27 的攻击成功率，边缘内的训练在下一次聚合之前洗掉 0.11 到 0.22，所以每个周期末的值不断上升直到饱和（5.1.3 节）。"
  "攻击者停止后，后门在分层系统中平均经过 32 个有效轮降到 0.5 以下，在不分层系统中是 40 个。"
  "停止后约 105 到 150 轮时，受害边缘里超出触发器底线的部分还剩停止时的约 0.15 到 0.17，不分层系统的衰减方式相同（5.1.4 节）。",
  "\\textbf{RQ1: How is an optimized personalized backdoor implanted in, spread across, and lost from a three-tier system?} "
  "Bad-PFL saturates the benign clients of the attacker edge as soon as poisoning starts, at every stage of training that we tried (Section 5.1.2). "
  "It reaches the victim edges through cloud aggregation in a sawtooth pattern. "
  "Each aggregation injects 0.13 to 0.27 of attack success rate, and training inside an edge washes out 0.11 to 0.22 before the next one, so the value at the end of each cycle rises until it saturates (Section 5.1.3). "
  "After the attackers stop, the backdoor takes 32 effective rounds on average to fall below 0.5 in the hierarchical system and 40 in the flat one. "
  "About 105 to 150 rounds after the stop, about 0.15 to 0.17 of the excess over the trigger floor at the stop remains in the victim edges, and the flat system decays in the same way (Section 5.1.4).",
  [("M", "与现稿的差别", "删去「roughly 200 effective rounds」（5.1.4 里 200 是观察窗口，不是衰减时间）；改成持续时间与剩余比例。", "")])

c("6.1b", "6.1　RQ2（边缘能看到什么）", "取自 5.2、表 5.3、4.3.1",
  "<b>RQ2：</b>边缘服务器能观察到后门的什么，它什么时候能介入？"
  "在我们的设定下，边缘没有比云更强的检测能力。分散布点时，边缘视角和全局视角对攻击者的区分能力一样好，例如在机构式划分上权重范数的 AUROC 分别是 0.78 和 0.77。"
  "集中布点时，边缘视角更差（0.65 对 0.79），因为攻击者污染了自己所在边缘的比较池（5.2 节）。"
  "最好的信号是上传的批归一化统计量的变化（分散布点下 AUROC 为 0.90 到 0.91），而攻击者原则上可以伪造它，因为这些统计量不进入任何受害者的模型。"
  "这一点是我们从代码推断出来的，没有测试过。因此防御必须从第一轮起就生效，作用在云聚合之前，并且不能依赖在边缘内部认出攻击者（4.3.1 节）。",
  "\\textbf{RQ2: What can an edge server observe about the backdoor, and when can it intervene?} "
  "In our setting the edge has no detection advantage over the cloud. "
  "With dispersed attackers, the edge view and the global view separate attackers equally well, for example with an AUROC of 0.78 and 0.77 for the weight norm on the institution-style partition. "
  "With concentrated attackers, the view of the edge is worse (0.65 against 0.79), because the attackers contaminate the comparison pool of their own edge (Section 5.2). "
  "The best signal is the change in the batch-normalization statistics of an upload (AUROC 0.90 to 0.91 under dispersed placement). "
  "An attacker could in principle forge it, because these statistics do not enter the model of any victim. "
  "We inferred this from the code and did not test it. "
  "A defense therefore has to act from the first round, before cloud aggregation, and without relying on recognizing attackers inside an edge (Section 4.3.1).",
  [])

c("6.1c", "6.1　RQ3（边缘侧防御）第一段：边缘共享块", "取自 5.3.1、表 4.2、5.5",
  "<b>RQ3：</b>哪些边缘侧防御能限制后门的扩散，在什么条件下，代价是什么？"
  "边缘共享块让每个边缘的最后几个残差块不上云，是我们测过的最有效的防御。"
  "集中布点、边缘里留一个块时，受害边缘的攻击成功率从 0.996 降到 0.281，精度代价为 0.002，不需要额外计算，上传的部分只有主干的约四分之一（5.3.1 节）。"
  "留两个块时是 0.046，精度代价为 0.010。保护属于边缘，而不属于客户端。"
  "只有一个攻击者的边缘仍然在 0.93 到 1.00，分散布点时所有良性客户端的攻击成功率只从 0.986 降到 0.956。攻击者所在边缘的良性客户端同样得不到保护（0.988）。",
  "\\textbf{RQ3: Which edge-side defenses limit the spread of the backdoor, under which conditions, and at what cost?} "
  "Edge-shared blocks keep the last residual blocks of each edge from reaching the cloud, and they are the most effective defense that we tested. "
  "With concentrated attackers and one block kept in the edge, the attack success rate in the victim edges falls from 0.996 to 0.281 at an accuracy cost of 0.002, without extra computation and with about a quarter of the body uploaded (Section 5.3.1). "
  "Keeping two blocks gives 0.046 at a cost of 0.010. "
  "The protection belongs to the edge and not to the client. "
  "An edge with a single attacker stays at 0.93 to 1.00, and with dispersed attackers the attack success rate of all benign clients only falls from 0.986 to 0.956. "
  "The benign clients of the attacker edge are not protected either (0.988).",
  [("M", "「留两个块」这一句是新加的事实", "5.3.1 的块数扫描里 B = 2 是 0.046、精度代价 0.010，现稿第 6 章没有写。按你「要和导师谈完才定」，这里只写事实、不写推荐。", "")])

c("6.1d", "6.1　RQ3 第二段：加固与检测类对照", "取自 5.3.2、5.3.3、5.3.4、5.4、5.5",
  "上传前加固使受害边缘的攻击成功率平均降低 0.41，三个种子分别降 0.48、0.52 和 0.23，精度代价为 0.012，每个运行 3.7 个 GPU 小时（训练时间多 116%）。"
  "它到不了攻击者所在边缘（0.982）；在分散布点下它只跑了一个种子（0.713，精度代价 0.030）。"
  "在对照方法中，参照过滤是唯一降低攻击者所在边缘攻击成功率的防御（降到 0.781），但它的精度代价略超限值（0.021），并且随着后门反馈进打分而减弱（5.3.3 节）。"
  "与边缘共享块合用时，它在受害边缘给出所有防御中最低的攻击成功率（0.184）。"
  "统计量聚类在不分层设定下只保护了一部分种子，对抗训练使训练崩溃，坐标中位数几乎没有效果，而且在这个规模下的检验不公平（5.3.3、5.3.4 和 5.4 节）。没有任何防御保护所有的客户端。",
  "Pre-upload hardening lowers the attack success rate of the victim edges by 0.41 on average, with reductions of 0.48, 0.52 and 0.23 in the three seeds, at an accuracy cost of 0.012 and 3.7 GPU hours per run (116 percent more training time). "
  "It does not reach the attacker edge (0.982), and under dispersed placement it was run with one seed (0.713, at an accuracy cost of 0.030). "
  "Among the comparators, reference filtering is the only defense that lowers the attack success rate in the attacker edge (to 0.781), but its accuracy cost slightly exceeds the limit (0.021) and it weakens as the backdoor feeds back into the scores (Section 5.3.3). "
  "Together with edge-shared blocks it gives the lowest attack success rate of all in the victim edges (0.184). "
  "Statistics clustering protects only part of the seeds in the flat setting, adversarial training makes the training collapse, and the coordinate-wise median has almost no effect in a test that is not fair at this size (Sections 5.3.3, 5.3.4 and 5.4). "
  "No defense protects every group of clients.",
  [("M", "与现稿的差别", "加固在分散布点下写明单种子、精度代价 0.030；过滤加 B = 1 只说在受害边缘最低，不再说「对分散布点有帮助」（表 5.5：0.607 对 0.622）；中位数加上「检验不公平」。", "")])

# ------------------------------------------------------------------ 6.2
c("6.2a", "6.2　讨论 ①：杠杆在哪里", "取自 4.2、5.3.1、5.5、2.8",
  "<b>杠杆在哪里。</b>灌入—洗掉分解把各个防御放在同一把尺子上。边缘共享块和上传前加固作用在灌入上，基于检测的对照方法作用得更早，作用在进入边缘模型的东西上（4.2 节）。"
  "只有当攻击者位于同一个机构里时，它们才会降低受害边缘的攻击成功率。有两种情形仍然没有解决。"
  "在攻击者所在的边缘，以及每个边缘都有攻击者时，问题的形状就是一个不分层的个性化系统，因为已经没有干净的边缘可保护。"
  "Fan 等人报告，他们测试的防御在不分层设定下败给 Bad-PFL（2.8 节）。"
  "一个训练最后一块的攻击者就足以破坏它所在边缘的保护（图 5.8）。因此，边缘服务器的杠杆在机构边界，在于什么东西离开机构，这一点对我们测试过的布点成立。",
  "\\textbf{Where the leverage lies.} "
  "The injection--washing decomposition places the defenses on one scale. "
  "Edge-shared blocks and pre-upload hardening act on the injection, and the detection-based comparators act earlier, on what enters an edge model (Section 4.2). "
  "Each of them lowers the attack success rate in the victim edges only when the attackers sit in one institution. "
  "Two cases remain open. "
  "In the attacker edge, and with attackers in every edge, the problem has the shape of a flat personalized system, because no clean edge is left to protect. "
  "Fan et al. report that the defenses they tested lose against Bad-PFL in a flat setting (Section 2.8). "
  "One attacker that trains the last block is enough to break the protection of its own edge (Figure 5.8). "
  "The leverage of an edge server therefore lies at the institutional boundary, in what leaves the institution, and this holds for the placements that we tested.",
  [("M", "最后一句限定了范围", "「对我们测试过的布点成立」——不把「杠杆在机构边界」说成对所有威胁的结论。", "")])

c("6.2b", "6.2　讨论 ②：抑制，不是清除", "取自 5.3.1、5.3.2、5.1.1",
  "<b>抑制，而不是清除。</b>使用边缘共享块时，受害边缘仍保留 0.27 到 0.41 的攻击成功率，白盒探针表明这是被传过去的后门，而不是触发器没有迁移（5.3.1 节）。"
  "使用加固时，所有良性客户端仍停在 0.65，远高于 0.06 到 0.10 的触发器底线（5.3.2 节）。"
  "作用在边界上的防御限制扩散，它不会清理一个已经被投毒的机构。"
  "集中布点对应一个被攻陷的机构，我们认为对共享模型的机构来说这是现实的威胁，但我们的实验并没有说明这种情况出现得有多频繁。",
  "\\textbf{Suppression, not removal.} "
  "With edge-shared blocks the victim edges keep an attack success rate of 0.27 to 0.41, and the white-box probe shows that this is backdoor that was transmitted and not a trigger that fails to transfer (Section 5.3.1). "
  "With hardening, the benign clients of all edges stay at 0.65, far above the trigger floor of 0.06 to 0.10 (Section 5.3.2). "
  "A defense that acts at the boundary limits the spread. "
  "It does not clean an institution that is already poisoned. "
  "Concentrated placement corresponds to one compromised institution, and we consider this a realistic threat for institutions that share a model, but our experiments do not show how often it occurs.",
  [("M", "最后一句是我的论证，不是实验结果", "要不要保留由你定；删掉不影响其余。", "")])

c("6.2c", "6.2　讨论 ③：两个假设说明了什么", "取自 4.6、5.1.2、5.2",
  "<b>两个假设说明了什么。</b>假设 1 预期同一个边缘下的客户端更相似，因此边缘检测器会胜过云端检测器。"
  "前提成立，但在主划分里只是轻度成立（边缘内的距离是边缘间距离的 0.79，4.6 节），而边缘视角没有给出优势（5.2 节）。"
  "我们认为，假设 1 对只是轻度同质的边缘和不会适应的攻击者是不成立的。对于 5.2 节的那些分数，更同质的划分是否会改变这一点，仍然没有回答。"
  "假设 2 预期较晚开始的攻击更难植入。攻击开始时间与到达受害边缘的峰值之间的秩相关，平均是 −0.07，所以我们认为假设 2 对受害边缘是不成立的。"
  "对攻击者所在边缘，这个检验无法判定，因为它在每个起点都饱和了（5.1.2 节）。没有依赖于训练阶段，恰恰是要求防御从第一轮起就生效的原因。",
  "\\textbf{What the hypotheses amount to.} "
  "Hypothesis 1 expected that clients under one edge are more alike and that an edge detector would therefore beat a cloud detector. "
  "The premise holds, but only mildly in the main partition (the distance within an edge is 0.79 of the distance between edges, Section 4.6), and the edge view gave no advantage (Section 5.2). "
  "We take Hypothesis 1 as not supported for edges that are only mildly homogeneous and for attackers that do not adapt. "
  "Whether a more homogeneous partition would change this remains open for the scores of Section 5.2. "
  "Hypothesis 2 expected that an attack that begins late is harder to implant. "
  "The rank correlation between the start of the attack and the peak that reaches the victim edges was $-0.07$ on average, so we take Hypothesis 2 as not supported for the victim edges. "
  "For the attacker edge the test could not decide, because that edge was saturated at every start (Section 5.1.2). "
  "The absence of a dependence on the stage of training is what requires a defense to be on from the first round.",
  [("M", "对应问题 5（措辞）", "按我的倾向写「not supported」并带范围。第 5 章里还要各补一句同样的话（见 F1、F2 两张卡），否则第 6 章是在复述第 5 章没说过的结论。", ""),
   ("M", "「更同质的划分」那句要看实验会话", "若实验会话补做了更同质划分上的观察性检验（EXPERIMENT-REQUESTS B4），这句要改成结果。", "")])

c("6.2d", "6.2　讨论 ④：与已有工作的关系", "取自 2.6.6、2.8、2.9、5.3.3",
  "<b>与已有工作的关系。</b>Qin 等人发现，把模型的一部分保持私有的方法能抵抗普通的后门攻击（2.8 节）。我们的基线与这一发现的界限一致，因为 FedRep 面对 Bad-PFL 达到 0.996。"
  "边缘共享块可以看成是把同一个思想用在边缘与云之间：模型的一部分被留在穿越边界的平均之外。"
  "CCS 和 BNGuard 在不分层系统里根据批归一化统计量检测攻击者（2.6.6 节）。在不分层设定下，基于这些统计量的聚类使攻击成功率在五个种子上平均降低 0.523，种子之间差别很大（5.3.3 节）。"
  "SHIELD 和 Al-Maslamani 等人同样假设边缘服务器是可信的，和我们一样（2.9 节）。FoggyTrust 依赖同一组的客户端彼此相似，而我们对假设 1 的结果说明，这个前提在依赖它之前应当先检验（2.9 节）。",
  "\\textbf{Relation to earlier work.} "
  "Qin et al. found that methods that keep part of the model private resist ordinary backdoor attacks (Section 2.8). "
  "Our baseline agrees with the limit of this finding, because FedRep reaches 0.996 against Bad-PFL. "
  "Edge-shared blocks can be read as the same idea applied between the edge and the cloud, since a part of the model stays out of the average that crosses the boundary. "
  "CCS and BNGuard detect attackers from batch-normalization statistics in flat systems (Section 2.6.6). "
  "In the flat setting, clustering on these statistics lowered the attack success rate by 0.523 on average over five seeds, with large differences between the seeds (Section 5.3.3). "
  "SHIELD and Al-Maslamani et al. also assume that the edge servers are trustworthy, as we do (Section 2.9). "
  "FoggyTrust relies on the clients of a group being alike, and our result for Hypothesis 1 shows that this premise should be checked before it is relied on (Section 2.9).",
  [("M", "只写第 2 章已经介绍过的", "没有新文献；每句指回 2.x 节。「边缘共享块可以看成同一思想」和 FoggyTrust 那句是我的解读，不是原文结论。", ""),
   ("C", "要不要加一句复现状态", "CCS 官方代码跑不起来、我们照意图复现（EXPERIMENT-REQUESTS B5）：这件事应该写在 4.3.4 / 5.3.3，不是这里。", "")])

c("6.2e", "6.2　讨论 ⑤：会适应的攻击者会怎么做", "取自 4.3.1 的 D3、5.3.1、图 5.8；接住 3.3 里的「??」",
  "<b>会适应的攻击者会怎么做。</b>我们没有测试知道防御的攻击者，这里只列出每个防御可能招来什么。"
  "针对边缘共享块，攻击者可以把投毒集中在最后几个块上。9 个攻击者和 1 个攻击者的实验（图 5.8）是最接近的证据，因为只要有一个攻击者训练最后一块，就能破坏它所在边缘的保护。"
  "针对参照过滤，攻击者可以伪造上传的批归一化统计量，因为这些统计量不进入任何受害者的模型，这是我们从代码中推断的（4.3.1 节）。"
  "针对加固，攻击者可以构造在对抗式遗忘之后依然有效的触发器。文献中已经提出了只投毒关键层的攻击 [67] 和在遗忘之后仍然有效的触发器 [68]。",
  "\\textbf{What an adaptive attacker would do.} "
  "We did not test attackers that know the defense, and this paragraph only sets out what each defense invites. "
  "Against edge-shared blocks, an attacker can concentrate the poisoning on the last blocks. "
  "The experiment with attackers in 9 and 1 clients (Figure 5.8) is the closest evidence, because a single attacker that trains the last block breaks the protection of its edge. "
  "Against reference filtering, an attacker can forge the batch-normalization statistics of its uploads, because these statistics do not enter any victim model, which we inferred from the code (Section 4.3.1). "
  "Against hardening, an attacker can craft a trigger that stays effective after adversarial unlearning. "
  "Attacks that poison only critical layers~\\cite{LP2024} and triggers that stay effective after unlearning~\\cite{Zhang2023A3FL} have been proposed.",
  [("M", "这一段要等实验会话", "自适应攻击者最小版（EXPERIMENT-REQUESTS A2）若有结果，这里要改成结果，3.3 的句子也一并改。", ""),
   ("M", "LP2024、A3FL 我没读过原文", "只写「已有人提出」，不写它们的结果；沿用现稿的引用。", "")])

c("6.2f", "6.2　讨论 ⑥：离线读数不能预测在线效果", "取自 5.3.2、5.3.3、5.5",
  "<b>离线读数不能预测在线效果。</b>在训练运行之前，我们在冻结的模型上做了两项分析，两项在在线时的读数都不一样。"
  "加固的离线筛选没有找到任何一个配置能在精度代价低于 0.02 的前提下把灌入削掉一半（5.3.2 节），而在线时选出的配置使攻击成功率降低 0.41，精度代价是 0.012。"
  "在不丢弃上传时，参照打分对攻击者的区分达到 0.847 到 0.999 的 AUROC，但一旦真的丢弃上传，受害边缘的攻击成功率只降到 0.536（5.3.3 节）。"
  "所以离线分析适合用来挑候选，不适合用来预测一个防御的效果。",
  "\\textbf{Offline readings do not predict online effects.} "
  "Before the training runs we did two analyses on frozen models, and both read differently online. "
  "The offline screening of hardening found no configuration that cut the injection by half at an accuracy cost below 0.02 (Section 5.3.2), while online the chosen configuration lowered the attack success rate by 0.41 at a cost of 0.012. "
  "Without discarding uploads, the reference scores separated attackers with an AUROC of 0.847 to 0.999, but once uploads were discarded the attack success rate in the victim edges only fell to 0.536 (Section 5.3.3). "
  "Offline analyses are therefore suited to choosing candidates and not to predicting the effect of a defense.",
  [("M", "这一条第一次把「离线与在线对不上」写进论文", "离线筛选对精度代价偏悲观（离线 0.032 / 0.023，在线 0.012）。FINDINGS F-103 的机制推断（收益来自周期内累积不上去）我没有写，因为它还是推断。", "")])

c("6.2g", "6.2　讨论 ⑦：一个机构能做什么", "回扣 1.3 的目的；取自 5.3.1、5.5",
  "<b>一个机构能做什么。</b>对一个担心系统里另一个机构被攻陷的机构来说，把最后一个残差块留在边缘，是我们找到的最便宜的保护。"
  "它不需要计算，精度代价为 0.002，但对被攻陷的那个机构本身没有帮助。"
  "对一个担心每个机构里都有攻击者的机构来说，我们测过的防御没有一个足够，需要的是边缘内部的防御。",
  "\\textbf{What an institution can do.} "
  "For an institution that fears that another institution in the system is compromised, keeping the last residual block at the edge is the cheapest protection that we found. "
  "It needs no computation and costs 0.002 in accuracy, but it does not help the compromised institution itself. "
  "For an institution that fears attackers in every institution, none of the defenses that we tested is enough, and a defense inside the edge is needed.",
  [("C", "这一段对应 1.3 的「目的」", "1.3 说本文帮助机构决定在边缘服务器上放哪些防御；这一段是那句话的回答。", "")])

# ------------------------------------------------------------------ 6.3
c("6.3a", "6.3　局限（一）：饱和与评估口径", "取自 4.7、5.3.2、4.3.2",
  "<b>饱和。</b>Bad-PFL 在不设防的运行里把攻击成功率推到约 1.0。各防御之间的差别在天花板附近被压缩，所以我们加入了触发器间隔（4.7 节）。"
  "上传前加固在同样的设定下没有不投毒的运行，所以我们只能说它抑制了后门，而不能说它清除了后门。"
  "<br><b>评估。</b>我们用当前个性化模型评估每个客户端。上一次训练后的个性化模型作为次要列报告，它的干净精度更高，所以绝对精度被低估，而防御与其对照之间的差不受影响（4.7 节）。"
  "使用边缘共享块时云端没有完整的模型，所以只有个性化指标。我们在每个客户端的本地分布上评估，这可能低估了跨边缘共享对本地稀有类别的价值。",
  "\\textbf{Saturation.} "
  "Bad-PFL pushes the attack success rate to about 1.0 in the undefended runs. "
  "Differences between defenses are compressed near the ceiling, which is why we added the trigger margin (Section 4.7). "
  "Pre-upload hardening has no run without poisoning in the same setting, so we can say that it suppresses the backdoor but not that it removes it.\n\n"
  "\\textbf{Evaluation.} "
  "We evaluate every client on its current personalized model. "
  "The last-trained personalized model is reported as a secondary column and gives a higher clean accuracy, so absolute accuracies are underestimated, while the difference between a defense and its control is not affected (Section 4.7). "
  "With edge-shared blocks the cloud holds no complete model, so only personalized metrics exist. "
  "We evaluate on the local distribution of each client, which may understate the value of sharing across edges for classes that are rare locally.",
  [("M", "删去现稿里第 4、5 章没有交代的几样", "「0.011–0.094」「13 个判定」「bootstrap 区间」「规则边缘情形」都删；「精度偏低」只写方向。", ""),
   ("C", "「加固没有不投毒的运行」", "这是现稿 6.2 的原话；5.3.2 的依据是「0.65 远高于底线」。若实验会话补了零投毒的加固运行，这句改。", "")])

c("6.3b", "6.3　局限（二）：范围与证据", "取自 4.4、4.5、5 章导读、5.1.2、5.3.2、5.3.3",
  "<b>范围。</b>本研究涵盖一个数据集（CIFAR-10）、一个网络（ResNet-10）、一种个性化方法（FedRep）、一种主要攻击（Bad-PFL），以及一个由四个边缘、每个边缘 25 个客户端组成的拓扑。"
  "每个边缘约有 9,400 张训练图像，这可能低估了跨边缘共享对数据较少的机构的价值。边缘服务器是可信的，攻击者不会适应。主划分里同一个边缘的客户端只是轻度相似。我们没有测试其他攻击。"
  "<br><b>证据。</b>主要结果基于三个种子，图中的条表示最小值到最大值，所以小的效应分辨不出来。例如，留一个块而不是四个块保留下来的精度，与限值 0.02 的差别小于种子之间的离散。"
  "有几个结果只基于一个种子：分散布点下的加固、离线筛选、离线的参照分数，以及过滤的反馈回路（5.3 节）。假设 2 的检验每个种子只有五个起点。"
  "加固在线上只跑了一个配置，所以结果没有说明更强的设置能否达到目标。正如第 5 章开头所说，有些阈值是在看到第一批数据之后才写下的。"
  "我们的实现与官方 Bad-PFL 代码对照过，在十处有意偏离（4.5 节）。",
  "\\textbf{Scope.} "
  "The study covers one dataset (CIFAR-10), one network (ResNet-10), one personalization method (FedRep), one main attack (Bad-PFL) and one topology of four edges with 25 clients each. "
  "Each edge holds about 9,400 training images, which may understate the value of cross-edge sharing for institutions with less data. "
  "The edge servers are trusted and the attackers do not adapt. "
  "The clients of an edge are only mildly alike in the main partition. "
  "We tested no other attack.\n\n"
  "\\textbf{Evidence.} "
  "The main results rest on three seeds, and the bars show the minimum and the maximum, so small effects cannot be resolved. "
  "For example, the accuracy retained by keeping one block instead of four differs from the limit of 0.02 by less than the spread between the seeds. "
  "Several results rest on one seed: hardening under dispersed placement, the offline screening, the offline reference scores and the feedback loop of filtering (Section 5.3). "
  "The test of Hypothesis 2 has five starting points per seed. "
  "Hardening was run online in one configuration, so the results do not say whether stronger settings would reach the goal. "
  "As stated at the start of Chapter 5, some thresholds were written after the first data had been seen. "
  "Our implementation was checked against the official Bad-PFL code and deviates from it in ten deliberate points (Section 4.5).",
  [("M", "两句要等实验会话", "「我们没有测试其他攻击」「加固只跑了一个配置」：若静态基线攻击或加固加强度扫描有结果，这两句要改。", ""),
   ("M", "「留一个块对四个块」那句", "5.3.1：保留的精度多 0.020、0.022、0.018，一个种子低于 0.02。这是现稿里「判不出」的来历，用白话写出来了。", "")])

# ------------------------------------------------------------------ 6.4 – 6.6
c("6.4", "6.4　贡献（三条，不带数字）", "1.3 末句已承诺；第 1 章 Q1 = 一句 + 第 6 章清单",
  "本文有三点贡献。"
  "<br>1. 它测量了一个优化型的个性化后门如何被植入三层个性化系统、如何在其中扩散、又如何消失，并把扩散描述为每次云聚合灌入的量与本地训练洗掉的量之间的平衡。"
  "<br>2. 它表明，在这一设定下，对不会适应的攻击者，边缘服务器并不比云端有检测优势，而最好的逐上传信号是可以被伪造的。"
  "<br>3. 它把两种边缘侧防御与基于检测的对照方法和基线放在同一把尺度上比较，并为每一种说明它在什么条件下有效、代价是什么。"
  "把最后一个残差块留在每个边缘里，在攻击者位于同一个机构时有效；上传前加固只是部分有效，计算代价很高。",
  "This thesis makes three contributions.\n\n"
  "1. It measures how an optimized personalized backdoor is implanted in, spreads across and fades from a three-tier personalized system, and it describes the spread as a balance between what each cloud aggregation injects and what local training washes out.\n"
  "2. It shows that, in this setting and for attackers that do not adapt, an edge server has no detection advantage over the cloud, and that the best signal per upload could be forged.\n"
  "3. It compares two edge-side defenses with detection-based comparators and baselines on one scale, and it states for each the conditions under which it works and what it costs. "
  "Keeping the last residual block in each edge is effective when the attackers sit in one institution, and pre-upload hardening is only partly effective at a high compute cost.",
  [("M", "最后一句对加固的写法是中性事实", "「只是部分有效，计算代价很高」是第 5 章的数（降 0.41 < 0.5，3.7 GPU 小时）。你和导师定了加固怎么称呼之后，这一句和 6.1d 要同步改。", ""),
   ("C", "要不要第 4 条", "对着官方实现核对过的 TensorFlow 重实现（4.5）。我倾向不写：它是方法，不是发现。", "")])

c("6.5", "6.5　未来工作（五个方向）", "取自现稿 6.3 与 1.5、4.3.1、5.4、5.3.2",
  "未来工作有五个方向。"
  "<br>1. <i>会适应的攻击者</i>：测试 6.2 节里的三种策略，即集中在最后几个块上的投毒、对参照过滤伪造批归一化统计量、以及在遗忘之后仍然有效的触发器。"
  "<br>2. <i>较弱的攻击和更公平的基线</i>：BadNets、Blended 和 DBA；以及每次聚合有更多上传的坐标中位数（参与率 0.2）。"
  "<br>3. <i>更强、更多样的加固及其组合</i>：比我们测试的强度更强的加固；在每个边缘轮之后加固，以便触及攻击者所在的边缘；以及与边缘共享块的组合，因为它们作用在分解的不同项上。"
  "<br>4. <i>双重边界保护</i>：把上传之前的隔离，与下载之后在本地净化的持久边缘推理模型结合起来（类似 FeatShield 或 PFL-ALP），以保护被攻陷机构内部的良性客户端。"
  "<br>5. <i>更广的设定</i>：更多数据集、网络、个性化方法、拓扑和数据稀缺的机构；通过可验证的边缘聚合（如 RaSA）放宽对边缘服务器可信的假设；以及每个机构都有攻击者时的边缘内防御。",
  "Five directions follow from our findings.\n\n"
  "1. \\emph{Adaptive attackers.} Test the three strategies of Section 6.2: poisoning concentrated on the last blocks, forged batch-normalization statistics against reference filtering, and triggers that stay effective after unlearning.\n"
  "2. \\emph{Weaker attacks and fairer baselines.} BadNets, Blended and DBA, and the coordinate-wise median with more uploads per aggregation (a participation rate of 0.2).\n"
  "3. \\emph{Stronger and more varied hardening, and combinations.} Hardening that is stronger than the setting that we tested, hardening after each edge round so that it can reach the attacker edge, and a combination with edge-shared blocks, since the two act on different terms of the decomposition.\n"
  "4. \\emph{Dual-boundary protection.} Combine isolation before the upload with a persistent, locally sanitized inference model after the download, in the manner of FeatShield~\\cite{Tan2025FeatShield} or PFL-ALP~\\cite{Jiang2025PFLALP}, to protect the benign clients inside a compromised institution.\n"
  "5. \\emph{Broader settings.} More datasets, networks, personalization methods, topologies and data-scarce institutions, a relaxation of the trusted-edge assumption through verifiable edge aggregation such as RaSA~\\cite{RaSA2025}, and defenses inside the edge for the case in which every institution hosts attackers.",
  [("M", "1 与 2 两条要等实验会话", "若自适应攻击者、静态基线攻击、公平中位数有结果，它们从未来工作变成第 5 章的结果，这里删。", ""),
   ("M", "第 3 条把「更强的加固、每边缘轮加固、组合」写成了方向", "这是 EXPERIMENT-REQUESTS C2 / C4 / C5 的内容；做不做由你和导师定，不做就留在这里，做了就变成结果。", ""),
   ("S", "现稿 6 条合成 5 条", "「分散布点下的边缘内防御」并入第 5 条；「边缘不可信」也并入第 5 条。", "")])

c("6.6", "6.6　伦理与可持续性，以及章末收束", "回扣 1.6；取自图 5.15、表 5.5",
  "我们的两个发现可能帮助攻击者：批归一化统计量可以被伪造，以及边缘共享块可能招来针对最后一块的攻击。但两者都不需要新的攻击代码，而且都指导防御的设计，所以我们报告它们（1.6 节）。"
  "在公平性方面，我们偏好的防御不排除任何参与者，而过滤会不成比例地丢弃数据不典型的机构的良性上传（图 5.15）。"
  "在算力方面，边缘共享块不增加计算，加固每个运行约需 3.7 个 GPU 小时，训练时间多 116%。"
  "<br><br><b>章末收束。</b>边缘服务器的杠杆在机构边界。它可以限制被攻陷的机构里有什么离开机构，但用我们测过的防御，它既不能清理那个机构，也不能保护一个每个机构都有攻击者的系统。",
  "Our findings could help an attacker in two places: the batch-normalization statistics of an upload can be forged, and edge-shared blocks may invite attacks on the last block. "
  "Neither needs new attack code and both guide the design of defenses, so we report them (Section 1.6). "
  "With respect to fairness, the defenses that we prefer exclude no participant, whereas filtering discards a disproportionate share of the benign uploads of institutions with atypical data (Figure 5.15). "
  "With respect to compute, edge-shared blocks add no computation, whereas hardening needs about 3.7 GPU hours per run and more than doubles the training time.\n\n"
  "In short, the leverage of an edge server lies at the institutional boundary. "
  "It can limit what leaves a compromised institution, and with the defenses that we tested it can neither clean that institution nor protect a system in which every institution hosts attackers.",
  [("M", "「我们偏好的防御」", "现稿原话，指边缘共享块与加固。加固的地位定了之后这一句要改。", ""),
   ("S", "与 1.6 重复的部分压到三句", "1.6 已写同样两点；这里只回扣，加上一句收束。", "")])

# ------------------------------------------------------------------ 三处小改
c("F1", "F1　5.1.2 末尾加一句：假设 2 的结论与范围（第 5 章）", "替换 5.1.2 最后一句之后；对应审查 B3",
  "<b>现在</b>：5.1.2 全节没有出现「假设 2」，结尾写「结果适用于到达受害边缘的峰值」。"
  "<br><b>建议加在最后一句之后</b>：「因此，我们认为假设 2，即较晚开始的攻击更难植入，对到达受害边缘的峰值是不成立的。这个检验每个种子只有五个起点，对于攻击者所在的边缘它不可能发现依赖。」",
  "We therefore take Hypothesis 2, that an attack that begins late is harder to implant, as not supported for the peak that reaches the victim edges. "
  "The test rests on five starting points per seed, and for the attacker edge it could not have found a dependence.",
  [("M", "不加这句，6.2 ③ 是在复述第 5 章没说过的结论", "", "")], record=False)

c("F2", "F2　5.2 末尾加两句：假设 1 的结论与范围（第 5 章）", "加在 5.2 最后一段「Taken together …」之后；对应审查 B3",
  "<b>现在</b>：5.2 结尾写「边缘在识别哪个客户端投毒上没有优势」，没有说假设 1 成立与否。"
  "<br><b>建议加</b>：「因此，我们认为假设 1 对只是轻度同质的边缘和不会适应的攻击者是不成立的。我们没有在划分的更同质变体上做这一分析，所以不能说更强的同质性是否会改变这一点。」",
  "We therefore take Hypothesis 1 as not supported for edges that are only mildly homogeneous and for attackers that do not adapt. "
  "We did not run this analysis on the more homogeneous variant of the partition, so we cannot say whether a stronger homogeneity would change it.",
  [("M", "若实验会话补了同质变体上的检验，第二句改成结果", "", "")], record=False)

c("F3", "F3　三处措辞：5.1.4、第 3 章 3.3 的两句错话", "审查 A3 与第三节 #4",
  "<b>(a) 5.1.4</b>：现在写「We judge that the backdoor returned to the floor」。同一段的数字是：受害边缘超出底线的部分还剩停止时的 0.15 到 0.17，攻击者所在边缘的良性客户端是 0.14 到 0.22（底线约 0.06 到 0.10），5.8% 到 6.3% 的客户端仍高于 0.5。"
  "<br><b>建议</b>：改成「We judge that the backdoor has decayed to a small excess over the floor. The bulk of it has gone, the margin keeps falling, and the remainder is a small group of clients.」；"
  "该节末尾总结句里的「fades back to the floor」改成「fades to a small excess over the floor」。"
  "<br><br><b>(b) 3.3 Knowledge</b>：现在写「?? discusses an adaptive counter-strategy for each defense, and a minimal adaptive adversary is run as a supplementary experiment.」——后半句与别处矛盾（没有跑），「??」是未定义引用。"
  "<br><b>建议</b>：改成「Section 6.2 discusses what an adaptive adversary could do against each defense. We did not test such an adversary.」（节号用交叉引用，指向第 6 章讨论 ⑤；实验会话若跑了，再改成结果。）",
  "We judge that the backdoor has decayed to a small excess over the floor. The bulk of it has gone, the margin keeps falling, and the remainder is a small group of clients.\n\n"
  "Section 6.2 discusses what an adaptive adversary could do against each defense. We did not test such an adversary.",
  [("M", "两处都是改错，不是改风格", "(a) 的数字就在同一段；(b) 删掉一句与全书矛盾的话。", "")], record=False)

QS = [
    dict(id="Q1", title="问题 1：按我的默认值写，可以吗？",
         why="<b>背景</b>：你还没有答 <code>o6a1</code> 的问题，我按倾向写了：先答研究问题再讨论（6.1 在 6.2 前）、贡献三条、假设写「not supported in our setting」、「协议重建」只在 6.3 一句指回 4.5。加固与 B = 1 / B = 2 的主推按你说的留空，只写事实。"
             "<b>办法</b>：(a) 可以，我按此稿继续（点各卡 ✔/✎ 即可）；(b) 结构要改，我在卡上写了意见，你先看完再说；(c) 先不动第 6 章，等实验与导师的结果回来。",
         opts=[dict(v="ok", t="(a) 按默认稿继续", rec=True), dict(v="revise", t="(b) 结构要改，见各卡意见"), dict(v="wait", t="(c) 先等实验与导师的结果")]),
    dict(id="Q2", title="问题 2：F1、F2、F3 三处小改，先写进 tex 可以吗？",
         why="<b>背景</b>：F1、F2 是在第 5 章加两句话，明说两个假设的结论与范围；F3 是改掉 5.1.4 里与数字不符的一句和第 3 章里与全书矛盾的一句。这些都比较小，也是第 6 章能成立的前提。"
             "<b>办法</b>：(a) 可以，作者点 ✔ 以后我写进 tex 并出落实稿；(b) 先不动，等第 6 章定了一起改。",
         opts=[dict(v="now", t="(a) 点 ✔ 后马上写进 tex", rec=True), dict(v="later", t="(b) 和第 6 章一起改")]),
]

out = sys.argv[1] if len(sys.argv) > 1 else "data.js"
write(out, cards, QS)

# 英文稿落盘（tex 写法，供写进 06_conclusion.tex 前再校对）
here = os.path.dirname(os.path.abspath(__file__))
draft = os.path.join(here, "..", "..", "drafts", "ch6-draft.md")
with open(draft, "w", encoding="utf-8") as f:
    f.write("# 第 6 章英文拟稿（o6b1；2026-12-05；tex 未改）\n\n"
            "> 节号取自 2026-12-05 编译的 PDF，写进 tex 时一律用 `\\cref`。数字全部取自第 4、5 章。\n"
            "> 每段之间用 `---` 分隔（守卫 `tests/test_thesis*` 的格式约定）。\n\n")
    for name, en in EN_ALL:
        f.write("## " + name + "\n\n" + en + "\n\n---\n\n")
print(len(cards), "cards,", len(QS), "questions;", sum(len(e.split()) for _, e in EN_ALL), "English words")
