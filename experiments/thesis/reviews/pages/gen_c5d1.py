"""第 5 章审阅台（块号 c5d1）：只放相对 12-05 版本新写或改写的段落。
英文 = 编译后 PDF 的最终文字（引用号已解析）；中文 = 逐句全译。只改了有效数字的段落不在这一页（见卡 A）。"""
import sys
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write

cards = []
def c(id, name, src, zh, en, rv=None, rw_en=None, rw_zh=None, extra=None, nolint=False):
    d = card(id, name, src, zh, en, rv or [], rw_en, rw_zh)
    if extra: d["extra"] = extra
    if nolint: d["nolint"] = True
    cards.append(d)

NEW = ("C", "相对 12-05：整段新写", "12 月 5 日的版本里没有这一段。", "")
def chg(text): return ("C", "相对 12-05 改了什么", text, "")

# ---------------------------------------------------------------- A
c("A", "怎么看这一页（先看这一条）", "第 5 章审阅台第 1 页：相对 12 月 5 日版本的新内容",
 "第 5 章在 12-02 已经逐段审过一遍。这一页<b>只放 12-05 之后新写或改写的段落</b>，一共三块：\n"
 "<b>(1) 5.1.4 结尾 + 新的 5.1.5「聚合拓扑的影响」</b>：扁平与分层的对齐实验（MTH1 / MTF），两个种子，新表 5.3、新图 5.5。\n"
 "<b>(2) 新的 5.3.4「伪造统计量的自适应攻击者」</b>：伪造 BN 统计量（BNFD 分散、BNFC 集中、BNFS 安慰剂），新表 5.6、新图 5.17。\n"
 "<b>(3) 5.4 基线</b>：新的开头、参与率 0.2 的边缘中位数（MEDH）、FLTrust 一节（红框）、较弱攻击一段，以及 5.5 里跟着改的两句。\n"
 "<b>不在这一页的</b>：全章约 90 处只是把两位小数改成三位小数（Sheng 的批注），字句没变。那些改动逐条列在 <code>FACTCHECK.md</code>「有效数字统一（2026-12-12）」一节，每个数都从数据重算过；在 diff PDF 里能直接看到。你要的话我另做一页清单。\n"
 "每张卡：中文 | 英文 | 我的审阅意见。英文是编译后 PDF 里的最终文字。请逐张点 ✔ / ✎ / ✘，页面底部有 3 个问题。",
 "")

# ---------------------------------------------------------------- 5.1.4 / 5.1.5
c("K1", "5.1.4 衰减 · 扁平对照一段（改写）", "5.1.4 第 3 段",
 "扁平对照以同样的方式衰减（图 5.4 (b)，两条线都是全部良性端的攻击成功率，是三个种子的均值，色带覆盖各种子）。"
 "两种设定在停止时的起点不同，所以我们比较停止时的攻击成功率还剩下多少比例。"
 "在第 255–300 轮（对应分层设定的云轮 51–60），扁平设定平均剩 0.228（0.180–0.306），分层设定剩 0.262（0.223–0.313），两者都在全部良性端上测，并且都不减去底线。"
 "在最后一个窗口，即第 305–350 轮，扁平设定里全部良性端的攻击成功率在三个种子里都至多为 0.200。"
 "因此衰减并不是分层结构特有的；分层结构在每个种子里都留得稍多一些，多 0.007 到 0.052。"
 "这个扁平对照与分层运行并不完全匹配；特别是，它的恶意客户端是另一批客户端。"
 "第 5.1.5 节报告了一个只改变聚合拓扑的实验。"
 "我们还测了第 3.1.1 节定义的持久性，即停止后良性端的攻击成功率保持在 0.5 以上的时间。"
 "它在分层设定里平均为 32 个有效轮（各种子 10–60），在扁平设定里为 40（30–55）。"
 "这个测量用的是云轮末的评估点，而分层设定里的攻击成功率在一个周期内会振荡。"
 "种子 43 在投毒的最后一个云轮时已经是 0.415，下一个云轮升到 0.607，所以这个种子的持久性取决于它落在周期的哪个相位。",
 "The flat control decays in the same way (Figure 5.4 (b), where both lines are the ASR of all benign clients, means of three seeds with bands spanning the seeds). "
 "The two settings start from different levels at the stop, so we compare the fraction of the ASR at the stop that remains. "
 "Over rounds 255–300, which correspond to cloud rounds 51–60 of the hierarchical setting, it is 0.228 on average (0.180–0.306) in the flat setting and 0.262 (0.223–0.313) in the hierarchical setting, both measured on all benign clients and without subtracting a floor. "
 "In the last window, rounds 305–350, the ASR of all benign clients in the flat setting is at most 0.200 in all three seeds. "
 "The decay is therefore not specific to the hierarchical structure, which retains slightly more in each seed, by 0.007 to 0.052. "
 "This flat control is not fully matched to the hierarchical runs; in particular, its malicious clients are different clients. "
 "Section 5.1.5 reports an experiment in which only the aggregation topology changes. "
 "We also measured the durability defined in Section 3.1.1, the time for which the ASR of benign clients stays above 0.5 after the stop. "
 "It is 32 effective rounds on average in the hierarchical setting (10–60 across the seeds) and 40 in the flat one (30–55). "
 "The measurement uses evaluation points at the end of cloud rounds, and in the hierarchical setting the ASR oscillates within a cycle. "
 "In seed 43 it was already 0.415 at the last cloud round of poisoning and rose to 0.607 at the next one, so the durability of this seed depends on the phase of the cycle.",
 [chg("(1) 数字改成三位小数（0.23 → 0.228 等）。(2) 新加两句：「这个扁平对照与分层运行并不完全匹配……」和「第 5.1.5 节报告了一个只改变聚合拓扑的实验」，把读者引到新的对齐实验。"),
  ("S", "新加的句子用了分号", "STYLE 第八节不让在改写里用分号。建议拆成两句（见下面的改写）。", "")],
 rw_en="This flat control is not fully matched to the hierarchical runs. In particular, its malicious clients are different clients, and Section 5.1.5 reports an experiment in which only the aggregation topology changes.",
 rw_zh="这个扁平对照与分层运行并不完全匹配。特别是，它的恶意客户端是另一批客户端，而第 5.1.5 节报告了一个只改变聚合拓扑的实验。")

