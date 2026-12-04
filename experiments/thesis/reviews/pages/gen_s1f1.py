"""第 1 章落实稿（块号 s1f1）：写进 tex 的最终文字 + 与审议稿不同之处。复用 gen_s1a1.py 的字符串。"""
import sys, os, runpy, tempfile
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
here = os.path.dirname(os.path.abspath(__file__))
_argv = sys.argv; sys.argv = [_argv[0], tempfile.mktemp(suffix=".js")]
g = runpy.run_path(os.path.join(here, "gen_s1a1.py"))
sys.argv = _argv
cards = []
def c(id, name, src, zh, en, rv=None, nolint=False):
    d = card(id, name, src, zh, en, rv or [])
    if nolint: d["nolint"] = True
    cards.append(d)

c("A", "怎么看这一页（先看这一条）", "第 1 章落实稿（块号 s1f1）：已写进 01_introduction.tex 的最终文字",
 "第 1 章已写进 <code>01_introduction.tex</code>，编译 0 错误；未定义引用 4 → 3（<code>sec:ethics</code> 现已定义，剩 <code>app:inconclusive</code>、<code>app:retraining</code>、<code>sec:adaptive</code>）；主题测试 46 通过。\n下面每张卡是写进论文的<b>最终文字</b>（英文取自编译后的 PDF，中文是逐句全译），并标出<b>与你审过的稿不同的地方</b>。<b>不同处一共 5 处</b>：F2（加了你给的例子）、F3（填了日期）、F4（红框）、F6（删了两处占位）、F7（你给的声明，英文是我译的）。其余各卡与审议稿逐字相同，我不再逐句列出，但仍把完整文字放在卡里。\n每张卡点 ✔ / ✎ / ✘。",
 "", [("M", "两个顺带的改动", "(1) 删掉了模板留下的占位引用（<code>\\cite{ioannidis_coherent_1991}</code>）与孤零零的 <code>\\gls{IoT}</code>；(2) 在 <code>main.bib</code> 加了 Gupta 等的条目，条目内容<b>全部来自你在 1.1c 卡里给的信息，我没有读过那篇论文</b>，bib 里已写注释。", ""),
  ("M", "缩写首次展开的位置变了", "因为全书的缩写表在第 1 章第一次用到时展开，FL、PFL、IoT、GDPR、CCPA 现在在 1.1 展开，第 2 章里同一缩写只写简称。第 2 章里原来写全称的句子没有动，编译后我核对过没有「全称 (简称)」重复出现在第 2 章（目录里的小节标题除外）。", "")])

I_EN = g["I_EN"]; I_ZH = g["I_ZH"]
c("F1", "章首导读 + 1.1 ¶1、¶2、¶4", "与审议稿逐字相同（1.1 的 ¶1、¶2、¶4 与导读）",
  I_ZH + "\n" + g["P11a_ZH"] + "\n" + g["P11b_ZH"] + "\n" + g["P11d_ZH"],
  I_EN + "\n" + g["P11a_EN"] + "\n" + g["P11b_EN"] + "\n" + g["P11d_EN"])

P11c_EN = g["P11c_EN"].replace(" [AUTHOR: one real example of such a system, with a reference.]", " One example is the hierarchical architecture that Gupta et al. [gupta2021hierarchical] propose for anomaly detection with digital twins in smart healthcare.")
P11c_ZH = g["P11c_ZH"].replace("【作者：这类系统的一个真实例子，附引用。】", "一个例子是 Gupta 等 [gupta2021hierarchical] 提出的、用于智慧医疗中数字孪生异常检测的分层架构。")
c("F2", "1.1 ¶3：机构式场景（<b>与审议稿不同：加了你给的例子</b>）", "你在 1.1c 卡里给了 Gupta 等 2021（IEEE CIC，pp. 16–25）", P11c_ZH, P11c_EN,
  [("C", "我只用了题目层面的描述", "你写的是「跨医院集团的生理体征异常检测与数字孪生健康监测系统」。我没有读过那篇论文，所以正文只写了它的题目能支撑的话：<b>分层架构、智慧医疗、数字孪生、异常检测</b>。「跨医院集团」「生理体征」我没写进去。你若读过全文，认为可以更具体，请在这张卡上写。", ""),
   ("M", "这个例子是分层联邦学习，不是个性化联邦学习", "正文这一句只说它是分层架构，没有说它是三层<b>个性化</b>系统，这与上一句「三层结构 … 称为分层联邦学习」相符。", "")])

P12_EN = g["P12_EN"].replace(" [AUTHOR: date of the search.]", "").replace("In our literature search, we found", "In our literature search in December 2026, we found")
P12_ZH = g["P12_ZH"].replace("【作者：检索日期。】", "").replace("在我们的文献检索中，没有找到", "在我们 2026 年 12 月的文献检索中，没有找到")
c("F3", "1.2 问题陈述（<b>与审议稿不同：填了日期</b>）", "你写的是「填2026年12月」", P12_ZH, P12_EN,
  [("M", "只填了月份", "你只给了「2026 年 12 月」，没说检索了哪些库。我没有编造；正文里只有日期，没有库名。要不要补库名（如 IEEE Xplore、arXiv、Google Scholar），请你在卡上写。", "")])

