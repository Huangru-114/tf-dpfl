"""第 1 章文字审议稿（块号 s1a1）。英文 = 拟写进 tex 的正文，中文 = 逐句全译。
同时把英文稿写到 drafts/ch1-draft.md。"""
import sys, os
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
cards = []
EN = {}
# 1.4：RQ1./RQ2./RQ3. 编号被当成句子，英文句数虚高；1.8：中文本来比英文紧凑（0.26），译文是完整的
NOLINT = {"1.4", "1.8"}
def c(id, name, src, zh, en, rv=None):
    cards.append(card(id, name, src, zh, en, rv or [])); EN[id] = (name, en)
    if id in NOLINT: cards[-1]["nolint"] = True

c("A", "怎么看这一页（先看这一条）", "第 1 章 文字审议稿（块号 s1a1）；结构依据 o1a2（提纲第 2 版，你还没点）与你上传的四篇第 1 章",
 "这是<b>第 1 章的英文正文拟稿</b>，不是提纲。每张卡是一段（或一小节）：左边中文是右边英文的<b>逐句全译</b>，再下面是审稿意见。我<b>没有改 tex</b>，你审过才写进去。\n<b>我按提纲第 2 版的默认写法写</b>，因为你上一轮没点：① 不单列「贡献」，只在 1.3 末尾一句；② 全书 6 章（1.8 按 6 章写）；③ 研究方法与范围合成 1.5；④ 伦理与可持续合成 1.6，不写 SDG；⑤ 第 1 章<b>不放任何实验数字</b>，与四篇一致。若你对这几条另有意见，在对应卡上批，我改。\n<b>三处必须你写、我只给草稿</b>（卡里用<b>【作者】</b>标出，写进 tex 时我加红框，和 5.1 的做法一样）：1.1 第三段的真实场景例子；1.3 的受益方；1.6 的伦理立场。<b>1.7 生成式 AI 声明我一个字都不写</b>。\n写法依据：四篇第 1 章（段落短、句子短、背景从大到小、条目式目标、逐章一两句）加 STYLE.md 的句式规则（无分号、不用 every / so that / that is、缩写首次展开、不用 federation / arm、自称 we 与 this thesis）。\n每张卡点 ✔ / ✎ / ✘。末尾 3 个问题。",
 "", [("M", "引用的论文只有我在第 2 章里已核过的那几篇", "第 1 章只引 GDPR、CCPA、McMahan、Liu 等（HierFAVG）、Gu 等（BadNets）、Qin 等、Fan 等（Bad-PFL）、Kairouz 等。其中 Qin 等与 Fan 等的描述已在 2.8 对原文核过；Kairouz 等我只见到摘要级要点（2.7 页面里你已选 abstract 写法），所以第 1 章只引它的一句一般性说法。", ""),
  ("M", "字数与句式", "全章约 1300 英文词，约 3.5 页（四篇第 1 章为 4–6 页，含图）。没有分号、没有公式、没有数字结果。", "")])

I_EN = ("This chapter introduces the problem that this thesis addresses. Section 1.1 gives the background, and Section 1.2 states the problem. Section 1.3 gives the purpose and the goals, and Section 1.4 states the research questions. Section 1.5 describes the research method and the limits of the study. Section 1.6 discusses ethics and sustainability, and Section 1.7 reports the use of generative AI. Section 1.8 outlines the rest of the thesis.")
I_ZH = ("本章介绍本文要解决的问题。1.1 节给出背景，1.2 节陈述问题。1.3 节给出目的与目标，1.4 节提出研究问题。1.5 节说明研究方法与研究的边界。1.6 节讨论伦理与可持续性，1.7 节报告生成式人工智能的使用情况。1.8 节概述全文其余部分。")
c("I", "章首导读", "四篇里两篇有章首导读（LLM-网络安全、Hugo）；其余直接进 1.1", I_ZH, I_EN,
  [("C", "这一段可有可无", "四篇里有两篇没有。我加了它是因为你的第 2、4 章都有章首导读，保持一致；若你想让第 1 章直接从 1.1 开始，删掉即可。", "")])

