"""外部审稿意见（AI 审稿报告）逐条审读页（块号 x1，2026-12-06）。
每张卡：现在的 tex 原文（en / zh）→ 我的评估（审稿意见栏）→ 建议改写（rw_en / rw_zh）。tex 一字未改。
用法：python3 gen_x1.py <输出 data.js>
数字出处：BN 两口径表 = 本会话读 results/**/*.metrics.json（pm_acc、pm_acc_stale，末 10 个评估点，同种子配对）；
其余取自第 4、5 章已有的句子与 experiments/thesis/analysis/defense_balance.md。
"""
import sys, os, re
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write

cards = []


def html(t):
    """页面上的英文栏：LaTeX 记号换成网页记号（tex 版就是本脚本里的原串）。"""
    if not t:
        return t
    t = re.sub(r"\\(?:gls|emph|textbf)\{(.*?)\}", r"\1", t)
    t = re.sub(r"~?\\[Cc]ref\{[^}]*\}", "[ref]", t)
    t = re.sub(r"\$([^$]*)\$", r"\1", t)
    return t.replace("\\,", " ").replace("~", " ")


def c(id, name, src, zh, en="", rv=None, rw_en=None, rw_zh=None, **kw):
    d = card(id, name, src, zh, html(en), rv or [], html(rw_en), rw_zh)
    d.update(kw)
    cards.append(d)


TBL = ("<table style='border-collapse:collapse;font-size:13px'><tr>%s</tr>%s</table>")


def table(head, rows):
    h = "".join("<th style='border:1px solid #bbb;padding:3px 8px;text-align:left'>%s</th>" % x for x in head)
    r = "".join("<tr>" + "".join("<td style='border:1px solid #ddd;padding:3px 8px'>%s</td>" % x for x in row) + "</tr>" for row in rows)
    return TBL % (h, r)


# ====================================================================== A 总览
c("A", "怎么看这一页（先看这一条）", "块号 x1：对 AI 审稿报告的逐条回应",
  "这一页把那份 AI 审稿报告里<b>值得动正文的每一条</b>做成一张卡：现在的原文 → 我的评估（对不对、证据在哪）→ 建议的改写。<b>tex 一字未改</b>，你点 ✔ 的才会写进去。"
  "<br><br><b>先说总判断</b>：报告里 <b>2 条已经过期、1 条表述不准</b>（它读的是第六章写出之前的旧 PDF）；<b>1 条非常准</b>（BN 陈旧，第 X05 卡，我用仓库里已有的数据证实了）；"
  "<b>8 条是措辞过强</b>，改几个词就行；其余是补一句交代。它还说「不建议再加大量新实验」，我同意。"
  "<br><br><b>已经过期 / 不准的</b>："
  "<br>① 「第六章空缺」——tex 里有完整草稿，英文拟稿在 <code>o6b1</code> 等你审。"
  "<br>② 「第 1 章有多处 ??」——现在只剩一个真的未定义引用 <code>sec:adaptive</code>（X01）；其余是旧 PDF 里第六章标签还不存在。"
  "<br>③ 「表 4.4 的 51/255 可能是笔误」——不是，51/255 = 0.2，配置文件里写的就是 0.2（X16 只改写法）。"
  "<br><br><b>和 o6b1 重叠的</b>：衰减措辞（X07）、假设 1 / 假设 2 的结论句（X10、X11）、<code>sec:adaptive</code> 的改法（X01）在 <code>o6b1</code> 的 F1–F3 里已经有同样的建议。"
  "那几张卡我只做了对照，你在 o6b1 点 ✔ 就行，不必在这一页重复。"
  "<br><br><b>卡片顺序</b>：提交前必须改（X01–X04）→ 实质性修改（X05–X09）→ 措辞与补充（X10–X21）→ 我没采纳或证据不足的（X22）→ 三个问题。"
  "<br><b>我没有证据的</b>：RoHFL 的出版信息和它的方法描述（X02，我没读过原文）；Krum / FoolsGold 之外的文献描述我都没重新核。",
  rv=[("M", "证据等级", "X05 的数字是我读 metrics.json 重算的；其余多数是读 tex 与 FACTCHECK 的核对。哪条要我再重算，告诉我。", "")])

# ====================================================================== P0
c("X01", "X01　必改：未定义的引用 sec:adaptive（报告 1.、第 3.3 节）", "03_adversary.tex:316；06_conclusion.tex:31",
  "<b>现在</b>：3.3 节的最后写「第 ?? 节讨论每个防御的一种自适应反制策略，并把一个最小的自适应对手作为补充实验运行」；第六章局限里还有「自适应攻击者（?? 节）仍待执行」。"
  "标签 <code>sec:adaptive</code> 在全书里没有定义。后半句还和别处矛盾：我们没有跑过自适应对手。"
  "<br><b>这是全书唯一真正的未定义引用</b>（我扫了所有 \\ref / \\cref / \\cite；另一个是 bib 里缺的 RoHFL，见 X02）。",
  "\\Cref{sec:adaptive} discusses an adaptive counter-strategy for each defense, and a minimal adaptive adversary is run as a supplementary experiment.",
  [("M", "与 o6b1 的 F3(b) 是同一处、同一改法", "你在 o6b1 点 ✔ 即可；落实时第六章草稿换进 tex，06 里的那句一并消失。", ""),
   ("C", "若实验会话跑了自适应攻击者", "（BNF 组：登记表里有，N-018 预注册草案等你确认）第二句改成结果，并把节号指向第 5 章新小节。", "")],
  "Section 6.2 discusses what an adaptive adversary could do against each defense. We did not test such an adversary.",
  "第 6.2 节讨论自适应对手可能对每个防御做什么。我们没有测试这样的对手。")

