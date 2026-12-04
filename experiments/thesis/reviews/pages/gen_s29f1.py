import sys, re
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write, ok
S = lambda n, s, f="": ("S", n, s, f)
M = lambda n, s, f="": ("M", n, s, f)
tex = open("/home/user/tf-dpfl/experiments/thesis/latex/Sections/02_preliminaries_and_rw.tex", encoding="utf-8").read()
a = tex.index("\\section{Related Work}")
paras = [p.strip() for p in tex[a:].split("\n\n")]
paras = [re.sub(r"^\\label\{[^}]*\}\s*", "", p) for p in paras if p and not p.startswith("\\section") and not p.startswith("\\label")]
assert len(paras) == 7, len(paras)
CITE = {"TODO-SHIELD2025": "[TODO-SHIELD2025]", "TODO-RoHFL2023": "[TODO-RoHFL2023]", "TODO-DARCS2026": "[TODO-DARCS2026]",
        "TODO-AlMaslamani2023": "[TODO-AlMaslamani2023]", "TODO-FoggyTrust2026": "[TODO-FoggyTrust2026]", "TODO-Alqattan2024": "[TODO-Alqattan2024]",
        "FLVaccin2026": "[51]", "Tan2025FeatShield": "[52]", "cui2026ccs": "[41]", "xu2025bnguard": "[40]", "liu2025hier": "[53]",
        "lee2026personalizing": "[54]", "RaSA2025": "[55]"}
REF = {"sec:system-model": "Section 3.3", "subsec:bn": "Section 2.6.6", "sec:Detection-based-comparators": "Section 4.3.4",
       "subsec:pfl": "Section 2.3", "sec:threat-model": "Section 3.4"}
def conv(p):
    p = re.sub(r"~\\cite\{([^}]*)\}", lambda m: " " + CITE[m.group(1)], p)
    p = re.sub(r"\\[Cc]ref\{([^}]*)\}", lambda m: REF[m.group(1)], p)
    p = p.replace("\\gls{FL}", "FL").replace("\\gls{pFedMe}", "pFedMe").replace("\\%", "%").replace("Category~III", "Category III")
    p = p.replace("\\gls{Hier-pFedMe}", "Hierarchical Personalized Federated Learning with Moreau Envelopes (Hier-pFedMe)")
    p = p.replace("\\gls{PHE-FL}", "Personalized Hierarchical Edge-enabled Federated Learning (PHE-FL)")
    p = p.replace("\n", " ")
    assert "\\" not in p and "$" not in p, p
    return p
en = [conv(p) for p in paras]