P11a_EN = ("Many valuable datasets cannot be collected on one server. They sit on phones, Internet of Things (IoT) devices, and the systems of hospitals and banks, and they hold sensitive information. Data protection laws, such as the General Data Protection Regulation (GDPR) of the European Union and the California Consumer Privacy Act (CCPA), restrict how such data may be moved and used [GDPR2016, CCPA2018]. Uploading raw data over wide-area networks is also costly, and many organizations cannot hand their data to a third party. Federated learning (FL) addresses these obstacles [mcmahan2017communication]. Each participant trains a model on its own data and shares only model updates, so the raw data never leave the participant.")
P11a_ZH = ("许多有价值的数据集无法集中到一台服务器上。它们存在于手机、物联网（IoT）设备以及医院和银行的系统中，并含有敏感信息。数据保护法律，例如欧盟的《通用数据保护条例》（GDPR）和《加州消费者隐私法》（CCPA），限制这类数据的转移与使用 [GDPR2016, CCPA2018]。通过广域网上传原始数据成本也很高，而且许多机构不能把数据交给第三方。联邦学习（FL）解决了这些障碍 [mcmahan2017communication]。每个参与方在自己的数据上训练模型，只共享模型更新，因此原始数据从不离开参与方。")
c("1.1a", "1.1 背景与动机 ¶1：联邦学习的动机", "现 2.1 开头的动机三段压缩后挪到这里（你在 o2a1 Q2 选的做法）", P11a_ZH, P11a_EN,
  [("M", "物联网与法规引用", "你 12-04 选了「物联网叙事挪到 1.1」，所以 IoT 在这里出现；GDPR 与 CCPA 的两条 bib 文号 / 卷号还欠你对官方文本（交接「仍欠作者的」）。", ""),
   ("S", "与 2.1 的关系", "2.1 开头现在有同样的三个障碍（法规、带宽、数据主权）。按「第 1 章给结论、第 2 章展开」，2.1 保留展开版，第 1 章是压缩版；写 tex 时我检查两处不会逐字重复。", "")])

P11b_EN = ("The data of different participants are rarely drawn from the same distribution. A single global model then fits no participant well, and the participants with unusual data suffer most [kairouz2021advances]. Personalized federated learning (PFL) responds to this by letting each participant keep a part of the model private and adapt it to its own data (Section 2.3).")
P11b_ZH = ("不同参与方的数据很少来自同一分布。这时单一的全局模型对任何参与方都拟合得不好，数据特殊的参与方受害最大 [kairouz2021advances]。个性化联邦学习（PFL）的回应是让每个参与方保留模型的一部分为私有，并按自己的数据调整它（2.3 节）。")
c("1.1b", "1.1 ¶2：异质性与个性化", "只写结论，不讲三类个性化；→ 2.2、2.3", P11b_ZH, P11b_EN,
  [("M", "Kairouz 等只见过摘要级要点", "「全局模型对任何参与方都拟合不好、数据特殊者受害最大」是该综述的一般性说法，我没有读正文。若你认为这句不用引更稳，删掉引用即可；2.2 里你已审过同类句子。", "")])