c("X02", "X02　必改：RoHFL 引用没有条目（报告 13.）", "02_preliminaries_and_rw.tex:473；main.bib 没有 TODO-RoHFL2023",
  "<b>现在</b>：2.9 里 RoHFL 一句的引用键是占位符 <code>TODO-RoHFL2023</code>，bib 里没有这一条，编译出来是 [?]。"
  "<br><b>报告给的出版信息</b>：Zhou 等，<i>Toward Robust Hierarchical Federated Learning in Internet of Vehicles</i>，IEEE Transactions on Intelligent Transportation Systems 24(5)，2023，5600–5614，DOI 10.1109/TITS.2023.3243003。"
  "<br><b>它还说</b>：这篇不是简单的信誉方法，而是「对数归一化 + 信誉更新」的层次化鲁棒聚合。",
  "RoHFL~\\cite{TODO-RoHFL2023} adds reputation scores to norm and similarity checks in vehicular networks.",
  [("M", "我没有证据：出版信息与方法描述都没核", "我没读过原文，网上取页被拦。报告里的作者名、页码、DOI 我无法独立确认，不能直接写进 bib。", ""),
   ("S", "办法", "(a) 你发 PDF，我用 pdftotext 对原文核，再写 bib 与这一句；(b) 你自己确认报告给的 DOI 后我照写；(c) 核不了就把这一句删掉（2.9 里它只占一句）。", "")],
  "RoHFL~\\cite{RoHFL2023} combines a logarithm-based normalization of the updates with a reputation score for each participant in vehicular networks.",
  "RoHFL 把对更新的基于对数的归一化与每个参与者的信誉分数结合起来，用于车联网。")

c("X03", "X03　必改：三个红色的「需要作者输入」框（报告 1.）", "04_methodology.tex:175、:655；05_evaluation.tex:747",
  "<b>现在</b>：4.3.1、4.5、5.4 各有一个红框（报告只数到 4.3.1 与 5.4 两个；4.5 那个问的是阶段一官方代码复现的两个数和「哪两个结果没复现」，见 X13）。它们是你有意放的占位，不是疏忽；但<b>提交前必须清掉</b>，否则 PDF 里就是给导师的备忘。"
  "<br><b>处理办法</b>（导师答复前后各一版）："
  "<br>• 4.3.1：D3 最后两句已经写明「这是从代码得出的推断，我们没有测试自适应攻击者」。导师不批 → 删框即可，正文不用改；批了并跑完 → D3 最后两句换成结果。"
  "<br>• 5.4：框前一段已经写「更公平的检验需要每次聚合有更多上传，我们没有跑」。导师不批 → 删框，再补一句说明更弱的攻击没有跑；批了 → 写结果。",
  "\\needsinput{Ask the supervisor whether to add baselines to this section. Two are missing: the edge-layer median with more uploads per aggregation, a participation rate of 0.2, and weaker attacks such as BadNets, Blended and DBA. Neither has been run.}",
  [("M", "仓库现状", "MEDF（公平的边缘中位数）与 ATKP / ATK（静态攻击）都已登记，截至我读到的分支，results/P2 里还没有它们的结果。", ""),
   ("C", "我把 grep 的结果列在这儿", "整个 Sections 目录里 \\needsinput 共 3 处（04:175、04:655、05:747）；TODO 只有 X02 那一个。", "")],
  "We did not run the edge-layer median with more uploads per aggregation, and we did not run weaker attacks such as BadNets, Blended and DBA. \\Cref{sec:threats} lists both as limits of this study.",
  "我们没有运行每次聚合有更多上传的边缘层中位数，也没有运行更弱的攻击，例如 BadNets、Blended 和 DBA。第 6.3 节把这两项都列为本研究的局限。")

c("X04", "X04　我自己查出来的：摘要里一句话与表 5.5 不符", "main.tex 摘要（英文第 2 段末句；瑞典语同步）；表 5.5",
  "<b>现在</b>：摘要写「所有被测试的防御都不保护承载攻击者的机构」。但表 5.5 与 5.3.3 写参照过滤把攻击者所在边缘从 0.999 降到 0.781，<b>且是唯一能到达那里的防御</b>（第六章草稿也写了）。"
  "摘要里根本没提参照过滤。这是报告没抓到、但考官会抓到的内部矛盾。"
  "<br><b>注意</b>：0.781 离「保护」还很远（降 0.22，且精度代价 0.021 刚过线），所以不能反过来说它保护了；准确的写法是「只有它碰得到那里」。"
  "<br><b>另一个我数出来的问题</b>：英文摘要现在约 <b>377 词</b>（我按空格数的），模板写明 250–350 词，已经超了；再加字要同时删字。",
  "None of the tested defenses protects the institution that hosts the attackers, and the first one loses most of its effect when every institution hosts attackers.",
  [("M", "摘要已超长", "英文摘要约 377 词，限制 250–350。这样改再加约 40 词，要另外删掉至少约 70 词（比如第一段背景压成两句）。要不要我同时给一版压缩稿？瑞典语版同步改，要你或懂瑞典语的人过一眼，我的瑞典语没有核对者。", ""),
   ("S", "与第六章草稿一致", "6.1 RQ3 已写「Only filtering reaches the attacker edge (0.78–0.80)」。", "")],
  "Neither of these two defenses protects the institution that hosts the attackers, and the first one loses most of its effect when every institution hosts attackers. Filtering the uploads against a clean reference set kept at the edge is the only tested defense that reaches that institution (0.78), but its accuracy cost of 0.021 is just above our limit of 0.02.",
  "这两个防御都不保护承载攻击者的机构，而第一个在每个机构都有攻击者时会失去大部分效果。用边缘保存的干净参照集过滤上传，是被测试的防御里唯一能到达那个机构的（0.78），但它的精度代价 0.021 刚好高于我们的限度 0.02。")