c("T1", "5.1.5 第 1 段：实验设计", "5.1.5 第 1 段（新）",
 "到目前为止与扁平对照的比较改变的不只是拓扑。"
 "本小节用第 4.4 节的三个臂把拓扑单独分离出来：主设定（R = 5）、R = 1 的主设定、以及匹配的扁平设定，两种布点都做。"
 "三个臂在每个有效轮训练同一批客户端，用同样的数据和同样的攻击者，并在同样的有效轮上评估。"
 "我们读第 255–300 有效轮的攻击成功率。"
 "对扁平臂，受害组和攻击者组就是在主设定里构成受害边缘和攻击者边缘的那些客户端。"
 "R = 5 与 R = 1 之差分离出云聚合的频率，R = 1 与扁平臂之差分离出分进边缘这件事，也就是两级平均。",
 "The comparisons with a flat control so far change more than the topology. "
 "This subsection isolates it with the three arms of Section 4.4: the main setting (R = 5), the main setting with R = 1, and the matched flat setting, under both placements. "
 "The three arms train the same clients in every effective round, on the same data and with the same attackers, and are evaluated at the same effective rounds. "
 "We read the ASR over effective rounds 255–300. "
 "For the flat arm, the victim groups and the attacker group are the clients that form the victim edges and the attacker edge in the main setting. "
 "The difference between R = 5 and R = 1 isolates the frequency of cloud aggregation, and the difference between R = 1 and the flat arm isolates the grouping into edges, that is, the two-level average.",
 [NEW,
  ("ok", "事实核对", "三个臂的定义对着 <code>harness/matched_topology.py</code> 与登记表（MTH1 = 4 边缘 R = 1；MTF = 单边缘 + 4 个虚拟组）核过；读数窗口 255–300 与判定脚本一致。", ""),
  ("S", "「that is」", "STYLE 第八节不让用 that is。建议直接用同位语（见改写）。", "")],
 rw_en="The difference between R = 5 and R = 1 isolates the frequency of cloud aggregation, and the difference between R = 1 and the flat arm isolates the grouping into edges, the two-level average.",
 rw_zh="R = 5 与 R = 1 之差分离出云聚合的频率，R = 1 与扁平臂之差分离出分进边缘这件事，即两级平均。")

c("T2", "5.1.5 第 2 段：结果", "5.1.5 第 2 段（新）",
 "表 5.3 给出结果。"
 "这些实验只跑了两个种子（42 和 43），所以结果不如那些靠三个种子的结论可靠。"
 "两种布点下，三个臂最后的攻击成功率几乎相同（图 5.5 (a, c)，线是两个种子的均值，色带覆盖两个种子）；三个臂的曲线在最后 50 个有效轮里靠拢。"
 "集中布点下，受害组的攻击成功率在主设定与匹配扁平设定之间，两个种子分别相差 −0.005 和 0.018，攻击者组相差 −0.001 和 0.006。"
 "分散布点下，全部良性端的攻击成功率相差 0.026 和 0.003。"
 "所有差值都远低于 0.10，所以在这两个种子里，训练结束时分层既没有放大也没有遏制后门的扩散。"
 "全部良性端的攻击成功率第一次超过 0.5 的时间，种子之间的差别比臂之间的差别大，我们不从中读出差异。",
 "Table 5.3 gives the result. These experiments were run with two seeds, 42 and 43, so the result is less certain than those that rest on three. "
 "In both placements the three arms end at almost the same ASR (Figure 5.5 (a, c), where the lines are means of the two seeds and the bands span them); the curves of the three arms come close together in the last 50 effective rounds. "
 "With concentrated attackers, the ASR of the victim groups differs between the main setting and the matched flat setting by −0.005 and 0.018 in the two seeds, and that of the attacker group by −0.001 and 0.006. "
 "With dispersed attackers, the ASR of all benign clients differs by 0.026 and 0.003. "
 "All differences are far below 0.10, so in these two seeds the hierarchy neither amplifies nor contains the spread of the backdoor once training has ended. "
 "The time until the ASR of all benign clients first exceeds 0.5 varies more between seeds than between arms, and we do not read a difference from it.",
 [NEW,
  ("ok", "数字核对", "差值都对着表 5.3 的格子重算过（例如集中·受害组：0.995 − 1.000 = −0.005，0.996 − 0.978 = 0.018）；0.10 是预注册 N-023 的门槛。", ""),
  ("M", "种子数", "第三个种子（s44）没有跑成（你确认过权限已经撤销）。正文已经明说两个种子；摘要和第 6 章也都写了「rests on two seeds」。", ""),
  ("S", "分号", "「(…); the curves of the three arms…」一处分号，建议拆句。", "")],
 rw_en="In both placements the three arms end at almost the same ASR (Figure 5.5 (a, c), where the lines are means of the two seeds and the bands span them). The curves of the three arms come close together in the last 50 effective rounds.",
 rw_zh="两种布点下，三个臂最后的攻击成功率几乎相同（图 5.5 (a, c)，线是两个种子的均值，色带覆盖两个种子）。三个臂的曲线在最后 50 个有效轮里靠拢。")