P11c_EN = ("In many settings the participants are grouped. A hospital network, a regional authority, or a company may manage many devices or departments, aggregate their updates locally, and only then take part in training across institutions. This gives a three-tier structure of clients, edge servers, and a cloud server, known as hierarchical federated learning [liu2020client]. The cloud sees only the aggregated model of each institution and never the individual clients inside it. The boundary between institutions is therefore also a boundary of visibility. [AUTHOR: one real example of such a system, with a reference.]")
P11c_ZH = ("在许多场景里，参与方是成组的。一个医院网络、一个区域机构或一家公司可能管理着许多设备或科室，先在本地聚合它们的更新，然后才参与跨机构的训练。这就形成了由客户端、边缘服务器和云服务器组成的三层结构，称为分层联邦学习 [liu2020client]。云只看到每个机构聚合后的模型，看不到机构内部的单个客户端。因此机构之间的边界同时也是可见性的边界。【作者：这类系统的一个真实例子，附引用。】")
c("1.1c", "1.1 ¶3：机构式场景（全书「机构边界」叙事的起点）", "→ 2.4、3.2；【作者】要真实例子与引用", P11c_ZH, P11c_EN,
  [("C", "【作者】需要你给例子", "我没有证据说「医院网络」是现实中三层个性化联邦学习的例子，所以正文里只写成一般说法「医院网络、区域机构或公司」。你给一个真实场景（含引用）我就换进去；不给，就保留一般说法并删掉方括号一句。写进 tex 时这一句加红框。", ""),
   ("M", "「云只看到聚合后的模型」与 3.3 一致", "3.3 威胁模型写的是：云遵守协议、只看到边缘层面的聚合结果。这里是同一事实。", ""),
   ("S", "不用 federation 一词", "你 12-04 要求换掉；我写成「跨机构的训练」。", "")])

P11d_EN = ("The server cannot see the training data, so it cannot check how an update was produced, and a malicious client can use this. In a backdoor attack, a client trains the model to output a label chosen by the attacker on inputs that carry a trigger, while the model behaves normally on clean inputs [gu2017badnets]. Studies found that personalized methods that keep part of the model private resist ordinary backdoor attacks better than methods that share the whole model [qin2023revisiting]. A recent attack, Bad-PFL, builds its trigger from natural features of the target class and passes this protection [fan2025bad]. How such an attack behaves when personalization meets a hierarchy is not known.")
P11d_ZH = ("服务器看不到训练数据，因此无法检查更新是怎样产生的，恶意客户端可以利用这一点。在后门攻击中，客户端把模型训练成：对带触发器的输入输出攻击者选定的标签，而对干净输入表现正常 [gu2017badnets]。已有研究发现，保留模型一部分为私有的个性化方法，比共享整个模型的方法更能抵抗普通的后门攻击 [qin2023revisiting]。最近的一种攻击 Bad-PFL 用目标类的自然特征构造触发器，突破了这种保护 [fan2025bad]。当个性化遇到分层结构时，这样的攻击会有怎样的表现，目前还不清楚。")
c("1.1d", "1.1 ¶4：安全", "→ 2.5、2.8；两三句结论，不写数字", P11d_ZH, P11d_EN,
  [("M", "归属已对原文核过", "「私有部分更抗普通后门」是 Qin 等的结论（FedBN、FedRep 一类），「Bad-PFL 突破它」是 Fan 等的结论，二者在 2.8 已对原文核过（FACTCHECK 2.8-1…2.8-17）。第 1 章不引数字。", ""),
   ("M", "「目前还不清楚」", "这是对 1.2 的铺垫，依据是 2.9 的文献梳理（没有找到这种设定下的评估）；措辞见 1.2 的问题 2。", "")])