# ====================================================================== P1
c("X05", "X05　实质性：精度代价对「用哪个个性化模型测」敏感（报告 3.，最重要的一条）",
  "04_methodology.tex:840（4.7 临床精度）；06_conclusion.tex 的 Construct validity；FACTCHECK 里的 4.7 条目",
  "<b>现在</b>：4.7 写「评估用当前个性化模型：当前主干 + 客户端自己的头和 BN 统计量。私有统计量是客户端上一次参与时积累的，不会跟着之后变化的主干走，所以会低估精度。"
  "<b>防御与对照用同样方式测，所以差值不受影响</b>」。第六章草稿里同一意思：「paired accuracy costs are unaffected」。"
  "<br><br><b>报告的质疑</b>：不同防御臂的主干轨迹不同，主干与「过期统计量」的失配程度也就不同，所以「差值不受影响」没有被证明。"
  "<br><b>我的核查（不用 GPU）</b>：论文自己就有第二列——「上一次训练的个性化模型」（4.7 第一段说它作副列、隔点评估）。"
  "我用 <code>metrics.json</code> 里的 <code>pm_acc</code>（当前）与 <code>pm_acc_stale</code>（上一次训练的）重算了集中布点下每个防御的精度代价（各取末 10 个评估点，与同种子的不设防配对，3 个种子均值）："
  + table(["防御", "当前模型（现用，判定用它）", "上一次训练的模型", "差"],
          [["边缘共享块 B=1", "0.002", "0.008", "+0.007"],
           ["B=2", "0.010", "0.020", "+0.010"],
           ["B=4", "0.022", "0.033", "+0.011"],
           ["上传前加固", "0.012", "0.001", "<b>−0.011</b>"],
           ["参照过滤", "0.021", "0.008", "<b>−0.013</b>"],
           ["过滤 + B=1", "0.015", "0.016", "+0.001"],
           ["边缘层 / 云层中位数", "0.002 / 0.001", "0.000 / 0.000", "≈ 0"]]) +
  "<br><b>读法</b>：① 报告说对了：差值<b>会</b>随口径变，最多 0.013（三个种子的臂），<b>臂与臂的次序也变了</b>（现用口径里加固 0.012 比 B=2 贵；换口径后加固几乎免费、B=4 变成最贵）。"
  "② 参照过滤的 0.021 刚过 0.02，换口径后是 0.008——「刚好超限」这个结论对口径敏感。但过滤的攻击成功率降幅 0.460 本来就没到 0.5，所以总判定不变。"
  "③ B=2 在上一次训练口径下三个种子是 0.018 / 0.019 / 0.021，有一个种子超限。"
  "④ 仓库里早有同方向的记录：F-051（陈旧减当前 = 0.011 到 0.094，随拓扑变）、D-071 / F-077（G6 的 c 臂在陈旧列 0.027–0.029、只对 fresh 口径 ≤ 0.02），论文没有写进来。",
  "The private BN statistics of the current personalized model were accumulated during the last participation of the client and do not follow the body as it changes afterwards. The current personalized model therefore underestimates the clean accuracy. Differences between a defense and its control are measured in the same way and are not affected, but absolute accuracies should be read with this offset in mind.",
  [("M", "这个核查的局限（要写清楚）", "「上一次训练的模型」只在隔点的评估点有值（点数少）；它自己也有陈旧问题（很久没被选中的客户端主干很旧），所以<b>两列都不是真值，只是夹出一个范围</b>。报告建议的「固定主干、用干净数据重估 BN、不更新权重」才是更干净的参照。", ""),
   ("M", "重估目前只能在快照上做", "仓库里只有 SNAP / D3 的快照做过精确重估（F-134，E0 良性端精度升 0.075–0.14）。主线 run 有没有存快照，我没有查，没有证据说有。", ""),
   ("S", "预注册判定不动", "规则登记在当前口径上，各标签不变；变的是「差值不受影响」这句话和对代价的读法。", "")],
  "The private BN statistics of the current personalized model were accumulated during the last participation of the client and do not follow the body as it changes afterwards. The current personalized model therefore underestimates the clean accuracy. How large the offset is depends on how the body changes between participations, which differs between defenses, so a difference between a defense and its control is not free of it. \\Cref{tab:acc-columns} therefore gives the accuracy cost on the last-trained personalized model as well. It changes the cost of a defense by up to 0.013, and it changes the order of the defenses. The verdicts use the current personalized model, because the rules were registered on it, and the costs are best read as a range between the two columns.",
  "私有的 BN 统计量是当前个性化模型的客户端上一次参与时积累的，不会跟着之后变化的主干走。当前个性化模型因此低估了干净精度。这个偏差有多大，取决于主干在两次参与之间怎么变，而这在不同防御之间并不相同，所以防御与其对照之间的差值并不免于这个偏差。因此表 5.x 同时给出在上一次训练的个性化模型上的精度代价。它使一个防御的代价最多改变 0.013，也改变了防御的次序。判定使用当前个性化模型，因为规则是在它上面登记的，代价最好读作两列之间的一个范围。")