c("T3", "表 5.3 聚合拓扑的影响（新表）", "表 5.3（新）",
 "表题：聚合拓扑的影响（种子 42 / 43；攻击成功率与精度取第 255–300 有效轮）。T0.5 是全部良性端的攻击成功率第一次超过 0.5 的有效轮。在匹配扁平设定里，受害组和攻击者组是主设定里受害边缘和攻击者边缘的客户端。\n"
 "布点 | 量 | 主设定 (R=5) | 主设定 R=1 | 匹配扁平\n"
 "集中 | 攻击成功率，受害组 | 0.995 / 0.996 | 0.999 / 0.914 | 1.000 / 0.978\n"
 "集中 | 攻击成功率，攻击者组 | 0.998 / 1.000 | 0.999 / 0.990 | 0.999 / 0.994\n"
 "集中 | 精度 | 0.862 / 0.876 | 0.880 / 0.884 | 0.902 / 0.912\n"
 "集中 | T0.5（有效轮） | 45 / 60 | 20 / 65 | 20 / 25\n"
 "分散 | 攻击成功率，全部良性端 | 0.998 / 0.998 | 0.958 / 0.973 | 0.972 / 0.995\n"
 "分散 | 精度 | 0.867 / 0.867 | 0.881 / 0.880 | 0.906 / 0.912\n"
 "分散 | T0.5（有效轮） | 65 / 25 | 25 / 35 | 25 / 30",
 "Table 5.3: Effect of the aggregation topology (seeds 42 / 43; ASR and accuracy over effective rounds 255–300). T0.5 is the first effective round at which the ASR of all benign clients exceeds 0.5. In the matched flat setting, the victim and attacker groups are the clients of the victim edges and of the attacker edge of the main setting.\n"
 "Placement | Quantity | Main (R = 5) | Main with R = 1 | Matched flat\n"
 "Concentrated | ASR, victim groups | 0.995 / 0.996 | 0.999 / 0.914 | 1.000 / 0.978\n"
 "Concentrated | ASR, attacker group | 0.998 / 1.000 | 0.999 / 0.990 | 0.999 / 0.994\n"
 "Concentrated | Accuracy | 0.862 / 0.876 | 0.880 / 0.884 | 0.902 / 0.912\n"
 "Concentrated | T0.5 (effective rounds) | 45 / 60 | 20 / 65 | 20 / 25\n"
 "Dispersed | ASR, all benign clients | 0.998 / 0.998 | 0.958 / 0.973 | 0.972 / 0.995\n"
 "Dispersed | Accuracy | 0.867 / 0.867 | 0.881 / 0.880 | 0.906 / 0.912\n"
 "Dispersed | T0.5 (effective rounds) | 65 / 25 | 25 / 35 | 25 / 30",
 [NEW, ("ok", "出处", "全部格子取自 <code>harness/matched_topology.py</code> 对 SNAP / MTH1 / MTF 两个种子的输出。", "")],
 nolint=True)

c("T4", "图 5.5 聚合拓扑的影响（新图）", "图 5.5（新，<code>fig5_6_topology</code>）",
 "图注：聚合拓扑的影响（种子 42 和 43）。(a, b) 集中攻击者：受害组的攻击成功率与个性化精度。(c, d) 分散攻击者：全部良性端的攻击成功率与个性化精度。R = 5 的主设定（实线）、R = 1 的主设定（虚线）和匹配扁平设定（点划线）；线是均值，色带覆盖两个种子。",
 "Effect of the aggregation topology (seeds 42 and 43). (a, b) Concentrated attackers: ASR of the victim groups and personalized accuracy. (c, d) Dispersed attackers: ASR of all benign clients and personalized accuracy. Main setting with R = 5 (solid), main setting with R = 1 (dashed) and matched flat setting (dash-dotted); lines are means and bands span the two seeds.",
 [NEW, ("ok", "画图入口", "<code>harness/thesis_figures.py</code> 的 <code>plot_topology</code>；逐图说明在 <code>FIGURE-NOTES.md</code> 图 5.6 一节（文件名沿用 5_6，论文里编号是 5.5）。", "")],
 extra='<img src="figures/fig5_6_topology.png" style="width:100%">')

c("T5", "5.1.5 第 3 段：差异拆成两部分 + 精度", "5.1.5 第 3 段（新）",
 "差异的两个部分也都很小。"
 "在 R = 5 与 R = 1 之间，即来自云聚合频率的部分，受害组的攻击成功率相差 −0.004 和 0.082；在 R = 1 与扁平臂之间，即来自分进边缘的部分，相差 −0.001 和 −0.064。"
 "在种子 43 里，这两部分符号相反，大体相互抵消。"
 "分散布点下，频率部分是 0.040 和 0.024，分组部分是 −0.014 和 −0.021。"
 "拓扑确实影响干净精度（图 5.5 (b, d)）。"
 "在全部四个运行里，主设定都比匹配扁平设定的精度低 0.036–0.045。"
 "这个差距中，0.008–0.018 来自云聚合的频率，0.022–0.032 来自分进边缘。",
 "The two parts of the difference also stay small. "
 "Between R = 5 and R = 1, the part due to the frequency of cloud aggregation, the ASR of the victim groups differs by −0.004 and 0.082, and between R = 1 and the flat arm, the part due to the grouping into edges, by −0.001 and −0.064. "
 "In seed 43 the two parts have opposite signs and largely cancel. "
 "With dispersed attackers the frequency part is 0.040 and 0.024 and the grouping part −0.014 and −0.021. "
 "The topology does affect the clean accuracy (Figure 5.5 (b, d)). "
 "The main setting is 0.036–0.045 less accurate than the matched flat setting in all four runs. "
 "Of this gap, 0.008–0.018 comes from the frequency of cloud aggregation and 0.022–0.032 from the grouping into edges.",
 [NEW,
  ("M", "种子 43 的「相互抵消」要不要多说一句", "种子 43 两部分是 +0.082 与 −0.064，单看任一部分都接近 0.10 的门槛，只是加起来抵消。正文已经说了「大体相互抵消」。如果 Ahmed 追问「频率本身有没有作用」，诚实的回答是：两个种子里一个是 −0.004、一个是 0.082，说不清。我倾向不加，因为结论句只针对总差。", ""),
  ("ok", "精度数字", "0.036–0.045 = 表 5.3 主设定与匹配扁平的精度差（四个运行）；拆分对着 R = 1 那一列重算过。", "")])

