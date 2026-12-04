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