c("X06", "X06　实质性：给「防御目标」写清对象，并加一张判据汇总（报告 12.）",
  "04_methodology.tex:853（目标句）；05_evaluation.tex 表 5.5 与其前后正文",
  "<b>现在</b>：4.7 的目标句写「一个防御应把 ASR 降低至少 0.5、把当前个性化模型的精度降低至多 0.02，均与同种子的不设防 run 比较」——<b>没说「ASR」是哪个群体</b>。"
  "表 5.5 有三个 ASR 列，读者无从知道目标针对哪一列（预注册里是受害边缘；D-059）。"
  "<br><b>报告要的汇总表</b>。我按目标句与表 5.5、defense_balance 的数字算好了（集中布点；降幅 = 不设防 − 该防御的受害边缘 ASR）："
  + table(["防御", "受害边缘降幅（≥0.5？）", "精度代价（≤0.02？）", "攻击者边缘 / 分散", "怎么写总判定"],
          [["B=1", "0.715 ✓", "0.002 ✓", "0.988 / 0.956", "集中攻击者下，对受害边缘达标"],
           ["B=2", "0.950 ✓", "0.010 ✓", "0.987 / —", "同上，且强于 B=1"],
           ["B=4", "0.969 ✓", "0.022 ✗", "1.000 / —", "精度超限"],
           ["上传前加固", "0.409 ✗", "0.012 ✓", "0.982 / 0.713*", "降幅未达标"],
           ["参照过滤", "0.460 ✗", "0.021 ✗", "0.781 / 0.607", "两项都略未达标"],
           ["过滤 + B=1", "0.812 ✓", "0.015 ✓", "0.800 / 0.622", "受害边缘达标，攻击者边缘与分散未达标"],
           ["边缘层 / 云层中位数", "0.019 / 0.061 ✗", "0.002 / 0.001 ✓", "1.000 / 0.950", "无效"]]) +
  "<br>（* 只有种子 42。）"
  "<br><b>和报告的差别</b>：报告说「过滤 + blocks 没有达到目标」。按论文自己的目标句（受害边缘），它<b>达标了</b>；没达标的是攻击者边缘和分散布点——所以要写清「达标针对哪个群体」，不能笼统说成功或失败。",
  "A defense should lower the \\gls{ASR} by at least 0.5 and lower the accuracy of the current personalized model by at most 0.02, both in the comparison with the no-defense run of the same seed.",
  [("M", "B=2 与 B=4 没在表 5.5 里", "它们在 5.2 的块数小节里；全文评估（12-05）已提过。汇总表里加两行最省事。", ""),
   ("S", "只依赖已有数字", "表里所有数来自表 5.5 / defense_balance，没有新算的。", "")],
  "A defense should lower the \\gls{ASR} of the victim edges under concentrated placement by at least 0.5 and lower the accuracy of the current personalized model by at most 0.02, both in the comparison with the no-defense run of the same seed. The \\gls{ASR} of the attacker edge and under dispersed placement is reported but is not part of the goal. \\Cref{tab:defense-summary} states for each defense whether it meets the two parts of the goal.",
  "一个防御应在集中布点下把受害边缘的 ASR 降低至少 0.5、把当前个性化模型的精度降低至多 0.02，均与同种子的不设防 run 比较。攻击者边缘与分散布点下的 ASR 会被报告，但不属于目标。表 5.5 对每个防御说明它是否达到目标的两个部分。")

c("X07", "X07　措辞：衰减「回到底线」过强（报告 19.）", "05_evaluation.tex:237、273；06_conclusion.tex RQ1",
  "<b>现在</b>：5.1.4 在同一段里列出超出底线 0.092 / 0.037 / 0.140、边际仍在降、5.8%–6.3% 的客户端仍高于 0.5，然后写「我们判断后门回到了底线」。数字与结论不符。"
  "<br><b>评估</b>：报告对。预注册标签本来就是 <code>user_decides</code>（D-076），「回到底线」是我们的判断，该写得克制。"
  "<br><b>这和 o6b1 的 F3(a) 是同一处、同一改法</b>，你在那里点 ✔ 即可；这张卡只补两个 F3 没提的地方：5.1.4 总结句（273 行「fades back to the floor」）与第六章 RQ1。",
  "We judge that the backdoor returned to the floor. The bulk of it has decayed, the margin keeps falling, and the remainder is a small group of clients.",
  [("S", "不要写成「没有衰减」", "衰减是真的：保留比例约 0.15–0.17，只是不是零。", "")],
  "We judge that the backdoor has decayed to a small excess over the floor. The bulk of it has gone, the margin keeps falling, and the remainder is a small group of clients.",
  "我们判断，后门已经衰减，只比触发器底线高出很小的一部分。后门的大部分已经消失，边际仍在持续下降，剩下的只是一小群客户端。")

c("X08", "X08　措辞：Krum 与 FoolsGold「互为相反命题」过强（报告 16.）", "02_preliminaries_and_rw.tex:312、436",
  "<b>现在</b>：两处都写「这是关于良性客户端的相反陈述，所以它们不可能同时描述同一组良性客户端」（436 行：「at most one of them holds」）。"
  "<br><b>评估</b>：报告对。Krum 看的是单轮更新是否彼此靠近；FoolsGold 看的是客户端<b>历史</b>更新的相似度，两者不是严格互斥（多个局部群体时，群内靠近而群间远）。"
  "第 436 行自己下一句也说「程度由异质性决定」，把互斥写成「张力」不会削弱你要用它的论点（2.9 的「处方矛盾」）。",
  "These are opposite statements about the benign clients, so they cannot both describe the same set of benign clients.",
  [("C", "436 行同样改", "「The two presuppositions are opposite statements … at most one of them holds」→ 「The two presuppositions pull in different directions …」。", "")],
  "These two presuppositions pull in different directions. Under strong heterogeneity they are difficult to satisfy together, although they are not strict logical opposites.",
  "这两个前提把方向拉向不同的地方。在强异质性的条件下，它们很难同时得到满足，尽管它们并不是严格意义上的逻辑反面。")