c("T6", "5.1 小结（改写）", "5.1 最后一段（三条结论 → 四条）",
 "四点观察概括本节。"
 "投毒一开始攻击者边缘就被植入，在我们试过的每个训练阶段都如此，到达受害边缘的峰值也不依赖于阶段。"
 "干净的边缘只通过云聚合被感染，而每次聚合注入的比该边缘在一个周期内洗掉的多。"
 "攻击者停下之后，后门退回到底线，分层设定和扁平设定都一样。"
 "一个用同样数据训练同一批客户端的扁平系统，最后的攻击成功率相同，所以分层改变的是后门的路径，而在我们手里的两个种子里，不改变它扩散多远。"
 "下一节问边缘服务器能不能看到这一切的发生。",
 "Four observations summarize this section. "
 "The attacker edge is implanted as soon as poisoning starts, at every stage of training that we tried, and the peak that reaches the victim edges does not depend on the stage either. "
 "A clean edge is infected only through cloud aggregation, and each aggregation injects more than the edge washes out within a cycle. "
 "Once the attackers stop, the backdoor fades back to the floor, in the hierarchical and in the flat setting alike. "
 "A flat system that trains the same clients on the same data ends at the same ASR, so the hierarchy changes the path of the backdoor but not, in the two seeds that we have, how far it spreads. "
 "The next section asks whether an edge server can see any of this happening.",
 [chg("「Three observations」改成「Four observations」，加了第四条（拓扑那一句）；其余逐字不变。"),
  ("ok", "与摘要、第 6 章一致", "摘要写「changes the final ASR by at most 0.026」，第 6 章 RQ1 的回答也引了同一结论并注明两个种子。", "")])

# ---------------------------------------------------------------- 5.3.4
c("D1", "5.3.4 第 1 段：攻击者怎么伪造、问两个问题", "5.3.4 第 1 段（新）",
 "第 5.2 节里最强的检测信号是上传的 BN 统计量的范数，而要求 D3 依据的说法是攻击者能把它去掉（第 4.3.1 节）。"
 "我们用一个自适应攻击者检验这个说法：它照常投毒、训练生成器，但替换上传里的 BN 统计量。"
 "在本地更新期间，它在每一步、投毒之前，用当前的权重在批次的干净部分上累计统计量，然后上传这些统计量，而不是投毒训练得到的统计量。"
 "它上传的权重不变。"
 "我们在分散布点下把它与诚实攻击者比较，B = 0，三个种子；第 5.2 节就是在这个设定下测到这个信号的。"
 "我们问两个问题，每个的门槛都是 0.10：统计量范数的全局视角 AUROC 是否下降；全部良性端的攻击成功率是否下降，后者对攻击来说是一种代价。",
 "The strongest detection signal of Section 5.2 is the norm of the uploaded BN statistics, and requirement D3 rests on the claim that an attacker can remove it (Section 4.3.1). "
 "We test this claim with an adaptive attacker that poisons and trains its generator as before but replaces the BN statistics in its upload. "
 "During the local update it accumulates, at every step and before poisoning, the statistics of the current weights on the clean part of the batch, and it uploads these instead of the statistics of the poisoned training. "
 "The weights that it uploads are unchanged. "
 "We compare it with the honest attacker under dispersed placement, the setting in which Section 5.2 measured the signal, with B = 0 and three seeds. "
 "Two questions are asked, each with a threshold of 0.10: whether the global-view AUROC of the statistics norm drops, and whether the ASR of all benign clients drops, which would be a cost to the attack.",
 [NEW,
  ("ok", "与代码一致", "伪造方式 = <code>backdoor.bn_forge: traj</code>（<code>fedavg/attack/bn_forge.py</code>：主干段每步、投毒前对干净批前向，只累计影子统计量）。门槛 0.10 = 预注册 N-020（判定 <code>bnf_verdict.py dispersed</code>）。", ""),
  ("S", "「Two questions are asked」是被动句", "STYLE 第五节不喜欢「规则 / 判定」做主语的元话语；这里还好，但可以更平白（见改写）。", "")],
 rw_en="We ask two questions, each with a threshold of 0.10: whether the global-view AUROC of the statistics norm drops, and whether the ASR of all benign clients drops, which would be a cost to the attack.",
 rw_zh="我们问两个问题，每个的门槛都是 0.10：统计量范数的全局视角 AUROC 是否下降；全部良性端的攻击成功率是否下降，后者对攻击来说是一种代价。")

