# 2.6.6（批归一化）与 2.6.7（对抗样本）要作者发的文献清单

2026-12-04 学术检索结果（WebSearch 标准模式；只核到书目信息与摘要级内容，**没有读全文**）。优先级：A = 没有它写不了；B = 有它更稳；C = 可不发。

| # | 文献 | 书目（检索核到的） | 用在哪一句 | 优先级 | 仓库现状 |
|---|---|---|---|---|---|
| 1 | Ioffe & Szegedy, *Batch Normalization*, ICML 2015 | PMLR 37:448–456；arXiv:1502.03167 | 2.6.6 开头：训练模式用当前批的均值方差、推理模式用运行统计量；γ β 可训练、运行统计量不是 | A | `main.bib` 没有 |
| 2 | Hsieh et al., *The Non-IID Data Quagmire of Decentralized Machine Learning*, ICML 2020 | arXiv:1910.00189 | 2.6.6：标签偏斜下各分区的批统计量差异大，BN 受损（检索摘要级：「各分区的批统计量差异显著」） | A | 没有 |
| 3 | BNGuard：Xu, Zhang, Hu, *On the Out-of-Distribution Backdoor Attack for FL* | arXiv:2509.13219（MobiHoc 2025，会议信息待核） | 2.6.6：服务器检查每个本地模型的 BN 运行统计量（摘要级：只用第一个 BN 层的运行统计量效果最好） | A | bib 有（`xu2025bnguard`）；`LITERATURE.md` 写「其余待核实」 |
| 4 | CCS：Cui et al., ICASSP 2026, pp.1061–1065 | DOI 10.1109/ICASSP55912.2026.11462193 | 2.6.6 / 2.6.7：对抗训练 + BN 统计量聚类 | A | bib 有但**作者名只有姓**（`Cui and Wang and Chen and Wang and Fu`）；`edge-native/LITERATURE.md` 2.2 有读原文 PDF 的摘录；发 PDF 可补全名字并逐句核 |
| 5 | Szegedy et al., *Intriguing properties of neural networks*, ICLR 2014 | arXiv:1312.6199（**检索没返回原文，书目来自记忆，要核**） | 2.6.7：对抗样本的定义（小扰动使分类出错） | A | 没有 |
| 6 | Goodfellow, Shlens, Szegedy, *Explaining and Harnessing Adversarial Examples*, ICLR 2015 | arXiv:1412.6572 | 2.6.7：线性解释；FGSM（一步） | A | 没有 |
| 7 | Madry et al., *Towards Deep Learning Models Resistant to Adversarial Attacks*, ICLR 2018 | （bib 有 `madry2018towards`） | 2.6.7：PGD 与对抗训练的 min-max 形式 | A | bib 有，仓库没有原文 |
| 8 | Wang et al., *Neural Cleanse*, IEEE S&P 2019, pp.707–723 | 检索核到作者与页码 | 2.6.7：「触发器可看作朝目标类的（近似最小）扰动」——提纲里这句需要出处 | A | 没有 |
| 9 | SAU：Wei et al., NeurIPS 2023 | bib 有（`wei2023sau`） | 2.6.7：共享对抗样本遗忘后门 | B（已有读全文摘录，`edge-native/LITERATURE.md`；不发也行） | bib 有 |
| 10 | I-BAU：Zeng et al., *Adversarial Unlearning of Backdoors via Implicit Hypergradient*, ICLR 2022 | arXiv:2110.03735 | 2.6.7：对抗遗忘的 minimax 形式；SAU 的前身 | B | 没有 |
| 11 | Weng, Lee, Wu, *On the Trade-off between Adversarial and Backdoor Robustness*, NeurIPS 2020 | 一作是 **Weng**（我第一次检索写成 Pang 是错的） | 2.6.7：提高对抗鲁棒性反而让后门更易植入（摘要级）——对「用对抗训练防后门」是必须交代的反方证据 | B | 没有 |
| 12 | Zizzo et al., *FAT: Federated Adversarial Training*, NeurIPS 2020 workshop SpicyFL | arXiv:2012.01791 | 2.6.7：联邦里做对抗训练不稳定（摘要级） | C | 没有 |
| 13 | Chen et al., *CalFAT*, NeurIPS 2022 | arXiv:2205.14926 | 2.6.7：标签偏斜下联邦对抗训练不稳（摘要级） | C | 没有 |
| 14 | TRADES：Zhang et al., ICML 2019 | bib 有（`zhang2019trades`） | 2.6.7：对抗训练的一个变体（仓库的 hardening 用了它） | C | bib 有 |
| 15 | Li et al., FedBN, ICLR 2021 | bib 有 | 核对 2.3 里已写的 FedBN 描述 | C（已写进 2.3，建议核一次） | bib 有 |

