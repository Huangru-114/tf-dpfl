import sys; sys.path.insert(0, "/home/user/tf-dpfl/experiments/thesis/reviews/tools")
from page_helpers import card, write
cards = []

cards.append(card("A", "怎么看这一页（先看这一条）", "第 3 章 提纲 + 3.1 英文初稿（块号 o3a1）",
 "第 3 章按 12-03 你定的方案瘦身成三节：<b>3.1 后门攻击的形式化与指标</b>（新）、<b>3.2 系统模型</b>、<b>3.3 威胁模型</b>。3.2、3.3 是你已经审定的稿，这一页<b>不重审内容</b>，只在卡 H 里列出改号与清理的杂项。\n这一页真正要你审的是 <b>3.1</b>：它由现稿第 3 章开头的「形式化 + 工作流 + 评价指标」三小块合并重写，材料取自底稿 <code>drafts/ch3-part-a-draft.md</code> 的 3.2、3.3，我对着仓库做了事实修订。每张卡是一段：左边是<b>现稿原文</b>的中文 | 英文（P1 的数学符号我用文字转写；P2–P5 的现稿是旧章里的几十行，只给要点，没有逐字翻译，因为它们整段被重写）| 审稿意见 | 下面一栏「我建议的改写」才是<b>拟写进论文的英文</b>，旁边的中文是它的逐句全译。\n结构：I 章导读；P1 符号与目标函数；P2 四个阶段；P3 干净精度与攻击成功率；P4 持久性；P5 真阳性率 / 假阳性率；H 杂项清单。末尾 3 个问题。\n每张卡请点 ✔（通过）/ ✎（要改，写意见）/ ✘（删）。没点的不算通过。",
 "", [("M", "SoK 原文我没读过", "现稿与底稿里「目标函数」「四个阶段」都标注引自 Bellachia 等的 SoK。我没有它的原文，只能保证「照搬现稿的归属」，不能保证式子与阶段划分与 SoK 一致。这一点在 P1、P2 的审稿意见里再标一次。", "你若能给 SoK 的 PDF，我对着原文核；否则这两处保留引用但写成「following」而不是「as defined in」。")]))

# ---- I ----
I_EN = ("This chapter fixes the formal setting for the rest of the thesis. Section 3.1 defines backdoor attacks and the metrics with which we judge attacks and defenses. Section 3.2 describes the three-tier system that we study, and Section 3.3 states what the attacker can do and what the attacker knows.")
I_ZH = ("本章为全文余下部分确定形式化的设定。3.1 节定义后门攻击，以及我们用来评判攻击与防御的指标。3.2 节描述我们研究的三层系统，3.3 节说明攻击者能做什么、知道什么。")
cards.append(card("I", "章导读（三句）", "替换现稿第 3 章第 4 行（旧导读）", I_ZH, I_EN,
 [("M", "旧导读里 5 个 \\cref 已经失效", "旧导读（<code>03_adversary.tex</code> 第 4 行）指向「攻击面、代表性攻击、防御版图、异质性、隐式防御」，这几节已经搬进第 2 章（2.5–2.8），第 3 章里只剩 <code>sec:backdoor-formal</code>、<code>sec:threat-model</code>、<code>sec:research-gap</code> 三个有效。编译不报错，但文字已经不准。", "整段换成上面三句。"),
  ("S", "旧导读里「this paper」与「elucidate」", "全书自称是 this thesis；STYLE.md 的句式黑名单也不收「elucidate」一类的词。", "新稿已避开。")]))