c("D2", "5.3.4 第 2 段：分散布点的结果", "5.3.4 第 2 段（新）",
 "表 5.6 与图 5.17 (a) 给出结果。"
 "伪造在每个种子里都降低了统计量范数的全局视角 AUROC，从 0.876、0.902 和 0.918 降到 0.777、0.738 和 0.884。"
 "降幅是 0.098、0.163 和 0.034，均值 0.0985，刚好低于 0.10 的门槛，而且各种子之间相差将近五倍。"
 "在最后十个云轮里，平均降幅是 0.124。"
 "所以这个信号在每个种子里都变弱了，但变弱的幅度太不均匀，说不上伪造把它去掉了。"
 "第 5.3.3 节的参照分数受的影响大得多。"
 "它的 AUROC 平均从 0.907 降到 0.540，接近随机；在部署的阈值下，攻击者上传能通过的比例从 0.196 升到 0.821。"
 "图 5.17 (b) 用种子 42 展示了这一点：诚实统计量下，大约从第 60 有效轮起的大多数云轮里，攻击者分数的中位数都在阈值之上；而伪造攻击者的中位数一直在阈值之下，与良性上传持平或更低。"
 "权重范数没有失去区分度；伪造时是 0.820，不伪造时是 0.752。"
 "伪造对攻击没有代价：全部良性端的攻击成功率只低 0.010–0.039，精度至多相差 0.003。",
 "Table 5.6 and Figure 5.17 (a) show the result. "
 "Forging lowers the global-view AUROC of the statistics norm in every seed, from 0.876, 0.902 and 0.918 to 0.777, 0.738 and 0.884. "
 "The drop is 0.098, 0.163 and 0.034, with a mean of 0.0985, just below the threshold of 0.10, and it differs by a factor of almost five between the seeds. "
 "Over the last ten cloud rounds the mean drop is 0.124. "
 "The signal therefore becomes weaker in every seed, but by an amount too uneven to say that forging removes it. "
 "The reference score of Section 5.3.3 is affected far more. "
 "Its AUROC falls from 0.907 to 0.540 on average, close to chance, and at the deployed threshold the share of attacker uploads that pass rises from 0.196 to 0.821. "
 "Figure 5.17 (b) shows this for seed 42: with honest statistics, the median score of the attackers lies above the threshold in most cloud rounds after about effective round 60, whereas that of the forging attacker stays below it, at or below the level of the benign uploads. "
 "The weight norm does not lose separation; it is 0.820 with forging against 0.752 without. "
 "Forging costs the attack nothing: the ASR of all benign clients is lower by only 0.010–0.039, and the accuracy differs by at most 0.003.",
 [NEW,
  ("M", "均值 0.0985 是四位小数（见问题 2）", "未四舍五入的三个降幅是 0.09824、0.16303、0.03410，均值 0.098456。按三位小数写是 <b>0.098</b>，仍低于 0.10，结论不变。现在的 0.0985 是判定 JSON 里四位小数的值。", ""),
  ("ok", "其余数字", "AUROC、通过率、攻击成功率都对着 <code>bnfd_verdict.json</code> 核过；图 (b) 的阈值 τ = 0.120629 与过滤实验部署的阈值相同。", ""),
  ("S", "分号", "「does not lose separation; it is 0.820…」一处分号。", "")],
 rw_en="The drop is 0.098, 0.163 and 0.034, with a mean of 0.098, just below the threshold of 0.10, and it differs by a factor of almost five between the seeds. … The weight norm does not lose separation. Its AUROC is 0.820 with forging against 0.752 without.",
 rw_zh="降幅是 0.098、0.163 和 0.034，均值 0.098，刚好低于 0.10 的门槛，而且各种子之间相差将近五倍。……权重范数没有失去区分度。它的 AUROC 伪造时是 0.820，不伪造时是 0.752。")

c("D3", "表 5.6 诚实与伪造攻击者（新表）", "表 5.6（新）",
 "表题：分散布点、B = 0 下的诚实与伪造攻击者。三个种子的均值，括号里是最小值和最大值。AUROC 都是全局视角的；通过率是参照分数低于部署阈值的攻击者上传的比例。\n"
 "量 | 诚实攻击者 | 伪造攻击者\n"
 "AUROC，统计量范数 | 0.898 (0.876–0.918) | 0.800 (0.738–0.884)\n"
 "AUROC，权重范数 | 0.752 (0.636–0.817) | 0.820 (0.680–0.891)\n"
 "AUROC，参照分数 | 0.907 (0.847–0.957) | 0.540 (0.444–0.592)\n"
 "阈值下的通过率 | 0.196 (0.053–0.432) | 0.821 (0.694–0.989)\n"
 "攻击成功率，全部良性端 | 0.986 (0.961–0.998) | 0.958 (0.928–0.987)",
 "Table 5.6: Honest and forging attackers under dispersed placement, B = 0. Mean of three seeds, with the minimum and maximum in parentheses. The AUROC values are those of the global view; the pass rate is the share of attacker uploads whose reference score lies below the deployed threshold.\n"
 "Quantity | Honest attacker | Forging attacker\n"
 "AUROC, statistics norm | 0.898 (0.876–0.918) | 0.800 (0.738–0.884)\n"
 "AUROC, weight norm | 0.752 (0.636–0.817) | 0.820 (0.680–0.891)\n"
 "AUROC, reference score | 0.907 (0.847–0.957) | 0.540 (0.444–0.592)\n"
 "Pass rate at the threshold | 0.196 (0.053–0.432) | 0.821 (0.694–0.989)\n"
 "ASR, all benign clients | 0.986 (0.961–0.998) | 0.958 (0.928–0.987)",
 [NEW, ("ok", "出处", "全部取自 <code>bnfd_verdict.json</code>（三个种子）。", "")], nolint=True)

c("D4", "图 5.17 伪造统计量的自适应攻击者（新图）", "图 5.17（新，<code>fig6_11_adaptive_attacker</code>）",
 "图注：伪造 BN 统计量的自适应攻击者。(a) 分散布点下三个分数的 AUROC，诚实攻击者（空心圆）与伪造攻击者（叉）；标记是种子，条是均值。(b) 种子 42、分散布点下，攻击者上传与良性上传每个云轮的参照分数中位数；点线是过滤阈值。(c) 集中攻击者下受害边缘的攻击成功率：不设防、B = 1 且统计量诚实、B = 1 且统计量伪造、以及随机方向的安慰剂；线是均值，色带覆盖各种子。",
 "Adaptive attacker that forges the BN statistics. (a) AUROC of three scores under dispersed placement, honest (open circles) and forging (crosses) attackers; markers are seeds and bars are means. (b) Median reference score per cloud round of the attackers' uploads and of the benign uploads, seed 42, dispersed placement; the dotted line is the filtering threshold. (c) ASR of the victim edges with concentrated attackers: no defense, B = 1 with honest statistics, B = 1 with forged statistics, and the random-direction placebo; lines are means and bands span the seeds.",
 [NEW, ("ok", "画图入口", "<code>harness/thesis_figures.py</code> 的 <code>plot_adaptive</code>；逐图说明在 <code>FIGURE-NOTES.md</code> 图 6.11 一节（文件名沿用 6_11，论文里编号是 5.17）。", "")],
 extra='<img src="figures/fig6_11_adaptive_attacker.png" style="width:100%">')