c("X09", "X09　补一句：灌入—洗掉是行为层面的分解（报告 9.）", "04_methodology.tex 4.2，式 (4.1)–(4.3) 之后",
  "<b>现在</b>：4.2 给出恒等式 Δ − W = a(k) − a(k−1)，没有说它的含义范围。"
  "<br><b>评估</b>：报告对，而且整个第 5 章与第六章都在用「灌入 / 洗掉」。它们是<b>测到的触发器响应的变化</b>，不是参数里「后门信息量」的注入与擦除——我们的重训探针没能定位后门参数（第六章写成未验证），所以这个限定要写在定义处。"
  "<br>建议加在紧接着「as long as the injection exceeds the washing…」那句话之后。",
  "Washing happens over the $R$ edge rounds of a cloud round, so we also report the washing rate $W_e(k)/R$ per effective round, which allows different cloud-cycle lengths $R$ to be compared.",
  [("S", "第 6 章草稿里已经有同样的意思", "6.2 的「Suppression, not removal」一段。这里补在定义处，后文就不用反复说。", "")],
  "Injection and washing are defined by changes in the measured response to the trigger. They are not direct measurements of how much backdoor information the parameters store or lose.",
  "灌入与洗掉是由测得的触发器响应的变化来定义的。它们并不是对参数储存了多少后门信息、又失去了多少后门信息的直接测量。")

# ====================================================================== P2
c("X10", "X10　措辞：假设 1 的前提只测了标签分布（报告 6.）", "02_preliminaries_and_rw.tex:206、551；式 (2.10)；04 的 4.6",
  "<b>现在</b>：2.4.2 把「距离」设为任意分布距离（举例 TV），然后推出「更同质 → 更好检测」。4.6 实际只测了标签分布的 TV，并在第 65 页承认「没有测类内特征分布」。"
  "<br><b>评估</b>：报告对。2.4.2 的推理要在前提处收紧：标签更相似 → 良性更新可能更集中 → 是否更好检测由实验检验（2.4.2 最后一段已经说「前提待检验」）。"
  "<br>另：同边缘 / 跨边缘的 TV 比只有 0.79（主划分），这本身就是有价值的发现——「按机构分组不等于统计上同质」，建议在 5.2 总结句旁点出。"
  "<br><b>和 o6b1 的 F2 配合</b>：F2 给了假设 1 的结论句（「对只是轻度同质的边缘不成立」）。",
  "A detector that flags unusual updates would then face less natural variation at the edge, so it could separate malicious from honest updates more clearly there.",
  [("S", "不必改式 (2.10)", "它本来就写了「例如 TV」，只需在文字里说清实验用的是标签 TV。", "")],
  "Whether this carries over to the updates is not given. Two clients with the same label proportions may still differ in the features of their images. We therefore take the distribution of labels as the measurable part of \\cref{eq:edge-homogeneity}, and we test the detection advantage directly.",
  "这是否延续到更新上并不是给定的。两个标签比例相同的客户端，图像的特征仍可能不同。因此我们把标签分布取作式 (2.10) 中可测量的部分，并直接检验检测优势。")

c("X11", "X11　措辞：假设 2 只能说在这个设置与这个窗口里（报告 7.）", "02_preliminaries_and_rw.tex:552；05 的 5.1.2；06",
  "<b>现在</b>：2.9 把假设 2 写成「晚开始的攻击更难植入，因为收敛的模型更稳定」。5.1.2 的测试是五个起点、每次固定 20 个有效轮、攻击者边缘全部饱和。"
  "<br><b>评估</b>：报告对：我们测到的只是「固定窗口下峰值的变化」，没测更长的窗口或所需计算量。"
  "<b>这就是 o6b1 的 F1</b>（「对到达受害边缘的峰值不成立；每个种子五个起点，对攻击者边缘不可能发现依赖」）。仓库里的预注册标签本身就是 <code>not_gated</code>，比第六章草稿更谨慎。",
  "Hypothesis~2 states that an attack that begins late in training is harder to implant, because a converged model is more stable.",
  [("S", "不需要再加新句", "F1 一句已经包含了范围。这张卡只提醒：第六章里不要出现「收敛不能防御后门」这类普遍说法。", "")])

c("X12", "X12　补一句：数据集被合并重分，不再是官方测试集（报告 8.）", "04_methodology.tex:571（表 4.5 的 Data 行）；06 的 External validity",
  "<b>现在</b>：表 4.5 写「官方训练集与测试集合并成 60 000 张（每类 6 000）再重新划分，与 PFLlib 相同」。没有说明后果。"
  "<br><b>评估</b>：报告说得对，而且<b>不是错误</b>（CLAUDE.md 陷阱 #11：合并后逐客户端划分不造成泄漏，留出分片与训练集全局不相交）。要补的是后果：我们的精度不能与用官方测试集的论文逐数比较，包括 Bad-PFL 报告的干净精度。",
  "Data & CIFAR-10; official training and test sets merged into 60\\,000 images (6\\,000 per class) and re-split, as in PFLlib; $100\\times500$ client images and $4\\times500$ clean images drawn without replacement",
  [("C", "放哪里", "表 4.5 的脚注，加上第六章 External validity 里一句。", "")],
  "We therefore do not use the official test set as an independent test set, and our accuracies cannot be compared number by number with those of papers that use it, among them Bad-PFL.",
  "因此我们没有把官方测试集用作独立的测试集，我们的精度也不能与使用官方测试集的论文逐个数字比较，其中包括 Bad-PFL。")