P12_EN = ("Three observations frame the problem. First, personalization alone does not stop an optimized trigger such as that of Bad-PFL (Section 2.8). Second, the defenses that were proposed for hierarchical FL were evaluated against weak attacks, such as label flipping, sign flipping, and basic backdoors, and none of them was tested against an optimized trigger. The one defense that combines a hierarchy with personalization reports only accuracy (Section 2.9). Third, defenses that were designed for personalized FL assume two tiers and do not use the edge layer, and the works that combine hierarchy with personalization use the edge as a tool for accuracy and not for security (Section 2.9). In our literature search, we found no study that measures how an optimized backdoor spreads across institutions in a three-tier personalized system, or what an edge server can do about it. [AUTHOR: date of the search.]\n"
"This thesis therefore asks how a backdoor spreads in such a system and where an edge server can act against it. The edge server is the first point at which the updates of one institution are combined, before the cloud merges them with those of other institutions.")
P12_ZH = ("有三点观察构成了问题的框架。第一，仅靠个性化挡不住优化型触发器，例如 Bad-PFL 的触发器（2.8 节）。第二，为分层联邦学习提出的防御都是针对较弱的攻击评估的，例如标签翻转、符号翻转和基础后门，没有一个在优化型触发器上测试过。唯一一个把分层与个性化结合起来的防御只报告了精度（2.9 节）。第三，为个性化联邦学习设计的防御假定只有两层，没有用到边缘层，而把分层与个性化结合的工作，是把边缘当作提高精度的工具，而不是安全的工具（2.9 节）。在我们的文献检索中，没有找到研究测量过：优化型后门如何在三层个性化系统里跨机构扩散，或者边缘服务器对此能做什么。【作者：检索日期。】\n"
"因此，本文问的是：后门在这样的系统里怎样扩散，边缘服务器可以在哪里对它采取行动。边缘服务器是同一机构的更新第一次被合并的地方，在云把它们与其他机构的更新合并之前。")
c("1.2", "1.2 问题陈述（两段）", "→ 2.8、2.9；与第 2 章研究空白一致（2.9 / 研究空白节仍在审）", P12_ZH, P12_EN,
  [("M", "三点空白逐句对着第 2 章现稿", "① 对应 2.8（Bad-PFL 突破私有部分）；② 对应 2.9 前半（SHIELD、RoHFL、DARCS、Al-Maslamani、FoggyTrust 用的攻击；FLVaccin「只报精度」）；③ 对应 2.9 后半（FeatShield、CCS、BNGuard 都是不分层；Hier-pFedMe、PHE-FL 把边缘当作优化工具）。但 2.9 里 SHIELD 等只有摘要级依据（卡片标了待核），所以 ② 的措辞随 2.9 定稿再核一遍。", ""),
   ("M", "「没有找到」不是「没有」", "你的规则：不写「首个」「没有任何工作」。我写成「在我们的文献检索中，没有找到……」并留了日期位。<b>日期我不知道，要你填</b>（检索的是哪几个库、哪天），否则这一句没有出处。", "问题 2。"),
   ("C", "最后一句的论证", "「边缘服务器是更新第一次被合并的地方」是一个事实陈述，不是论点；我不写「所以它最适合防御」，那是你的论证句。", "")])

P13_EN = ("The purpose of this thesis is to help institutions that run, or plan to run, three-tier personalized FL to understand how a backdoor spreads between institutions, and to decide which defenses are worth placing on the edge server. [AUTHOR: intended beneficiaries, and any partner organization.]\n"
"To reach this purpose, the thesis has three goals:\n"
"1. To characterize how the Bad-PFL attack is implanted in, spreads across, and fades from a three-tier personalized system, and to express the result as a balance between what each cloud aggregation injects and what local training removes.\n"
"2. To measure what an edge server can observe about the backdoor, and to test whether the edge has a detection advantage over the cloud.\n"
"3. To design and compare edge-side defenses, and to state for each the conditions under which it works and what it costs in accuracy and computation.\n"
"Together, the goals give a measurement of how an optimized backdoor spreads in a three-tier system, a test of what the edge can and cannot observe, and a comparison of edge-side defenses with their limits and costs. Chapter 6 lists the contributions.")
P13_ZH = ("本文的目的，是帮助运行或计划运行三层个性化联邦学习的机构，理解后门如何在机构之间扩散，并判断哪些防御值得放在边缘服务器上。【作者：预期的受益方，以及有无合作机构。】\n"
"为达到这一目的，本文有三个目标：\n"
"1. 刻画 Bad-PFL 攻击如何在三层个性化系统中被植入、扩散并消退，并把结果表示成每次云聚合注入的量与本地训练清除的量之间的平衡。\n"
"2. 测量边缘服务器能观察到后门的什么，并检验边缘相对云是否有检测优势。\n"
"3. 设计并比较边缘侧防御，并对每一种说明它在什么条件下有效，以及在精度和计算上付出什么代价。\n"
"这三个目标合起来，给出对优化型后门如何在三层系统中扩散的测量，对边缘能观察到什么、不能观察到什么的检验，以及对边缘侧防御及其界限与代价的比较。第 6 章列出本文的贡献。")
c("1.3", "1.3 目的与目标（含「贡献」那一句）", "四篇都用短条目写目标；Hugo 另列交付物。【作者】受益方", P13_ZH, P13_EN,
  [("C", "【作者】目的一句是我的草稿", "受益方与合作机构只有你知道。我写的是「运行或计划运行三层个性化联邦学习的机构」，若你有具体合作方或场景，请改。写进 tex 时这一句加红框。", ""),
   ("M", "三条目标与第 6 章三个回答对得上", "目标 1 ↔ RQ1 的回答（灌入与洗掉）；目标 2 ↔ RQ2；目标 3 ↔ RQ3。每条带「做到什么算完成」：1 = 给出灌入与洗掉两个量；2 = 给出边缘有无检测优势的结论；3 = 每个防御给出有效范围与代价。", ""),
   ("S", "贡献只放一句，不带数字", "按提纲第 2 版：四篇第 1 章都没有「贡献」一节。完整清单与数字放第 6 章，我不在这里新增第 6 章没有的数。", "")])