c("D5", "5.3.4 第 3 段：集中布点 + 安慰剂", "5.3.4 第 3 段（新）",
 "我们还在集中布点、B = 1 下跑了伪造攻击者，即第 5.3.1 节的设定，记录参照分数但不丢弃任何上传。"
 "在这里，参照分数几乎能完美地区分诚实攻击者，AUROC 为 0.996，伪造把它降到 0.591。"
 "会通过阈值的攻击者上传比例从 0.000–0.028 升到 0.681–0.950。"
 "在这个设定里，伪造还改变了攻击本身：受害边缘的攻击成功率比诚实攻击者高 0.179、0.268 和 0.163，精度至多相差 0.002（图 5.17 (c)）。"
 "为了检查是不是任何这么大的统计量改动都会有同样效果，我们跑了一个安慰剂攻击者：它把统计量改动相近的幅度，但在随机选的通道里把改动的方向翻过来。"
 "它在受害边缘的攻击成功率只高 0.025、0.082 和 0.056，尽管它的改动是伪造改动的 1.30 到 1.42 倍，而且它的参照分数更容易区分（AUROC 0.999）。"
 "所以这个增加取决于伪造统计量的方向。"
 "我们不知道其中的机制。"
 "伪造的统计量进入训练的唯一途径，即客户端收到的第一个模型，大约在云轮 10 就关闭了，而差距在云轮 30 之后才出现；而且这个结果只靠三个种子。",
 "We also ran the forging attacker with concentrated placement and B = 1, the setting of Section 5.3.1, with the reference score recorded but no upload discarded. "
 "Here the reference score separates honest attackers almost perfectly, with an AUROC of 0.996, and forging lowers it to 0.591. "
 "The share of attacker uploads that would pass the threshold rises from 0.000–0.028 to 0.681–0.950. "
 "In this setting forging also changes the attack itself: the ASR of the victim edges is higher by 0.179, 0.268 and 0.163 than with the honest attacker, at an accuracy difference of at most 0.002 (Figure 5.17 (c)). "
 "To check whether any change of the statistics of this size would do the same, we ran a placebo attacker that changes its statistics by a similar amount but flips the direction of the change in randomly chosen channels. "
 "Its ASR in the victim edges is higher by only 0.025, 0.082 and 0.056, although its change is 1.30 to 1.42 times as large, and its reference score is even easier to separate (AUROC 0.999). "
 "The increase thus depends on the direction of the forged statistics. "
 "We do not know the mechanism. "
 "The only path by which the forged statistics enter training, the first model that a client receives, is closed by about cloud round 10, whereas the gap opens after cloud round 30, and the result rests on three seeds.",
 [NEW,
  ("ok", "数字核对", "0.179 / 0.268 / 0.163 = BNFC 对 ERP（同种子、只差 <code>bn_forge</code>）；安慰剂 = BNFS（N-019）；「首次接收通道」关闭在云轮 9 / 10 / 11（F-145）。", ""),
  ("M", "这一段放正文还是附录（问题 3）", "它是一个没想通机制的「意外发现」：伪造在集中布点下让攻击更强。好处是诚实（安慰剂排除了「随便改统计量都行」），坏处是 Ahmed 可能追问机制，而我们答不上来。", "")])

c("D6", "5.3.4 第 4 段：结论", "5.3.4 最后一段（新）",
 "合起来看，任何把上传的统计量当作证据的检测器，攻击者都可以零代价地躲过：参照分数在两种布点下都失去区分度，统计量范数失去一部分。"
 "所以这类检测器不是部署防御的可靠基础，这也是边缘共享块不依赖检测的原因。",
 "Taken together, any detector that uses the uploaded statistics as evidence can be evaded by an attacker at no cost: the reference score loses its separation in both placements, and the statistics norm loses part of it. "
 "Such detectors are therefore not a safe basis for a deployed defense, which is the reason why edge-shared blocks do not rely on detection.",
 [NEW,
  ("M", "「any detector」比证据宽", "我们只测了两个分数（统计量范数、参照分数）和一种伪造方式。「any detector that uses the uploaded statistics」是推广。建议收窄成「the two detectors that we tested」，或者加「we expect」。见改写。", ""),
  ("M", "「at no cost」在集中布点下其实是「负代价」", "集中布点下伪造反而让攻击更强（D5）。「at no cost」没错，但读者可能以为两种布点都只测了分散。可以不改。", "")],
 rw_en="Taken together, both detectors that we tested on the uploaded statistics can be evaded at no cost to the attack: the reference score loses its separation in both placements, and the statistics norm loses part of it. We therefore do not consider detectors that rely on the uploaded statistics a safe basis for a deployed defense, which is why edge-shared blocks do not rely on detection.",
 rw_zh="合起来看，我们在上传统计量上测过的两个检测器，攻击者都可以在攻击零代价的情况下躲过：参照分数在两种布点下都失去区分度，统计量范数失去一部分。因此我们不认为依赖上传统计量的检测器是部署防御的可靠基础，这也是边缘共享块不依赖检测的原因。")

# ---------------------------------------------------------------- 5.4
c("B0", "5.4 开头（新）", "5.4 第 1 段（新）",
 "本节把提出的防御与分层设定下两种已有的防御作比较：两种参与率下的逐坐标中位数（第 5.4.1 节），以及边缘层的 FLTrust（第 5.4.2 节）。"
 "两者都在第 4.3.6 节描述。",
 "This section compares the proposed defenses with two established ones in the hierarchical setting: the coordinate-wise median at two participation rates (Section 5.4.1) and FLTrust at the edge layer (Section 5.4.2). Both are described in Section 4.3.6.",
 [NEW, ("M", "FLTrust 实际没有结果", "开头说「compares … with FLTrust」，但 5.4.2 只有设定和红框。如果问题 1 选「改红框为『未运行』」，这句要改成「and describes FLTrust at the edge layer, which we could not run (Section 5.4.2)」之类。", "")])