检索没做到的：Szegedy 2014 原文页面没返回；Hsieh 2020 的具体数字没取；没有查到「BN 统计量 + 个性化联邦学习的后门检测」的更多工作（BNGuard 的评估看起来是非个性化联邦学习）。

## 收到与核对（第 1 批，2026-12-04，作者上传 5 个文件）

| 文件 | 实际是什么 | 状态 |
|---|---|---|
| Intriguing properties of neural networks | Szegedy 等，arXiv:1312.6199v4（ICLR 2014），7 位作者：Szegedy、Zaremba、Sutskever、Bruna、Erhan、Goodfellow、Fergus | ✔ 全文 10 页已读 |
| Explaining and Harnessing Adversarial Examples | Goodfellow、Shlens、Szegedy，ICLR 2015（arXiv:1412.6572v3） | ✔ 全文 11 页已读 |
| Neural Cleanse | Wang 等，IEEE S&P 2019，pp.707–723 | 已读第 1–8 页（后门定义、与对抗攻击的区别、触发器逆向公式、检测）；第 9–17 页（缓解：过滤器 / 剪枝 / 遗忘）未读，需要时再读 |
| `PGD.pdf` | ⚠ **不是 Madry 等 2018**。实际是 Ilyas、Engstrom、Mądry，*Prior Convictions: Black-Box Adversarial Attacks with Bandits and Priors*，ICLR 2019（arXiv:1807.07978）——黑盒攻击论文，只在 2.1 节顺带写了 PGD 的更新式 | ✘ 不能当 PGD 与对抗训练的出处；已读第 1–7 页 |
| `BNGuard.pdf` | ⚠ **不是联邦学习的 BNGuard**。实际是 Qian、Xing、Wu，*BN-Guard: Batch-Normalization-Guided Activation Bounding for Reliable CNN Inference*，ICIC 2026，LNCS 16650 pp.157–168——防**硬件软错误**（比特翻转）的推理时容错方法，与后门 / 联邦学习无关 | ✘ 不能引；联邦学习的 BNGuard 是 Xu、Zhang、Hu，arXiv:2509.13219 |

仍要的：Madry 等 2018（arXiv:1706.06083）、BNGuard 的联邦学习版（arXiv:2509.13219）、Ioffe & Szegedy、Hsieh 等、CCS；B 类按需。

核到的、写 2.6.7 时要用的几点（均已对原文）：
- Szegedy 2014 §4.1：对抗样本 = 解 min‖r‖₂ s.t. f(x+r)=l, x+r∈[0,1]^m（目标标签 l；用盒约束 L-BFGS 近似）；§4.2：同一对抗样本常被不同结构 / 不同训练子集的模型同样误分类。
- Goodfellow 2015 §3–4：线性解释；FGSM η = ε·sign(∇ₓJ(θ,x,y))，‖η‖∞ < ε；§6：对抗训练目标 J̃ = αJ(θ,x,y) + (1−α)J(θ,x+ε·sign(∇ₓJ),y)，α = 0.5。
- Neural Cleanse §II：**后门攻击不同于对抗攻击**——对抗攻击是针对单张图的修改，同一个后门触发器却能让不同标签的任意样本都被判为目标类；后门要注入模型，对抗攻击不必改模型。§III–IV：触发器像「捷径」；翻转所有输入到目标类所需的最小扰动不大于触发器大小；逆向优化式 x′ = (1−m)·x + m·Δ，min ℓ(y_t, f(A(x,m,Δ))) + λ‖m‖₁；MAD 异常指数 > 2 判为被感染。
- ⚠ 因此提纲里「后门触发器可看作朝目标类的定向扰动」**不能不加限定地写**：只能写成「触发器的作用像一个对所有输入通用的、朝目标类的扰动，但与对抗样本不同，它是通过训练嵌进模型的」。