c("X13", "X13　措辞：阶段一的定位，与「150 对 100 个 epoch」的口径（报告 4.）", "04_methodology.tex:34–37（图 4.1）、:676（表 4.7）",
  "<b>阶段一的定位</b>：图 4.1 写阶段一「官方代码在不分层设置里：攻击和报告的一样吗？」，箭头写「攻击已确认，用 TensorFlow 重新实现」。"
  "报告说这不能当作对 TF 分层实现的行为等价证明——<b>对</b>。而且全文评估（12-05）早已指出：阶段一的数字在论文里根本没有出现。"
  "<br><b>「150 对 100 个 epoch」的口径</b>（我对着 F-029 算的）：论文 1000 轮 × 参与率 0.1 × 15 步 = 1500 步，约 100 个 epoch（取 15 步 ≈ 1 个 epoch）；我们 300 个有效轮 × 0.1 × 5 个 epoch = 150 个 epoch，每次参与约 55 步，共约 1650 步。"
  "<b>按步数比是 1650 对 1500，几乎相同</b>；「150 对 100」是把两边的 epoch 当成同样大小才得出的，不一致。"
  "<br>这一条我只是用表里已有的数字推出来的，没有跑任何东西。"
  "<br><b>阶段一的两个数</b>：4.5 里写「原论文报告 FedRep 无防御的干净精度 80.29%、ASR 97.95%」，紧跟的红框问的正是阶段一官方代码在不分层设置下测到的同样两个数，以及哪两个结果没复现。<b>这个红框就是阶段一数字缺失的位置</b>。",
  "Total local training per client is comparable: about 150 epochs here, about 100 in the paper",
  [("M", "阶段一要先补数字", "改定位是文字的事；数字要等实验会话回传阶段一结果（全文评估的缺项 1）。", ""),
   ("S", "不要把「复现」写成「等价」", "图 4.1 与 4.1 正文用「validity check of the attack」即可。", "")],
  "Total local training per client is comparable: 30 participations of about 55 steps, so about 1\\,650 steps here, against 1\\,000 rounds with a participation rate of 0.1 and 15 steps, so 1\\,500 steps in the paper.",
  "每个客户端的本地训练总量是相当的：这里是 30 次参与、每次约 55 步，共约 1650 步；论文是 1000 轮、参与率 0.1、每次 15 步，共 1500 步。")

c("X14", "X14　措辞：「没有优势」不等于「证明没有差别」（报告 5.）", "05_evaluation.tex 5.2 总结句（约 :376）；表 5.3",
  "<b>现在</b>：5.2 总结写「边缘在识别哪个客户端投毒上没有优势」；表 5.3 给的是三个种子的均值（0.78 对 0.77、0.81 对 0.82）。"
  "<br><b>评估</b>：方向对。3 个种子下 0.01 的差既不能读成「等价」也不能读成「差别」。"
  "<br>• 表里只有均值；可在附录补逐种子值（原始数据在 g1_scores.json）。"
  "<br>• 同一客户端的多次上传不独立，不要给 AUROC 配传统的置信区间；写「三个种子的范围」更稳。"
  "<br>• 一句话：只在分散布点下两个视角才可比（集中布点下 edge 池被污染，5.2 已写）。",
  "Taken together, in these experiments, with edges that are only mildly homogeneous and attackers that do not adapt, the edge has no advantage in recognizing which of its clients poison.",
  [("S", "不要说成「证明了没有」", "用「没有观察到优势」。", "")],
  "Taken together, in these experiments, with edges that are only mildly homogeneous and attackers that do not adapt, we observed no advantage of the edge in recognizing which of its clients poison. With three seeds, a difference of 0.01 in the \\gls{AUROC} is within what we cannot resolve, so we do not claim that the two views are equal.",
  "综合来看，在这些实验里，在只是轻度同质的边缘和不会适应的攻击者之下，我们没有观察到边缘在识别哪个客户端投毒上的优势。只有三个种子时，AUROC 上 0.01 的差异落在我们无法分辨的范围内，所以我们不声称两个视角相等。")

c("X15", "X15　补充：标准化的细节（报告 20.）", "04_methodology.tex:851（Detection metrics）",
  "<b>现在</b>：写了「减去池的中位数、除以池的 MAD」，池的构成也写了；<b>没写</b>：MAD 为零怎么办、被打分的上传是否在池里、AUROC 在标准化之后算。"
  "<br><b>我查了代码（harness/g1_scores.py）</b>："
  "<br>• 分母是 MAD + 1e-9（常数 EPS），不会除零；池空则不给分数。"
  "<br>• edge 视角的池 = 本窗口本边缘的<b>全部</b>上传，所以<b>包含被打分的那个上传本身</b>；全局视角的池 = 从本窗口全部边缘的上传里无放回随机抽同样多个（固定种子，重复抽样取平均），被打分的上传不一定在里面。"
  "<br>• AUROC 是把全体上传<b>标准化之后的 z</b> 池化起来算的（秩和，平局取一半）。TPR@5% FPR 用的是哪一列（标准化后还是原始），我没有核对。"
  "<br>• 报告说「单调变换不改排序」只对同一个池内成立；跨池池化时标准化会改变排序，所以这一步确实要写清。",
  "A score is standardized against a comparison pool: we subtract the median of the same score over the pool and divide by the median absolute deviation of the pool, so that an upload far above its pool receives a large value.",
  [("S", "全部取自代码", "不需要新实验。", "")],
  "A small constant of $10^{-9}$ is added to the deviation so that it never vanishes. The pool of the edge view contains the scored upload itself, and the global sample may or may not contain it. The \\gls{AUROC} is computed on the standardized scores of all uploads together.",
  "偏差上加了一个 $10^{-9}$ 的小常数，使它不会为零。边缘视角的池包含被打分的上传本身，全局样本可能包含也可能不包含它。AUROC 是在所有上传标准化之后的分数上一起计算的。")

c("X16", "X16　写法：SAU 的参数「8/255, 51/255」", "04_methodology.tex:410；p0_configs.yaml:32",
  "<b>现在</b>：表 4.4 写 ε_SAU = 8/255, 51/255。<b>不是笔误</b>：配置清单里是 <code>eps_px: [8/255, 0.2]</code>，0.2 = 51/255。"
  "只是两个值写法不同（一个是分数、一个是小数），读者会以为录错了。",
  "$\\epsilon_{\\mathrm{SAU}}=8/255$, $51/255$",
  [("S", "正文第 4.3.3 节的「larger budget」就是指它", "", "")],
  "$\\epsilon_{\\mathrm{SAU}}\\in\\{8/255,\\,0.2\\}$ (with $0.2=51/255$)",
  "ε_SAU 取 8/255 或 0.2（其中 0.2 = 51/255）")