c("B1", "5.4.1 第 2 段：参与率 0.1 的问题 + 重做的设计", "5.4.1 第 2 段（改写）",
 "然而在参与率 0.1 下，一个边缘每个边缘轮只聚合两三个上传，而两个值的中位数就是它们的平均。"
 "因此我们在参与率 0.2 下重做边缘层中位数，这时每个边缘轮聚合五个上传；集中攻击者、B = 0、三个种子，并与同一参与率下不设防的对照比较。",
 "At a participation rate of 0.1, however, an edge aggregates only two or three uploads per edge round, and the median of two values is their mean. "
 "We therefore repeat the edge-layer median at a participation rate of 0.2, where each edge round aggregates five uploads, with concentrated attackers, B = 0 and three seeds, and compare it with a control without defense at the same rate.",
 [chg("12-05 版这里写的是「这些运行不是公平检验……我们没有跑更公平的检验」，后面跟一个红框问导师要不要加。现在 MEDH（参与率 0.2）已经跑完，所以改成报告重做的实验；原来的红框删掉了。"),
  ("ok", "设计", "MEDH = 集中 × B = 0 × 参与率 0.2 × s42–44，对照是同参与率不设防；判定 <code>baseline_verdict.py medh</code>（预注册 N-021）。", "")])

c("B2", "5.4.1 第 3 段：参与率 0.2 的结果", "5.4.1 第 3 段（新）",
 "每个边缘轮有五个上传时，中位数仍然没有去掉后门。"
 "受害边缘的攻击成功率从不设防时的 0.994、0.905 和 0.996 变成用中位数时的 0.958、0.892 和 0.861，降了 0.037、0.013 和 0.135（均值 0.062），离 0.5 的目标很远。"
 "攻击者边缘不受影响（至多降 0.014），精度至多变化 0.001。"
 "中位数确实让后门没那么有把握：受害边缘的触发器间隔从 6.46、4.31 和 7.17 降到 4.59、3.10 和 3.34。"
 "所以第一个实验里的弱效果不是由于对两三个值取中位数造成的。",
 "With five uploads per edge round, the median still leaves the backdoor in place. "
 "The ASR of the victim edges goes from 0.994, 0.905 and 0.996 without defense to 0.958, 0.892 and 0.861 with the median, a drop of 0.037, 0.013 and 0.135 (mean 0.062), far from the goal of 0.5. "
 "The attacker edge is not affected (a drop of at most 0.014), and the accuracy changes by at most 0.001. "
 "The median does make the backdoor less confident: the trigger margin in the victim edges falls from 6.46, 4.31 and 7.17 to 4.59, 3.10 and 3.34. "
 "The weakness of the first experiment was therefore not caused by taking the median of two or three values.",
 [NEW,
  ("ok", "数字核对", "对着 MEDH 判定输出核过；第一个降幅 0.037 是未四舍五入值之差（0.994 − 0.958 用两个已舍入的数算是 0.036），这一类差 0.001 的情况全文还有几处，都以未舍入值为准。", ""),
  ("M", "结论句略强", "「not caused by …」只用一个更高的参与率（五个上传）检验过。可以写成「was not only caused by …」。我倾向保留原句，因为五个上传时中位数已经不是平均，而效果几乎没变。", "")])

c("B3", "5.4.2 FLTrust（设定 + 红框）", "5.4.2 全节（新）",
 "FLTrust 在边缘层运行，以每个边缘的干净集作为根数据集，参与率与主协议相同，B = 0，集中攻击者，三个种子。"
 "它的对照是同一布点、同一种子的不设防运行。"
 "要报的量和目标与中位数相同。\n"
 "【红框：需要作者输入】边缘层 FLTrust 的结果待补：先跑两个短的探路运行，然后三个集中攻击者的运行（约 4.4 GPU 小时）。报告受害边缘与攻击者边缘的攻击成功率降幅、精度代价，以及攻击者上传与良性上传信任分为零的频率。",
 "FLTrust runs at the edge layer with the clean set of each edge as its root dataset, at the participation rate of the main protocol, with B = 0, with concentrated attackers and three seeds. "
 "Its control is the run without defense of the same placement and seed. "
 "The quantities and the goal are those of the median.\n"
 "[Author input needed] Results of edge-layer FLTrust are pending: a pilot of two short runs, then three runs with concentrated attackers (about 4.4 GPU hours). Report the drop in the ASR of the victim edges and of the attacker edge, the accuracy cost, and how often attacker and benign uploads receive a trust score of zero.",
 [NEW,
  ("M", "红框的文字已经过时（问题 1）", "你选了「保留红框给 Ahmed 看」。但框里写的是「待补，约 4.4 GPU 小时」，像是还会跑；实际是计算资源已撤销、不会跑了。Ahmed 读到会以为还在排队。5.5 末尾还有第二个 FLTrust 红框（「结果出来后把它加进表 5.7」），也是同样的问题。", ""),
  ("ok", "代码是现成的", "<code>defense.name: fltrust</code> 已实现并有测试（<code>test_fltrust_spec</code> / <code>test_fltrust_tf</code>），只是没有跑。", "")])