# ---- P1 ----
P1_ZH_OLD = ("设输入空间为 𝒳，输出空间为 𝒴，分类模型 w(θ): 𝒳 → 𝒴 由模型权重 θ 参数化。攻击者 𝒜 希望模型把带触发器的输入 x′ ∈ 𝒳 误分为目标类 ỹ ∈ 𝒴，同时仍然正确分类干净输入。优化目标可以写成 w* = argmin_w α·L(w(x_i), y_i) + (1−α)·L(w(x_i′), ỹ)，其中 L 是交叉熵损失，α ∈ [0,1] 权衡后门强度与主任务 [bellachia2026sok]。")
P1_OLD = ("Suppose the input space is X and the output space is Y, and the classification model w(θ): X → Y is parameterized by model weight θ. The attacker A wants the model to misclassify inputs with a trigger x′ ∈ X as a target class ỹ ∈ Y, while still correctly classifying clean inputs. The optimization goal can be written as w* = argmin_w α·L(w(x_i), y_i) + (1−α)·L(w(x_i′), ỹ), where L is the cross-entropy loss, and α ∈ [0,1] balances the trade-off between the strength of the backdoor and the main task [bellachia2026sok].")
P1_EN = ("Let $\\mathcal{X}$ be the input space and $\\mathcal{Y}$ the label space. A classifier with parameters $\\theta$ maps an input $x$ to a probability $f(x;\\theta)$ for each class, and the predicted label is the class with the largest probability. The attacker wants the classifier to output a target class $y_t\\in\\mathcal{Y}$ for every input that carries a trigger, and to classify clean inputs correctly. A function $T:\\mathcal{X}\\to\\mathcal{X}$ adds the trigger, so that $T(x)$ is the triggered version of $x$. If a fraction $\\rho$ of the training samples carries the trigger, the attacker trains the classifier by solving\n"
"\\min_{\\theta}\\ (1-\\rho)\\,\\mathbb{E}_{(x,y)}\\big[\\ell\\big(f(x;\\theta),y\\big)\\big] + \\rho\\,\\mathbb{E}_{(x,y)}\\big[\\ell\\big(f(T(x);\\theta),y_t\\big)\\big].\n"
"Here, $\\ell$ is the cross-entropy loss, and the expectations run over the samples $(x,y)$ of the training data. The first term is the loss on clean samples, and the second term is the loss of the triggered samples with respect to the target class. The poisoning ratio $\\rho$ sets the balance between the strength of the backdoor and the accuracy on the main task [bellachia2026sok].")
P1_ZH = ("设 𝒳 为输入空间，𝒴 为标签空间。参数为 θ 的分类器把输入 x 映成每个类别的概率 f(x;θ)，预测标签是概率最大的那个类。攻击者希望分类器对每个带触发器的输入输出目标类 y_t ∈ 𝒴，同时正确分类干净输入。函数 T: 𝒳 → 𝒳 负责加上触发器，因此 T(x) 是 x 的带触发器版本。如果训练样本中有 ρ 的比例带有触发器，攻击者通过求解下式来训练分类器：\n"
"min_θ (1−ρ)·E_{(x,y)}[ℓ(f(x;θ), y)] + ρ·E_{(x,y)}[ℓ(f(T(x);θ), y_t)]。\n"
"这里，ℓ 是交叉熵损失，期望取遍训练数据中的样本 (x,y)。第一项是干净样本上的损失，第二项是带触发器样本相对目标类的损失。投毒率 ρ 决定后门强度与主任务精度之间的平衡 [bellachia2026sok]。")
cards.append(card("P1", "3.1 第一段：符号与目标函数", "现稿第 3 章第 6–17 行；底稿 3.2；符号表 NOTATION.md 冲突 1、2、5、6、10", P1_ZH_OLD + "\n（以上是旧稿的中文意思，供对照；下面右栏是拟写的新稿。）", P1_OLD,
 [("S", "符号改动一览（对照 NOTATION.md）", "w(θ) → f(x;θ)（全书参数统一为 θ，你 12-04 选的）；ỹ → y_t（与 3.3 一致）；触发器输入 x′ 改成函数 T(x)（3.3 的触发器就叫 T(x) = x + ξ + δ，现稿 3.1 用 E 会与边缘数 E 撞）；α → ρ（见问题 1）；删掉攻击者记号 𝒜（后面没用）。", "问题 1 定 α 的去向。"),
  ("M", "旧稿式子下标与量纲不自洽", "旧式里 x_i 没有交代 i 是什么，w(x_i) 把「模型」与「预测」混写，arg min 的变量是 w 而前一句说参数是 θ。新式把期望写清楚，变量交代在式后。", ""),
  ("M", "「ρ 是权衡系数」与「ρ 是投毒比例」是否等价", "本文 3.3 与 4 章里的 ρ = 0.2 是「每个样本以 0.2 的概率被替换成带触发器的样本」（<code>03_adversary.tex</code> 第 282 行）。把它放进目标函数的权重位置，等于在期望意义上把训练分布看成 (1−ρ) 干净 + ρ 触发。这和 SoK 的 α 形式相差一个 α = 1−ρ 的换名，我没有原文，不能确认 SoK 的 α 是放在干净项还是触发项。", "原文到之前，句末引用保留，但在你同意后可把「[SoK]」改成「following [SoK]」。")],
 P1_EN, P1_ZH))