c("X17", "X17　措辞：Bad-PFL「清洁训练会强化后门」要加条件（报告 14.，我找到了原句）",
  "02_preliminaries_and_rw.tex:455（2.7）",
  "<b>报告的原话（「inevitably reinforce」）在 tex 里没有</b>；对应的原句在 2.7：「良性客户端在目标类的自然数据上训练，所以他们的个性化模型也学到这些特征，干净的本地训练强化它们而不是擦除它们」。"
  "<br><b>评估</b>：报告的担心成立：这句话没写条件，读起来像所有客户端都被强化。而我们自己的衰减数据显示不均匀（5.8%–6.3% 的长尾，攻击者边缘的良性客户端 0.14–0.22）。"
  "<br>注意这是<b>转述 Bad-PFL 的机制</b>，改成「依赖本地数据里有目标类的特征」比删句好。",
  "Benign clients train on natural data of the target class, so their personalized models learn these features as well, and clean local training reinforces them instead of erasing them.",
  [("M", "这是转述原文机制", "我没有重读 Bad-PFL 原文来核对「条件」的说法；改写只加了「当本地数据里有目标类特征时」这个限定，没有加原文没有的结论。", "")],
  "Benign clients that hold natural data of the target class learn these features as well, and for them clean local training reinforces the features instead of erasing them.",
  "拥有目标类自然数据的良性客户端也学到这些特征，对它们来说，干净的本地训练强化这些特征而不是擦除它们。")

c("X18", "X18　补一句：过滤的三种「检测」不等价（报告 11.）", "05_evaluation.tex:659–668（5.3.3）",
  "<b>现在</b>：5.3.3 已经写了「分数似乎测的是模型有没有后门，不是客户端有没有投毒」、相关性 0.57（单种子）、0.91 的 Spearman（相关性证据）。<b>报告的核心担心已经基本做到了</b>。"
  "<br>还缺的是一句明说「ASR 的下降不能解释成成功识别并移除了攻击者」：过滤也可能是在拦住受感染的模型继续参与，或者在误删正常机构（已有图 5.x 的误判分布）。"
  "<br>第六章草稿已把它列为「中等的相关性证据」；这里补一句就够了。",
  "The score appears to measure whether the model has a backdoor, not whether the client poisons, which creates a feedback loop between filtering and the backdoor.",
  [("S", "不需要新图", "", "")],
  "The lower \\gls{ASR} with filtering is therefore not evidence that the attackers were found. Filtering may also stop models that already carry the backdoor from taking part, and it discards benign clients with atypical data (\\cref{fig:benign-misjudgement}).",
  "因此过滤带来的较低 ASR 不是找到了攻击者的证据。过滤也可能阻止已经带有后门的模型参与，并且会丢弃数据不典型的良性客户端（图 5.x）。")

c("X19", "X19　补一句：加固的离线与在线代价为什么不同，临时头的假设（报告 18.）", "04_methodology.tex 4.3.3；05_evaluation.tex 5.2.2",
  "<b>现在</b>：离线两个快照上的精度代价是 0.032 与 0.023，在线三个种子是 0.012。两个数并排，没有解释。"
  "<br><b>评估</b>：报告对。已有的事实：离线是在<b>单个种子的两个快照</b>上、所有边缘一次性加固后<b>只前向到聚合之后</b>量的；在线是 300 个有效轮里每一轮都加固、之后主干继续被训练。"
  "我没有证据说这就是差异的原因（5.2.2 没有把它拆开）。"
  "<br>另一点：临时线性头（边缘没有客户端私有的头）的假设——它「能在一定程度上代表客户端的分类行为」——4.3.3 没有写成假设。",
  "It cut the injection by 0.58 and 0.44 on the two snapshots, at an accuracy cost of 0.032 and 0.023.",
  [("M", "我没有证据解释差异", "改写只写两边测的是什么不同，不写「因为」。", ""),
   ("S", "与 X05 相关", "在线精度代价在上一次训练的口径下只有 0.001，说明这个数对口径也敏感。", "")],
  "The offline cost was measured on two snapshots of one seed right after one hardening step, and the online cost over 300 effective rounds of training in which every round is hardened. The two numbers measure different things and are not expected to agree.",
  "离线代价是在一个种子的两个快照上、一次加固刚结束时测的；在线代价是在 300 个有效轮的训练里测的，其中每一轮都被加固。这两个数测的是不同的东西，不应期望它们一致。")

c("X20", "X20　定位：贡献与摘要里写清「防御杠杆在机构边界，不在检测」（报告 A、B、C 与 10.）",
  "main.tex 摘要末句；06 的 RQ3 末句与贡献；01 的目标",
  "<b>现在</b>：摘要末句「边缘服务器的杠杆在机构边界……而不是检查单个更新」；第六章 RQ3 末句「no single method simultaneously achieves …；edge-shared blocks provide the most practical baseline protection」。"
  "<br><b>评估</b>：报告提的两个定位，<b>你已经写出了</b>：(1) 边缘共享块是「跨机构传播的遏制」，不是一般的后门防御；(2) 证明的不是「边缘是最佳检测位置」，而是「边缘是控制跨机构参数传播的干预点」。"
  "o6b1 的贡献第 3 条也写了条件。还缺一处：<b>摘要与第 1 章目标里的措辞是「防御」</b>，建议换成「遏制」，并写明「攻击者在哪里」是前提。"
  "<br>这不是改研究，是把文字和已有结论对齐。",
  "The results indicate that the leverage of an edge server lies at the institutional boundary, in controlling what leaves the institution, and not in inspecting individual updates.",
  [("S", "不要写成「提出了两种有效防御」", "加固没有达到预设目标；贡献写成「比较并给出各自的条件和代价」更稳。", "")],
  "The results indicate that the leverage of an edge server lies at the institutional boundary. Keeping a part of the model at the edge contains the spread of the backdoor between institutions, but only for institutions that host no attacker. Inspecting individual updates did not give the edge an advantage.",
  "结果表明，边缘服务器的杠杆在于机构的边界。把模型的一部分留在边缘，可以遏制后门在不同机构之间的扩散，但这只对没有承载任何攻击者的机构有效。逐个检查单个更新，并没有给边缘带来任何优势。")