P14_EN = ("This thesis asks three research questions.\n"
"RQ1. How is an optimized personalized backdoor implanted in, spread across, and lost from a three-tier client–edge–cloud personalized FL system?\n"
"RQ2. What can an edge server observe about the backdoor, and when can it intervene?\n"
"RQ3. Which edge-side defenses limit the spread of the backdoor, under which conditions, and at what cost?\n"
"Chapter 2 ends with two hypotheses that follow from the research gap. Chapter 5 tests them and answers the questions, and Section 6.1 summarizes the answers.")
P14_ZH = ("本文提出三个研究问题。\n"
"RQ1：在三层（客户端—边缘—云）个性化联邦学习系统中，一个经过优化的个性化后门是怎样被植入、扩散、又丢失的？\n"
"RQ2：边缘服务器能观察到后门的什么，什么时候能介入？\n"
"RQ3：哪些边缘侧防御能限制后门扩散，在什么条件下，付出什么代价？\n"
"第 2 章末尾给出由研究空白引出的两个假设。第 5 章检验这两个假设并回答这些问题，6.1 节概括答案。")
c("1.4", "1.4 研究问题", "三个问题原文照 outlines/ch1-material.md，不改词", P14_ZH, P14_EN,
  [("M", "假设只提一句", "你定的：假设放第 2 章末尾，第 1 章不展开。第 2 章的「研究空白与假设」节<b>还没写</b>，所以这句话现在指向一个还不存在的节；写 tex 时我先用章级引用，不用节号。", ""),
   ("M", "RQ 的措辞与第 4 章 4.1、图 4.1 对齐", "图 4.1 里写着「Answers RQ1/2/3」，写 tex 时一并改成指向本节（<code>sec:rqs</code>）。", "")])