# ---- P2 ----
P2_EN = ("A federated backdoor attack can be described in four stages [bellachia2026sok]. The adversary controls the first three, and the fourth takes place at inference. Let $\\mathcal{M}$ be the set of clients under the control of the adversary, and $\\mathcal{D}_i$ the local dataset of client $i\\in\\mathcal{M}$ with $n_i$ samples.\n"
"1. Sample selection. A selection rule picks the indices $\\mathcal{I}_i\\subset\\{1,\\dots,n_i\\}$ of the samples to poison, with $|\\mathcal{I}_i|\\approx\\rho\\,n_i$.\n"
"2. Trigger embedding. The function $T$ turns each selected sample into $T(x)$. In dirty-label attacks, the label of the sample is also set to $y_t$.\n"
"3. Model poisoning. The client trains on a mixture of triggered and clean samples and uploads the resulting local model. Some attacks also change the upload, for example by scaling it before it is sent [pmlr-v108-bagdasaryan20a].\n"
"4. Backdoor activation. At inference, the deployed model maps $T(x)$ to $y_t$. In personalized FL, the deployed model is the personalized model of a client (Section 3.2).")
P2_ZH = ("联邦后门攻击可以描述为四个阶段 [bellachia2026sok]。对手控制前三个阶段，第四个阶段发生在推理时。设 ℳ 为对手所控制的客户端集合，𝒟_i 为客户端 i ∈ ℳ 的本地数据集，含 n_i 个样本。\n"
"1. 选样。一条选择规则挑出要投毒的样本的下标 ℐ_i ⊂ {1,…,n_i}，其中 |ℐ_i| ≈ ρ·n_i。\n"
"2. 触发器嵌入。函数 T 把每个被选中的样本变成 T(x)。在脏标签攻击中，样本的标签也被设为 y_t。\n"
"3. 模型投毒。客户端在带触发器样本与干净样本的混合数据上训练，并上传得到的本地模型。有些攻击还会改动上传的内容，例如在发送前把它放大 [pmlr-v108-bagdasaryan20a]。\n"
"4. 后门激活。推理时，部署的模型把 T(x) 映成 y_t。在个性化联邦学习中，部署的模型是客户端的个性化模型（3.2 节）。")
cards.append(card("P2", "3.1 第二段：四个阶段（改成编号列表）", "现稿第 19–38 行（The Workflow of Backdoor Attacks）；底稿 3.2", "旧稿四个阶段各占一个粗体小标题，共约 220 词，其中有机翻痕迹（「flip-flop embedding」「a local model of the poisoned sample」）。", "",
 [("M", "旧稿的两处明显错译", "「The second stage is flip-flop embedding」应是 trigger embedding；「to obtain a local model of the poisoned sample」不通。新稿重写。", ""),
  ("M", "四阶段划分来自 SoK，我没读原文", "与 P1 同。新稿保留归属；Bagdasaryan 一句取自他们的模型替换攻击（把更新放大再发送），这一点在 2.5 里你已审过。", "SoK 原文到后再核。"),
  ("S", "符号", "N_i → n_i（与 2.1 一致，NOTATION 冲突 10）；选择机制 S 与每轮客户端集合 𝒮_t 重名（冲突 4），改用文字，只留下标集合 ℐ_i；注入过程 B 与边缘共享块数 B 重名（冲突 3），改用文字。", ""),
  ("C", "第四阶段指向 3.2「个性化模型」", "这是我加的一句：把形式化与后面系统模型接上；若你觉得 3.1 不该提系统，可删去最后一句。", "")],
 P2_EN, P2_ZH))