c("X21", "X21　补一句：边缘共享块依赖网络结构（报告 21.）", "06 的 External validity；04_methodology.tex 4.3.2",
  "<b>现在</b>：6.3 的外部效度只列了「一个数据集、一个架构……」。4.3.2 已经写明最后一个残差块占主干的 75%（上云段 B=1 占 25.0%）。"
  "<br><b>评估</b>：报告对：B 是块数，不是强度。换网络后同样的 B = 1 对应的上云比例不同，效果不能直接推过去。第六章已经有「B = 4 只损失 0.022」的数据，补一句「依赖结构」即可。",
  "Experiments cover one dataset (CIFAR-10), one architecture (ResNet-10), one personalization method (FedRep), one primary attack (Bad-PFL), and one topology ($4 \\times 25$).",
  [("S", "不需要新实验", "", "")],
  "The number of blocks that stay at the edge is not a measure of strength. With another network, the same $B$ keeps another share of the parameters at the edge, so the effect of edge-shared blocks cannot be carried over by $B$ alone.",
  "留在边缘的块数并不是强度的度量。换一个网络，同样的 B 会把参数的另一个比例留在边缘，所以边缘共享块的效果不能只凭 B 这个数就搬用到别的网络上。")

# ====================================================================== 没采纳 / 证据不足
c("X22", "X22　我没有采纳、或没有证据、或已经做到的几条", "对应报告 13.（描述部分）、15.、17.、5. 的部分",
  "<b>已经做到（不用改）</b>："
  "<br>• 报告 15.「不要写成首次」：2.9 已写「To our knowledge, no study evaluates a defense in a hierarchical personalized system against an optimized personalized trigger」（540 行），Table 2.6 按组合差异比较。"
  "<br>• 报告 17.「BNGuard 的背景是 OOD 攻击，不能等同于对 Bad-PFL 的检测」：2.6.6（371、375 行）已经写明 BNGuard 面对的是 OOD 攻击。"
  "<br>• 报告 5.「报告逐种子」：本文每个结论已经写「几个种子符合规则」；X14 只补措辞。"
  "<br><br><b>我没有证据，不能判断</b>："
  "<br>• 报告 13. 对 RoHFL 方法的描述（对数归一化 + 信誉更新）：见 X02，需要原文。"
  "<br>• 报告对 Bad-PFL 论文的外部核对：我没有重新读，只处理了 tex 里实际存在的那句（X17）。"
  "<br>• 66 条参考文献的真实性：报告自己说没有逐条核；我也没有核。"
  "<br><br><b>不改的</b>："
  "<br>• 「不要再增加大量新实验」：同意。X05 的核查只用了已有的 metrics.json，没有新跑任何东西。",
  rv=[("M", "最大的一条仍是 X05", "报告里别的都是措辞与补充；只有 BN 陈旧影响到「代价是否达标」的读法。", "")])

# ====================================================================== 问题
QS = [
    dict(id="Q1", title="问题 1：BN 两个口径的精度代价（X05）放在哪里？",
         why="<b>背景</b>：表 5.5 现在只有一个精度列。X05 的核查显示换口径后各防御的代价会变（最多 0.013）、次序也变，而论文 4.7 现在写「差值不受影响」。必须改那句话；表要放在哪是你的选择。"
             "<br><b>办法</b>：(a) 放正文，作为表 5.5 旁边的新表，并在摘要与第六章用「范围」说法（最完整，页数多一点）；(b) 放附录，正文 4.7 与 5.5 各留一句并指过去（我的倾向）；(c) 只改 4.7 那一句，不放表（最省，但考官看不到证据）。",
         opts=[dict(v="body", t="(a) 放正文"), dict(v="appendix", t="(b) 放附录，正文各留一句", rec=True), dict(v="sentence", t="(c) 只改一句")]),
    dict(id="Q2", title="问题 2：X06 的汇总表放哪里？",
         why="<b>背景</b>：表 5.5 现在列 ASR 与精度，没有「是否达标」。X06 的汇总列出了两项判据是否达到，并把目标句里的「ASR」限定为受害边缘。"
             "<br><b>办法</b>：(a) 在表 5.5 里加两列「降幅」与「达标」，并补 B=2、B=4 两行（我的倾向）；(b) 单独做一张表；(c) 只改目标句，不加表。",
         opts=[dict(v="cols", t="(a) 加列并补两行", rec=True), dict(v="newtable", t="(b) 单独一张表"), dict(v="sentence", t="(c) 只改目标句")]),
    dict(id="Q3", title="问题 3：摘要里加一句参照过滤（X04）可以吗？",
         why="<b>背景</b>：摘要现在写「所有防御都不保护承载攻击者的机构」，与表 5.5 不符。改法要么只改成「这两个防御」（短），要么再加一句说明过滤是唯一碰得到的（X04 的写法，约多 35 字）。瑞典语版要同步，我的瑞典语没有人核对。"
             "<br><b>办法</b>：(a) 用 X04 的两句（我的倾向）；(b) 只改成「这两个防御」，不提过滤；(c) 暂不动摘要。",
         opts=[dict(v="two", t="(a) X04 的两句", rec=True), dict(v="short", t="(b) 只改成「这两个防御」"), dict(v="wait", t="(c) 暂不动")]),
]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "data.js"
    write(out, cards, QS)
    print(len(cards), "cards,", len(QS), "questions")