P15_EN = ("This thesis is a quantitative, experimental study, and it is driven by hypotheses. We start from a fixed attack and a fixed system and change one factor at a time, such as where the malicious clients sit, how much of the model stays at the edge, or which defense is used. Each comparison uses runs with the same random seed, and each conclusion states on how many of the three seeds it holds. The rules that decide whether a defense works were written down in advance (Section 4.1). We checked our implementation against the official Bad-PFL code (Section 4.5). We do not give formal proofs.\n"
"The work has three steps. We first measure the backdoor dynamics in a system without a defense. We then measure what an edge server can observe. Finally, we compare defenses in the same system (Figure 4.1).\n"
"The study has limits. It uses one dataset (CIFAR-10), one network (ResNet-10), one personalization method (FedRep), one main attack (Bad-PFL), and one topology of four edge servers with 25 clients each. The edge servers are assumed to be trusted, and the attackers do not adapt to the defenses. Weaker baseline attacks and an adaptive attacker are left to future work (Section 6.3). We do not study inference attacks, untargeted attacks, communication compression, or real deployment delays. Section 6.2 discusses these limits and what they mean for the validity of the results.")
P15_ZH = ("本文是一项定量的实验研究，由假设驱动。我们从固定的攻击与固定的系统出发，每次只改变一个因素，例如恶意客户端的位置、模型有多少留在边缘、或者用哪种防御。每次比较都用相同随机种子的运行，每条结论都写明它在三个种子中的几个上成立。判断防御是否有效的规则是事先写好的（4.1 节）。我们对照官方 Bad-PFL 代码检查了自己的实现（4.5 节）。我们不给出形式化证明。\n"
"工作分三步。我们先在没有防御的系统里测量后门的动态，然后测量边缘服务器能观察到什么，最后在同一个系统里比较各种防御（图 4.1）。\n"
"本研究有边界。它只用了一个数据集（CIFAR-10）、一个网络（ResNet-10）、一种个性化方法（FedRep）、一种主攻击（Bad-PFL），以及一种拓扑：四台边缘服务器，每台 25 个客户端。边缘服务器被假定为可信，攻击者不会针对防御做适应。较弱的基线攻击与适应性攻击留给未来工作（6.3 节）。我们不研究推断攻击、非定向攻击、通信压缩，也不研究真实部署的延迟。6.2 节讨论这些边界及其对结果有效性的含义。")
c("1.5", "1.5 研究方法与范围（并成一节，三段）", "Hexu 的「Research Methodology and Delimitations」式；→ 4.1、4.5、6.2、6.3", P15_ZH, P15_EN,
  [("M", "「规则事先写好」的限定", "第 6 章 6.2 写明有两处评估脚本在部分数据回来之后才定稿（规则先于数据，且独立盲算复核）。所以第 1 章只写「事先写好」，并让读者去 4.1，不说成「全部」。你的规则：预注册只在第 4 章解释，这里不展开。", ""),
   ("M", "我删掉了「复现」", "第 4 章 4.1 写阶段 1 确认官方代码在不分层设置下表现如原文，但 4.5 的复现值还是红框（待你补）。第 1 章只写「对照官方代码检查实现」，不声称复现结果。", ""),
   ("M", "范围一句对着第 6 章外部效度", "CIFAR-10、ResNet-10、FedRep、Bad-PFL、4×25、边缘可信、攻击者不适应，逐条与 6.2 一致。「基线攻击与适应性攻击」第 6 章写的是 pending，我在第 1 章写成「留给未来工作」；第 6 章那句建议同步改。", ""),
   ("S", "「演绎」", "Hexu 的方法节写了「以演绎为主」。你的做法同样是先提假设再检验，所以我加了「由假设驱动」，没有展开推理方式的哲学。", "")])