P13_EN = g["P13_EN"].replace(" [AUTHOR: intended beneficiaries, and any partner organization.]", "\n[Red box in the PDF: Author input needed: Intended beneficiaries and partner organization, if any.]")
P13_ZH = g["P13_ZH"].replace("【作者：预期的受益方，以及有无合作机构。】", "\n[PDF 里的红框：需要作者输入：预期的受益方与合作机构（如有）。]")
c("F4", "1.3 目的与目标（<b>与审议稿不同：目的句后留了红框</b>）", "你在 1.3 卡上点了 ✔ 但没有改方括号一句；按你选的 Q1 (a) 写进去并加红框", P13_ZH, P13_EN,
  [("C", "红框怎么处理", "你的 ✔ 可能表示「这样就行」，也可能只是通过了段落。红框在 PDF 里是红色的「需要作者输入」。三个办法：留着（我最后交稿前提醒你）；你告诉我受益方 / 合作机构，我换成正文；或你说「不需要」，我删红框，目的句单独成立。", "")])

c("F5", "1.4 研究问题、1.5 研究方法与范围", "与审议稿逐字相同", g["P14_ZH"] + "\n" + g["P15_ZH"], g["P14_EN"] + "\n" + g["P15_EN"], nolint=True)

P16_EN = ("Ethics. This thesis describes how a published attack spreads in a system. It does not propose a new attack and does not release attack code. Two findings could help an attacker. The batch-normalization statistics that clients upload can in principle be forged, and keeping a part of the model at the edge may invite attacks that aim at that part. Neither needs new attack code, and both guide the design of defenses, so we report them. A second concern is fairness. A defense that filters out clients with unusual data excludes honest institutions from training (Section 5.3), and the defenses that we favor do not exclude any participant.\n"
"Sustainability. Training neural networks costs energy. Keeping a part of the model at the edge reduces the traffic to the cloud and adds no computation, whereas hardening the uploads before they are sent adds a large amount of computation at the edge (Section 5.3).")
P16_ZH = ("伦理。本文描述一种已发表的攻击如何在系统中扩散。它没有提出新的攻击，也没有发布攻击代码。有两个发现可能帮到攻击者。客户端上传的批归一化统计量原则上可以被伪造，而把模型的一部分留在边缘，可能招来针对该部分的攻击。两者都不需要新的攻击代码，而且都指导防御的设计，所以我们报告它们。第二个关切是公平。过滤掉数据特殊的客户端的防御，会把诚实的机构排除在训练之外（5.3 节），而我们倾向的防御不排除任何参与方。\n"
"可持续性。训练神经网络要耗费能源。把模型的一部分留在边缘，会减少到云的流量并且不增加计算，而在上传前对上传物做加固，则会在边缘增加大量计算（5.3 节）。")
c("F6", "1.6 伦理与可持续性（<b>与审议稿不同：删了两处占位</b>）", "你写的是「去掉吧」，指伦理立场那句与 GPU 小时那句", P16_ZH, P16_EN,
  [("M", "删除之后伦理一节没有立场句", "审议稿里留给你写的立场句已删，现在伦理一段以「我们倾向的防御不排除任何参与方」结尾。这与第 6 章 6.4 的措辞一致。", ""),
   ("M", "GPU 小时不再出现在第 1 章", "第 6 章 6.4 也没有给总数，所以全书没有 GPU 小时的总数。若评阅人要，之后再补。", "")])

F7_EN = ("During the writing of this thesis, a conversational generative AI tool was used for suggestions on the outline and the structure of paragraphs, for fact-checking against the repository and the original papers, and for building the experimental code base.")
F7_ZH = ("在本论文的写作过程中，使用了一个对话式生成式 AI 工具，用于提出提纲与段落结构的建议、对照代码库与原论文做事实核对，以及构建实验代码库。")
c("F7", "1.7 生成式 AI 的使用（<b>你给的声明，英文是我译的</b>）", "你在 1.7 卡上给的中文：「对话式 AI 工具参与了：提纲与段落结构的建议、对照仓库与原文的事实核对，实验代码库的构建。」", F7_ZH, F7_EN,
  [("M", "英文是我译的，不是你写的", "这一节的内容是你给的三项，我只做了翻译和连接，没有加任何一项。你若想用自己的英文，直接在卡上写，我换。", ""),
   ("C", "<b>你给的清单与实际参与的环节有出入，请你自己判断</b>", "实际上，对话式 AI 在本论文里还做了你清单里没有的两件事：(1) 起草了多处英文段落与改写建议（本章的英文初稿、第 2 章多节的英文），你审过后落实；(2) 制作审读页面并写了逐句中文译文。这是你的声明，写什么由你定；我只是说明事实，让你知道清单是不是你想表达的完整范围。", "")], nolint=True)

c("F8", "1.8 论文结构", "与审议稿逐字相同", g["P18_ZH"], g["P18_EN"], nolint=True)

QS = [dict(id="Q1", title="问题 1：1.3 的红框怎么处理？",
  why="<b>背景</b>：见 F4。<b>三个办法</b>：(a) 先留着，交稿前你再定（我倾向：现在不阻塞）；(b) 我这就换成你给的受益方 / 合作机构；(c) 删红框，目的句单独成立。",
  opts=[dict(v="keep", t="(a) 先留着", rec=True), dict(v="fill", t="(b) 我在卡上写内容"), dict(v="drop", t="(c) 删红框")])]
write(sys.argv[1] if len(sys.argv) > 1 else "data.js", cards, QS)
print(len(cards))