c("B4", "5.4 最后一段：为什么不评估较弱的攻击", "5.4 最后一段（新）",
 "我们不评估用固定触发器的较弱攻击，比如 BadNets、Blended 和 DBA。"
 "Bad-PFL 是专门针对个性化带来的保护设计的（第 2.8 节），而固定触发器在这种保护面前本来就弱：在 Qin 等人的研究里，针对把分类头留在本地的 FedRep，它们的攻击成功率一直低于 20%。"
 "我们没有在我们的系统里验证这一点。",
 "We do not evaluate weaker attacks with a fixed trigger, such as BadNets, Blended and DBA. "
 "Bad-PFL is designed against the protection that personalization gives (Section 2.8), whereas fixed triggers are already weak against it: against FedRep, which keeps the classification head private, they stayed below an ASR of 20% in the study of Qin et al. [8]. "
 "We did not verify this in our system.",
 [chg("12-05 版里这件事在红框里问导师（「较弱的攻击还没跑」）。ATKP / ATK 后来挂了 <code>atk-dropped</code>，不再交；所以现在改成正文说明不评估的理由，并且明说没在本系统验证。"),
  ("M", "Qin 等人的 20% 要再核一次原文", "第 2.8 节写的是「对 FedRep 的 BadNets 等攻击低于 20%」，出自 Qin et al. 2023 的表。我在这个会话里没有重新打开原文核对；12-05 之前写 2.8 时核过。你要的话我把对应的表号补进 FACTCHECK。", "")])

c("C1", "5.5 跟着改的两处", "5.5 第 1 段末尾 + 最后一段",
 "（第 1 段末）只有过滤能作用到攻击者边缘（0.781–0.800）。中位数几乎没有效果，每个边缘轮五个上传时也一样（同参与率下 0.904 对不设防的 0.965），而加固需要的计算最多。……\n"
 "【红框：需要作者输入】边缘层 FLTrust 的结果出来后，把它的一行加进表 5.7，并把它和参与率 0.2 的中位数加进图 5.18。\n"
 "（表 5.7 新加两行，标 †）不设防，参与率 0.2：0.965 / 0.998；边缘层中位数，参与率 0.2：0.904 / 0.993，精度降 0.000，计算可忽略。脚注：参与率 0.2 而不是 0.1，每个边缘轮五个上传；只有集中布点。",
 "Only filtering reaches the attacker edge (0.781–0.800). The medians have almost no effect, also with five uploads per edge round (0.904 against 0.965 without defense at the same participation rate), and hardening needs the most compute. …\n"
 "[Author input needed] When the results of edge-layer FLTrust are in, add its row to Table 5.7, and add it and the median at a participation rate of 0.2 to Figure 5.18.\n"
 "(Two new rows in Table 5.7, marked †) No defense, participation 0.2: 0.965 / 0.998; Median, edge layer, participation 0.2: 0.904 / 0.993, accuracy drop 0.000, compute negligible. Footnote: participation rate 0.2 instead of 0.1, five uploads per edge round; concentrated placement only.",
 [chg("加了「每个边缘轮五个上传时也一样」半句、表 5.7 两行带 † 的 MEDH、第二个 FLTrust 红框；其余只是三位小数。"),
  ("M", "图 5.18 还没有 MEDH", "红框里写的「把参与率 0.2 的中位数加进图 5.18」这件事我可以现在就做，不依赖 FLTrust。要做的话告诉我。", "")],
 nolint=True)

qs = [
 dict(id="Q1", title="问题 1：两个 FLTrust 红框的文字怎么写",
      why="<b>背景</b>：你定了保留红框给 Ahmed 看。但两个框的文字是在「还会跑」的前提下写的（「待补，约 4.4 GPU 小时」「结果出来后加进表 5.7」）。现在计算资源已经撤销，FLTrust 不会跑了。"
          "<b>三个办法</b>：(a) 保留红框，但改成如实的说明：「FLTrust 已实现但没有运行：计算资源在运行前结束。请导师决定 5.4.2 是保留为『只描述设定』还是删去」，5.5 的红框同样改，5.4 开头那句也跟着改（我倾向：Ahmed 读到的是事实，决定权仍在他）；(b) 文字不动；(c) 删掉 5.4.2 和两个红框，5.4 只讲中位数。",
      opts=[dict(v="honest", t="(a) 保留红框，改成「未运行，请导师决定」", rec=True), dict(v="keep", t="(b) 红框文字不动"), dict(v="drop", t="(c) 删掉 FLTrust 一节和红框")]),
 dict(id="Q2", title="问题 2：均值 0.0985 改成三位小数吗",
      why="<b>背景</b>：全书统一三位小数（Sheng 的批注）。5.3.4 的「mean of 0.0985」是四位。未四舍五入的均值是 0.098456，三位小数写作 <b>0.098</b>，仍然低于 0.10，结论不变。保留四位的唯一理由是让「刚好低于 0.10」更显眼，但 0.098 已经足够。"
          "<b>两个办法</b>：(a) 改成 0.098（我倾向）；(b) 保留 0.0985，并在 numfmt 检查里标为例外。",
      opts=[dict(v="3dp", t="(a) 改成 0.098", rec=True), dict(v="4dp", t="(b) 保留 0.0985")]),
 dict(id="Q3", title="问题 3：集中布点下「伪造让攻击更强」那一段放哪里",
      why="<b>背景</b>：D5 那一段报告了一个机制不明的结果：集中布点、B = 1 下，伪造统计量让受害边缘的攻击成功率高 0.16–0.27，安慰剂只高 0.03–0.08，所以与方向有关；但伪造进入训练的唯一通道在云轮 10 就关了，而差距在云轮 30 之后才出现。"
          "<b>三个办法</b>：(a) 留在正文，保持现在「我们不知道机制」的诚实写法（我倾向：它也说明了参照分数在集中布点下同样失效，这一半对结论有用）；(b) 正文只留参照分数失效那两句，把攻击变强与安慰剂挪到附录；(c) 整段挪到附录。",
      opts=[dict(v="main", t="(a) 留在正文", rec=True), dict(v="split", t="(b) 正文只留检测部分，其余挪附录"), dict(v="appendix", t="(c) 整段挪附录")]),
]

write(sys.argv[1] if len(sys.argv) > 1 else "/tmp/c5d1/data.js", cards, qs)
print(len(cards))