P16_EN = ("Ethics. This thesis describes how a published attack spreads in a system. It does not propose a new attack and does not release attack code. Two findings could help an attacker. The batch-normalization statistics that clients upload can in principle be forged, and keeping a part of the model at the edge may invite attacks that aim at that part. Neither needs new attack code, and both guide the design of defenses, so we report them. A second concern is fairness. A defense that filters out clients with unusual data excludes honest institutions from training (Section 5.3), and the defenses that we favor do not exclude any participant. [AUTHOR: your position, for example on the consequences for a medical institution that is wrongly flagged.]\n"
"Sustainability. Training neural networks costs energy. The experiments of this thesis used [AUTHOR/CLAUDE: GPU hours, to be recomputed]. Keeping a part of the model at the edge reduces the traffic to the cloud and adds no computation, whereas hardening the uploads before they are sent adds a large amount of computation at the edge (Section 5.3).")
P16_ZH = ("伦理。本文描述一种已发表的攻击如何在系统中扩散。它没有提出新的攻击，也没有发布攻击代码。有两个发现可能帮到攻击者。客户端上传的批归一化统计量原则上可以被伪造，而把模型的一部分留在边缘，可能招来针对该部分的攻击。两者都不需要新的攻击代码，而且都指导防御的设计，所以我们报告它们。第二个关切是公平。过滤掉数据特殊的客户端的防御，会把诚实的机构排除在训练之外（5.3 节），而我们倾向的防御不排除任何参与方。【作者：你的立场，例如被误判的医疗机构会有什么后果。】\n"
"可持续性。训练神经网络要耗费能源。本文的实验使用了【作者／Claude：GPU 小时数，待重算】。把模型的一部分留在边缘，会减少到云的流量并且不增加计算，而在上传前对上传物做加固，则会在边缘增加大量计算（5.3 节）。")
c("1.6", "1.6 伦理与可持续性（约 0.3 页）", "四篇都在第 1 章，三到六句；Zainab 分成两节；→ 6.4；标签 sec:ethics", P16_ZH, P16_EN,
  [("C", "【作者】立场一句", "伦理立场是你的判断，我只写了事实性的部分（不提新攻击、不发布代码、两条发现为什么仍然报告、过滤会误判）。方括号一句留给你；写进 tex 时加红框。", ""),
   ("M", "GPU 小时没有可信总数", "仓库里有三处来源口径不同（约 136、约 36、3.7 GPU 小时）。我不取其一，先留空，重算后补。不影响其余句子。", ""),
   ("M", "「可以被伪造」「可能招来」的措辞", "第 6 章的原话是：自适应攻击者能零成本伪造这些统计量，因为它们从不进入受害者的个性化模型；自适应攻击者实验没做。边缘共享块招来针对层的攻击来自文献（LP2024），不是我们的实验。所以第 1 章写「原则上」「可能」。", ""),
   ("S", "不写可持续发展目标", "四篇都没有提；提纲第 2 版已删。", "")])

c("1.7", "1.7 生成式 AI 的使用（全部作者写）", "四篇里只有一篇有这一节（LLM-网络安全：点名工具与版本、用在哪些环节、有没有生成内容）",
  "<b>我不写。</b>正文里这一节只放一个红框：「【作者】生成式 AI 使用声明」。\n供你核对的事实清单（不是声明）：本论文写作过程中，对话式 AI 工具参与了：提纲与段落结构的建议、审读页面的制作、英文改写建议与逐句中文翻译、对照仓库与原文的事实核对。你来决定怎么表述、点名哪个工具、是否保留这一节。",
  "", [("C", "是否保留这一节", "四篇里只有一篇有，STYLE.md 之前写「四篇都有」是错的（已更正）。是否保留、写法，你和导师定；我没有 KTH 近期要求的证据。", "")])

P18_EN = ("This thesis has six chapters. Chapter 2 gives the background on federated, heterogeneous, personalized, and hierarchical learning, reviews backdoor attacks and defenses, and ends with the research gap and two hypotheses. Chapter 3 defines backdoor attacks and the metrics, and it presents the system model and the threat model. Chapter 4 describes the research approach, the defenses that we design, the experimental setup, the alignment with the official implementation, the data partitions, and the evaluation protocol. Chapter 5 reports the results on the backdoor dynamics, on what the edge can observe, and on the edge-side defenses, and it compares the defenses. Chapter 6 answers the research questions, discusses the limits of the study and future work, and returns to ethics and sustainability.")
P18_ZH = ("本文共六章。第 2 章给出联邦学习、异质性、个性化和分层学习的背景，回顾后门攻击与防御，并以研究空白和两个假设结尾。第 3 章定义后门攻击与指标，并给出系统模型和威胁模型。第 4 章描述研究方法、我们设计的防御、实验设置、与官方实现的对齐、数据划分和评估协议。第 5 章报告后门动态、边缘能观察到什么、以及边缘侧防御的结果，并比较这些防御。第 6 章回答研究问题，讨论研究的局限与未来工作，并回到伦理与可持续性。")
c("1.8", "1.8 论文结构", "四篇都是逐章一两句；节号用 \\cref", P18_ZH, P18_EN,
  [("M", "第 2 章末尾「研究空白与两个假设」还没写", "这一句描述的是你 12-03 定的第 2 章结构。若 2.10 最后改了，这一句同步改。", ""),
   ("M", "按 6 章写", "取提纲第 2 版 Q2 的默认。若你选 7 章，这一段加一句讨论章并重分第 6 章的内容。", ""),
   ("M", "第 3 章标题还没定", "o3a1 的 Q3 还没答；写 tex 时这里的第 3 章描述随章标题调整。", "")])