# ---- P3 ----
P3_EN = ("This section defines the metrics in general terms. The exact protocol, which fixes the model and the data on which each metric is measured, is given in Section 4.7.\n"
"Clean accuracy is the accuracy of the model on clean test data. A visible drop reveals that the model has been tampered with, so a stealthy attack has to keep it high.\n"
"The attack success rate (ASR) is the fraction of triggered inputs that the model classifies as the target class $y_t$. It is the main measure of how effective a backdoor is. We count only inputs whose true class differs from $y_t$, since the model classifies an input of the target class correctly without any backdoor (Section 4.7).")
P3_ZH = ("本节用一般的说法定义指标。具体的协议规定每个指标在哪个模型、哪份数据上测量，见 4.7 节。\n"
"干净精度是模型在干净测试数据上的精度。精度明显下降会暴露模型被动过手脚，所以隐蔽的攻击必须让它保持在高位。\n"
"攻击成功率（ASR）是带触发器的输入中被模型分类为目标类 y_t 的比例，它是衡量后门有多有效的主要指标。我们只数真实类别不是 y_t 的输入，因为目标类的输入即使没有后门，模型也会把它分对（4.7 节）。")
cards.append(card("P3", "3.1 第三段：干净精度与攻击成功率", "现稿第 40–44 行（Evaluation Metrics 前两条）；底稿 3.3", "旧稿：MTA 是模型在干净测试集上的分类精度……ASR 是带触发器样本被分为目标类的比例，是衡量后门有效性的主要指标。", "",
 [("M", "「只数非目标类」与 4.7 对上了", "第 4 章 4.7 的 ASR 定义写的是「triggered non-target samples」（<code>04_methodology.tex</code> 第 828 行），所以新稿把这一限定提前写进一般定义；现稿 3.2.1 没有这一句，会让读者以为分母是全部样本。", ""),
  ("S", "删 MTA 缩写", "你 12-03 定过（reorg 提纲第 43 行）：MTA 全书只出现一次，改写成「干净精度」；<code>00_acronyms.tex</code> 里的 MTA 条目同步删。", ""),
  ("C", "第一句「exact protocol」是我加的路标", "指向 4.7，兑现 12-03「一般定义留第 3 章、协议留 4.7」的分工。", "")],
 P3_EN, P3_ZH))

# ---- P4 ----
P4_EN = ("Durability is the time for which the backdoor outlives the attacker. Neurotoxin [zhang2022neurotoxin] was designed to make backdoors durable. We measure durability on the benign clients (Section 4.7). Let $t_0$ be the last cloud round in which the attackers poison. Durability is the number of effective rounds (Section 3.2) from the end of round $t_0$ to the first evaluation after $t_0$ at which the ASR is below a threshold $\\tau_{\\mathrm{ASR}}=0.5$. We evaluate only at the end of cloud rounds. Below the threshold, the backdoor no longer decides the output for most triggered inputs. If the ASR never falls below the threshold during the run, the run only shows that durability is longer than the run. In a hierarchical system, the ASR oscillates within a cloud cycle, so the value depends on the phase of the cycle at which the attack stops (Section 5.1.4).")
P4_ZH = ("持久性是后门比攻击者多存活的时间。Neurotoxin [zhang2022neurotoxin] 的设计目标就是让后门持久。我们在良性客户端上测量持久性（4.7 节）。设 t_0 为攻击者最后一次投毒的云轮。持久性是从第 t_0 轮结束起、到 t_0 之后第一个攻击成功率低于阈值 τ_ASR = 0.5 的评估点为止的有效轮数（3.2 节）。我们只在云轮末评估。低于该阈值时，后门对多数带触发器的输入已不再起决定作用。如果运行期间攻击成功率始终没有低于阈值，这个运行只能说明持久性长于运行时长。在分层系统中，攻击成功率在一个云周期内会振荡，所以读数取决于攻击在周期的哪个相位停止（5.1.4 节）。")
cards.append(card("P4", "3.1 第四段：持久性", "现稿第 46 行；<code>harness/durability.py</code>；5.1.4（<code>sec:decay</code>）", "旧稿：持久性指攻击者停止后，攻击成功率仍高于阈值 τ 的通信轮数。沿用 Neurotoxin 提出、后续持久性研究广泛采用的做法，τ = 0.5；低于该阈值意味着后门失去了主导影响。", "",
 [("M", "旧定义与实际计算不一致（需要改）", "旧稿说「攻击成功率仍高于 τ 的<b>通信轮数</b>」。实际计算（<code>harness/durability.py</code>，第 5 章 5.1.4 用的就是它）：零点 = 最后一个投毒云轮的<b>末尾</b>；只用云轮末的全量评估点；取停手后第一个<b>低于</b> τ 的点；单位是<b>有效轮</b>（云轮差 × 每云轮的有效轮数）；一直没低于 τ 返回「无」。新稿按实际计算写，并补上「没低于阈值只能说明更长」与「读数依赖周期相位」两句。", "照改写。"),
  ("M", "「τ = 0.5 由 Neurotoxin 提出、后续广泛采用」没有出处", "你们的 reorg 提纲已经写明：这句无证据，不写（提纲第 3.1 ¶4）。新稿只写「Neurotoxin 的设计目标是让后门持久」，该判断来自它的题目与摘要，<b>我没读过原文全文</b>。", "你若有 Neurotoxin 的 PDF，我再核；否则保持这一句。"),
  ("S", "阈值符号 τ → τ_ASR", "τ 在 2.1 里是本地步下标（NOTATION 冲突 7）。问题 2 决定写法。", "问题 2。"),
  ("M", "「良性客户端」的具体分组在 4.7", "<code>durability.py</code> 读的是 <code>local_benign_asr</code>（良性客户端本地 ASR）；具体哪组良性端在 4.7 的 ASR 定义里，所以这里只写 benign clients 并指向 4.7。", "")],
 P4_EN, P4_ZH))