zh = [
"本节回顾为这篇论文所结合的两种设定所做的防御工作。它先讲针对分层联邦学习的防御，接着讲把分层与个性化结合起来的工作，最后讲平面设定下针对个性化联邦学习的防御，以及边缘处的个性化。对每一项工作，我们都说明它是针对哪种攻击评估的，因为这决定了它的结果对 Bad-PFL 那样的优化型触发器能说明什么。",
"分层联邦学习的防御很少，而且大多数是针对较弱的攻击评估的。SHIELD [TODO-SHIELD2025] 在每一层递归地使用 HDBSCAN。下层的聚合器上传若干个簇均值，而不是一个聚合结果，只有顶层在它们之间做选择。这个方法不需要参考数据，也不假设良性客户端占多数。它在一个三层系统上评估，系统有 250 个客户端和 25 个网络，攻击包括源到目标的标签翻转、六种非定向攻击，以及一个强度可变的模型投毒后门。RoHFL [TODO-RoHFL2023] 与 HaghighiFard 和 Coleri 的基于聚类的方案 [TODO-DARCS2026]，在车联网中为范数检查和相似度检查加上了信誉分。Al-Maslamani 等人 [TODO-AlMaslamani2023] 在每个边缘服务器上运行 FoolsGold，并用强化学习来选择客户端。FoggyTrust [TODO-FoggyTrust2026] 给根节点以下的每个聚合节点一小份干净数据，并在该节点的组内运行 FLTrust。Rassou 和 Gonzalez 报告，当一组内的客户端彼此差异很大时，信任分就变得不可靠。这些研究里的攻击从标签翻转、高斯噪声，到针对 Krum 和截尾均值设计的攻击，后门也都是基础的后门。它们都没有评估优化型触发器。",
"Alqattan 等人 [TODO-Alqattan2024] 比较了两层、三层和四层的分层结构在标签翻转、符号翻转和后门攻击下的表现，发现最深的层级结构最脆弱。在他们的设置里，更深的层级结构在相同的云轮数内也进行了更多次边缘聚合，所以这个比较把深度与训练量混在了一起。因此，我们在相同的有效轮数下比较各种设置（第 3.3 节）。",
"FLVaccin [51] 在一个分层结构上建立在 FedPer 之上，结构有 100 个客户端和 25 个聚合节点。它按深度和轮次自适应地隔离客户端，它的根节点会拒绝验证趋势变差的主干。它的设定与我们的最接近。然而，它只报告精度，它的后门是一个 3 乘 3 像素的小白块。在没有防御时，五种混合攻击把它的精度降到约 21%，这说明私有的分类头本身并不提供保护，但这些攻击是非定向的。",
"对于平面设定下的个性化联邦学习，防御作用于客户端，或作用于整个客户端群体。FeatShield [52] 在每个客户端上保留一个从不被聚合的本地特征提取器，并把它与全局提取器对齐。CCS [41] 与 BNGuard [40] 利用批归一化层的统计量来检测恶意客户端，第 2.6.6 节对它们做了说明。这三项工作都作用于平面设定。第 4.3.4 节说明我们如何把 CCS 与 BNGuard 用作对照。",
"有两项工作把个性化引入分层联邦学习。Hier-pFedMe [53] 把 pFedMe 扩展成一个三层嵌套的问题，该问题建立在 Moreau 包络之上，并分别优化个性化模型、边缘模型和全局模型。PHE-FL [54] 为每个边缘构造一个模型，它把边缘聚合结果与一个排除了该边缘的云聚合结果合并，权重由该边缘验证集上的精度确定。两项工作都把边缘层当作一种优化工具，目标是在异质性下提高精度。两者都没有把参数划分成共享部分和私有部分（第 2.3 节的第三类）。",
"另一类工作研究边缘辅助的分层联邦学习中的安全聚合，例如 RaSA [55]，它不假设边缘服务器是可信的。我们假设它们是可信的（第 3.4 节）。",
]
names = ["节首路线图（新）", "¶1 分层联邦学习的防御（含 FoggyTrust 两句）", "¶2 Alqattan 等", "¶3 FLVaccin", "¶4 平面设定下的个性化防御", "¶5 边缘级个性化", "¶6 RaSA"]
notes = [
 [ok("与你审过的稿相同", "")],
 [S("与你审过的稿相比：多了 FoggyTrust 两句", "按你问题 2 的选择 (a)，在 ¶1 加了两句：「给根节点以下每个聚合节点一小份干净数据，并在组内运行 FLTrust」与「Rassou 和 Gonzalez 报告，当一组内的客户端差异很大时信任分变得不可靠」。后一句的出处是 LITERATURE 对 FoggyTrust 的记录（作者在 Snapshot Safari 上承认这一点），我没有重读原文。我没有写「100 张」「精度约 0.55」等数字，也没有写它是预印本；2.10 再引用它时再决定要不要加这个提醒。[待核：FoggyTrust 原文]", "两句都以「Rassou 和 Gonzalez」作主语，没有用「the authors」。"),
  ok("其余与你审过的稿相同", "")],
 [S("两个占位引用与第二句仍待核", "[TODO-Alqattan2024] 是占位键（bib 里没有条目）。第二句「更深的层级在相同云轮数内多做边缘聚合」没有原文证据，仍标 [待核：Alqattan 原文]，见文献清单。", "")],
 [ok("与你审过的稿相同", "数字（100 / 25 / 3×3 / 约 21%）仍取自 LITERATURE，标 [待核]，见文献清单。")],
 [ok("与你审过的稿相同", "「第 2.6.6 节」「第 4.3.4 节」是编译出的真实节号。")],
 [ok("与你审过的稿相同", "「两者都没有把参数划分成共享与私有」仍标 [待核：两篇原文]。")],
 [S("后半句仍待核", "「不假设边缘可信」只见题名，没有原文依据；仍标 [待核：RaSA 原文]。", "")],
]
cards = [card("F0", "改了什么（请先看这一条）", "落实 s29a1",
    "<b>落实了你的全部意见。</b>s29a1 你全部点 ✔；问题 1 选 (a)：先按收窄后的写法落实，PDF 到了再逐条核；问题 2 选 (a)：¶1 加了 FoggyTrust 两句；问题 3 选 (b)：4.3.2 暂时不动。\n"
    "<b>tex 的改动：</b>(1) 第 2 章 2.9「Related Work」整节换成上面的新稿（旧稿里与 2.1–2.4 重复的通用综述删掉，Hier-pFedMe 与 PHE-FL 的内容压缩并入 ¶5；标签 <code>sec:rw</code> 保留，所以第 4 章 4.3.2 里指向它的引用自动指向 2.9）；(2) 编译：0 个错误，4 个未定义引用（基线），<b>6 个未定义文献</b>（正文里的 TODO- 占位键，见下一张卡）；论文测试照旧。\n"
    "<b>每张卡：英文是编译进论文的最终文字，中文是逐句全译。</b>占位引用在 PDF 里显示为 [TODO-…]。", "", []),
 card("L", "需要确认的文献清单（你要的）", "作者要求 2026-12-04",
    "<b>完整清单在 <code>experiments/thesis/reviews/ch2-s29-literature-todo.md</code>，聊天里也给了。</b>分三类：<b>(1) bib 里还没有条目、正文用 TODO- 占位（6 个）</b>：SHIELD、RoHFL、DARCS、Al-Maslamani、Alqattan、FoggyTrust；<b>(2) 已有 bib 条目，但描述未对原文复核</b>：FLVaccin、FeatShield、RaSA（还有作者顺序与页码未核）、Hier-pFedMe、PHE-FL；<b>(3) 描述里最需要原文的具体句子</b>：Alqattan 的「混杂训练量」一句、RaSA 的「不假设边缘可信」、Hier-pFedMe / PHE-FL 的「没有参数划分」、FoggyTrust 的「组内差异大则信任分不可靠」。", "", [])]
for i in range(7):
    cards.append(card("F%d" % (i + 1), names[i], "最终文字（取自编译出的 PDF 第 28–29 页）", zh[i], en[i], notes[i]))
qs = [dict(id="Q1", title="问题：2.9 的最终文字是否通过",
           why="<b>背景</b>：上面七张卡就是写进论文的最终文字。<b>你要判断</b>：每张卡点 ✔ 就算通过；有想改的在卡里写。文献原文到了之后，我再对着原文把 [待核] 逐条核掉，改动会另出一页给你。",
           opts=[dict(v="ok", t="全部 ✔，2.9 暂定稿（待核文献除外）", rec=True), dict(v="edit", t="有要改的（已在卡里写）")])]
write("/tmp/s29f1-data.js", cards, qs)
print("ok")