QS = [
 dict(id="Q1", title="问题 1：带【作者】的三处（1.1 例子、1.3 受益方、1.6 立场）怎么处理？",
  why="<b>背景</b>：这三处只有你能写。你在第 5 章对类似的红框选过「按草稿写进去，我最后看」。<b>三个办法</b>：(a) 按我的草稿写进 tex，并加红框，等你最后改（我倾向，和 5.1 一致，不阻塞全章）；(b) 先不写这三句，留空红框，等你给内容再写；(c) 你现在在这一页的意见框里直接写好，我照你的写。",
  opts=[dict(v="draft", t="(a) 按草稿写进去，加红框", rec=True), dict(v="blank", t="(b) 先留空红框"), dict(v="author", t="(c) 我在意见框里写")]),
 dict(id="Q2", title="问题 2：1.2 的「没有找到研究……」怎么写？",
  why="<b>背景</b>：这句是第 1 章最强的一句断言，必须有检索作依据；2.9 里一部分文献（SHIELD、RoHFL、DARCS 等）我只有摘要级依据。<b>三个办法</b>：(a) 保留「在我们的文献检索中，没有找到……」并由你填检索日期与库（我倾向，措辞已经留有余地）；(b) 改成更弱的说法：「很少有研究……」，不需要日期；(c) 删这一句，只留三点观察。",
  opts=[dict(v="search", t="(a) 保留，你填日期与库", rec=True), dict(v="few", t="(b) 改成「很少有研究」"), dict(v="drop", t="(c) 删这一句")]),
 dict(id="Q3", title="问题 3：1.1 要不要加一张示意图？",
  why="<b>背景</b>：四篇里三篇的 1.1 带一张图（传统做法的流程）。你的 1.1 可加一张极简图：三层结构，云只看到各机构的聚合模型，一个机构里有恶意客户端，后门经云传到其他机构。它比 3.2 的图 3.1 简单得多。<b>三个办法</b>：(a) 不加，正文已够（四篇里也有一篇没有）；(b) 加，等文字定稿后我画，你再审（我倾向）；(c) 现在就要，我先画再审文字。",
  opts=[dict(v="no", t="(a) 不加"), dict(v="later", t="(b) 文字定稿后再画", rec=True), dict(v="now", t="(c) 现在画")]),
]
out = sys.argv[1] if len(sys.argv) > 1 else "data.js"
write(out, cards, QS)
# 英文稿落盘
root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
with open(os.path.join(root, "drafts", "ch1-draft.md"), "w", encoding="utf-8") as f:
    f.write("# 第 1 章英文拟稿（审议稿 s1a1 的英文栏；未写进 tex，等作者审）\n\n> 方括号里的 [key] 是 bib 键，写 tex 时换成 \\cite；“Section x.y” 换成 \\cref。【作者】标记处写进 tex 时加红框。\n> 这是审议前的版本；写进 tex 的最终版见 latex/Sections/01_introduction.tex。\n\n---\n\n")
    for k, (name, en) in EN.items():
        if en:
            f.write(f"## {k}\n\n{en}\n\n")
print(len(cards))