# ---- P5 ----
P5_EN = ("A defense that filters uploads is also judged as a detector. Let $\\mathcal{B}$ be the set of benign clients and $\\mathcal{F}$ the set of clients that the defense flags as malicious. Then\n"
"\\mathrm{TPR}=\\frac{|\\mathcal{F}\\cap\\mathcal{M}|}{|\\mathcal{M}|},\\qquad \\mathrm{FPR}=\\frac{|\\mathcal{F}\\cap\\mathcal{B}|}{|\\mathcal{B}|}.\n"
"Here, $\\mathcal{M}$ is the set of malicious clients from Section 3.1, so the true positive rate (TPR) is the share of malicious clients that are flagged, and the false positive rate (FPR) is the share of benign clients that are flagged. The FPR has a second meaning besides detection accuracy, namely fairness. A defense that filters out an honest client with an unusual data distribution excludes this client from training, and the resulting model is less accurate for underrepresented groups [kairouz2021advances]. Under heterogeneity, an unusual distribution is the norm for benign clients. For the filtering defenses in this thesis, we therefore report how the FPR is distributed over benign clients and not only its mean (Section 5.3.3). For all other defenses, the primary metrics are the ASR and the clean accuracy.")
P5_ZH = ("过滤上传物的防御还要当作检测器来评判。设 ℬ 为良性客户端集合，ℱ 为防御标记为恶意的客户端集合。则 TPR = |ℱ∩ℳ|/|ℳ|，FPR = |ℱ∩ℬ|/|ℬ|。这里，ℳ 是前面（3.1 节）的恶意客户端集合，所以真阳性率（TPR）是被标记的恶意客户端占比，假阳性率（FPR）是被标记的良性客户端占比。FPR 除了表示检测准确度，还有第二层含义，即公平性。防御如果把数据分布特殊的诚实客户端过滤掉，这个客户端就被排除在训练之外，得到的模型对代表性不足的群体就更不准 [kairouz2021advances]。在异质性之下，分布特殊恰恰是良性客户端的常态。因此，对本文的过滤型防御，我们报告 FPR 在良性客户端上的分布，而不只是它的均值（5.3.3 节）。对其余所有防御，主要指标是攻击成功率与干净精度。")
cards.append(card("P5", "3.1 第五段：真阳性率与假阳性率", "现稿第 48–53 行；底稿 3.3；5.3.3（<code>sec:eval-detection</code>，图 <code>fig:benign-misjudgement</code>）", "旧稿：TPR 与 FPR 定义了检测能力……要强调 FPR 的双重意义，它不仅关乎检测准确性，也是公平性问题……因此本文把 FPR 视为主要评价指标而不是次要指标。", "",
 [("M", "旧稿「FPR 是主要评价指标」说宽了", "对不过滤的防御（边缘共享块、上传前加固、中位数）没有 TPR / FPR。你 12-03 定过：只限过滤类防御，其余用攻击成功率与干净精度。新稿照此限定。", ""),
  ("M", "「报告 FPR 的分布」有对应图", "5.3.3 的图 <code>fig:benign-misjudgement</code> 画的是被误判的良性客户端的经验分布（图注写明），所以这一句不是空头承诺。我核到图存在，没有逐点复核图中数字（那是 5.3.3 审读时的事）。", ""),
  ("S", "公式后补「Here」", "旧稿式后直接转入下一句，没有交代 ℳ；按你对往届论文风格的要求，式后逐个交代变量。", ""),
  ("M", "Kairouz 等一句我只见到摘要级要点", "与 2.7 页面的 M 项相同（你已选 abstract 写法）。本句只写「模型对代表性不足的群体更不准」，是对该书「公平性」开放问题的概括，未引更多。", "")],
 P5_EN, P5_ZH))

