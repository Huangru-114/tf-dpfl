"""第 3 章落实稿（块号 s31f1）：新 3.1 写进 03_adversary.tex 的最终文字。复用 gen_o3a1.py 的字符串（作者已审定）。"""
import sys, os, runpy, tempfile
sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
here = os.path.dirname(os.path.abspath(__file__))
_argv = sys.argv; sys.argv = [_argv[0], tempfile.mktemp(suffix=".js")]
g = runpy.run_path(os.path.join(here, "gen_o3a1.py"))
sys.argv = _argv
cards = []
def c(id, name, src, zh, en, rv=None):
    cards.append(card(id, name, src, zh, en, rv or []))

c("A", "怎么看这一页（先看这一条）", "第 3 章落实稿（块号 s31f1）：新 3.1 已写进 03_adversary.tex 的最终文字",
 "新 3.1 已写进 <code>03_adversary.tex</code>。编译 0 错误；未定义引用仍是 3 条（<code>app:inconclusive</code>、<code>app:retraining</code>、<code>sec:adaptive</code>，都不是这次引入的）；主题测试 46 通过、1 跳过。\n下面每张卡是写进论文的<b>最终文字</b>（英文取自编译后的 PDF，数学符号我用文字转写；中文是逐句全译）。你在 o3a1 里的决定都已落实：<b>P1–P4 ✔，P5 删，Q1 = ρ，Q2 = τ_ASR，Q3 = 章标题 “System and Threat Model”</b>。\n<b>与审议稿相比，正文字句没有改动</b>；变化只在结构：(1) 章标题换成 System and Threat Model；(2) P3–P4 现在是小节 3.1.1「Evaluation Metrics」（标签 <code>subsec:metrics</code> 保留，第 5 章 5.1.4 对它的引用照旧）；(3) P2 的「Section 3.2」「Section 4.7」等全部改成 <code>\\cref</code>，输出与审议稿相同；(4) P5（TPR / FPR）整段不进第 3 章。\n每张卡请点 ✔ / ✎ / ✘。没点的不算通过。",
 "", [("M", "SoK 与 Neurotoxin 两处仍然没读过原文", "P1、P2 的式子与四阶段归属 SoK，P4 的「Neurotoxin 的设计目标是让后门持久」来自它的题目与摘要。这与审议稿一致，没有新增判断。你若给 PDF，我再对原文核一遍。", "")])

c("I", "章导读（三句）", "替换了原第 4 行的旧导读；与审议稿逐字相同（下面是全文）", g["I_ZH"], g["I_EN"],
  [("S", "章标题", "你选了 (c)：System and Threat Model。标签 <code>chapter:adversary</code> 保留，没有引用要改。", "")])

c("P1", "3.1 第一段：符号与目标函数（Q1 = ρ）", "与审议稿相同（全文）；式 (3.1)，下标 θ", g["P1_ZH"], g["P1_EN"],
  [("S", "α → ρ 已落实", "式里权重写成 (1−ρ) 与 ρ，句末仍引 SoK；PDF 里式号是 (3.1)；式没有加标签，全书没有地方引用它。", "")])

c("P2", "3.1 第二段：四个阶段（编号列表）", "与审议稿相同（全文）", g["P2_ZH"], g["P2_EN"],
  [("M", "第四条里的 Section 3.2", "现在是 <code>\\cref{sec:system-model}</code>，PDF 里显示「Section 3.2」。", "")])

c("P3", "3.1.1 评价指标 · 干净精度与攻击成功率", "与审议稿相同（全文）；小节 3.1.1，标签 <code>subsec:metrics</code>", g["P3_ZH"], g["P3_EN"],
  [("S", "MTA 已删", "<code>00_acronyms.tex</code> 里的 MTA 条目删掉了；全书再没有 MTA。", "")])

c("P4", "3.1.1 评价指标 · 持久性（τ_ASR = 0.5）", "与审议稿相同（全文）", g["P4_ZH"], g["P4_EN"],
  [("S", "τ_ASR 已落实", "文中写成 τ_ASR = 0.5；τ 仍只在 2.1 里表示本地步下标。", "")])

c("D", "清理清单（已做的机械工作，无英文）", "<code>03_adversary.tex</code>、<code>00_acronyms.tex</code>、<code>04_methodology.tex</code>",
 "已做：(1) 旧的「形式化」「工作流」「评价指标（含 MTA / TPR / FPR）」三块被新 3.1 取代；(2) P5（TPR / FPR 与公平性）按你的意见<b>删除</b>，这两个缩写只在 4.7 里就地定义并使用，所以缩写表里的 TPR / FPR 条目保留，MTA 条目删除；(3) 旧导读里的「this paper」「elucidate」随旧导读一起没有了；(4) 第 4 章 4.1 里「aggregation periods R」改成「cloud-cycle lengths R」，与全书的云周期说法一致；(5) 第 3 章里已没有「Research Gap」空标题和 <code>sec:sys-local</code> 标签（编译后无重复标签）。\n没做、仍待你定：<code>sec:adaptive</code> 未定义（取决于 <code>s39f1</code> 的 T4）；3.3 里冻结特征提取器记作 F 与 2.1 的 F_i 重名，等你的符号明细；第 4 章 4.3 里一处「需要作者输入」红框（Bad-PFL 论文数值 80.29% / 97.95% 我核过与原论文表一致，但框里还要你补官方代码的复现结果，所以没删）。",
 "", [("M", "「第 3 章不再讲 TPR / FPR」的后果", "第 5 章 5.3.3 与第 4 章 4.7 仍然用 TPR / FPR（4.7 就地定义）。第 3 章不再提它们，所以 5.3.3 如果想引「定义在 3.1」要改成引 4.7；我检查过 05 章没有这样的引用。", "")])

write(sys.argv[1] if len(sys.argv) > 1 else "data.js", cards, [])
print(len(cards))