# ---- H ----
cards.append(card("H", "3.2、3.3 的改号与杂项清单（无英文；确认即可）", "<code>03_adversary.tex</code> 现状（346 行）；reorg 提纲第四节；<code>reviews/ch3-progress.md</code>",
 "<b>3.2 系统模型、3.3 威胁模型内容不动</b>（已审定稿）。要做的只有下面这些机械工作，我在你确认之后一起做：\n1. 现稿第 3 章实际有五节：形式化 / 工作流（含 3.2.1 指标）/ 系统模型 / 威胁模型 / 研究空白（只有一个标题，没有正文，第 344 行）。合并前两节成新 3.1（标签 <code>sec:backdoor-formal</code> 与 <code>subsec:metrics</code> 保留，4 章、5 章里的引用不用改）；<b>删掉空的「Research Gap」节</b>，研究空白与假设写在第 2 章末尾（2.9 尚在审读，<code>s29a1</code>）。\n2. 章标题：现在叫「Adversarial Model–Backdoor Attack in FL」，已不符合新内容，见问题 3。\n3. 未定义引用：<code>sec:adaptive</code>（3.3 的 Knowledge 末句，<code>s39f1</code> 的 T4 与问题 1 冲突，仍未决）。<code>\\label{sec:sys-local}</code> 无人引用，删。<code>s38f1</code> 的卡 S0 没有状态，请顺手点一下。\n4. 文字：第 53 行「this paper」→「this thesis」；<code>00_acronyms.tex</code> 删 MTA；04 第 93 行「aggregation periods R」与全书 cloud cycle 不一致，一并改。\n5. 符号：3.3 里冻结的特征提取器记作 F，与 2.1 的目标函数 F_i 重名（NOTATION 冲突 9），改成「冻结的主干」或 g_θ；你 12-04 说符号明细等你列，我先不动这一条，等你定。",
 "", []))

QS = [
 dict(id="Q1", title="问题 1：目标函数里把权衡系数 α 换成投毒率 ρ，可以吗？",
  why="<b>背景</b>：现稿的目标函数用 α 权衡「干净项」与「触发项」，但 α 在全书还有两个意思（Blended 的混合比例、2.6 里曾有的 PGD 步长），NOTATION 冲突 6。<b>三个办法</b>：(a) 换成投毒率 ρ，写成 (1−ρ)·干净 + ρ·触发。ρ 在 3.3 与第 4 章本来就是「每个样本被替换的概率 = 0.2」，在期望意义上就是这个权重，全书少一个符号（我倾向）；(b) 保留一个独立系数，改叫 λ（后门损失权重）。好处是不预设「权重 = 投毒比例」；坏处是又多一个符号，而且客户端实际训练里并没有这个系数；(c) 保留 α，把别处的 α 改掉。<b>注意</b>：(a) 与 SoK 的式子不完全相同，我没有原文核对。",
  opts=[dict(v="rho", t="(a) 换成 ρ（投毒率）", rec=True), dict(v="lambda", t="(b) 独立系数 λ"), dict(v="alpha", t="(c) 保留 α")]),
 dict(id="Q2", title="问题 2：持久性的阈值怎么写？",
  why="<b>背景</b>：现稿用 τ = 0.5，但 τ 在 2.1 里是 FedAvg 的本地步下标（NOTATION 冲突 7，2.1 你已定稿，不想动）。<b>三个办法</b>：(a) τ_ASR（带下标，读者一眼知道是攻击成功率的阈值，我倾向）；(b) 直接写 0.5 不设符号（只在一句里用，不需要符号）；(c) 另一个字母 γ。",
  opts=[dict(v="tau_asr", t="(a) τ_ASR", rec=True), dict(v="number", t="(b) 不设符号，直接写 0.5"), dict(v="gamma", t="(c) γ")]),
 dict(id="Q3", title="问题 3：第 3 章的章标题",
  why="<b>背景</b>：现在叫「Adversarial Model–Backdoor Attack in FL」，是旧内容（攻击与防御的综述、研究空白）的标题；新第 3 章只有形式化与指标、系统模型、威胁模型。<b>备选</b>：(a) “Formal Setting: Backdoor Attacks, System Model, and Threat Model”（直接说内容，我倾向）；(b) “Problem Formulation”；(c) “System and Threat Model”（把 3.1 看作这两节的前置，章名更短，但指标那节在名字里看不出来）。",
  opts=[dict(v="formal", t="(a) Formal Setting: Backdoor Attacks, System Model, and Threat Model", rec=True), dict(v="problem", t="(b) Problem Formulation"), dict(v="sysmodel", t="(c) System and Threat Model")]),
]
write(sys.argv[1] if len(sys.argv) > 1 else "data.js", cards, QS)
print(len(cards))
