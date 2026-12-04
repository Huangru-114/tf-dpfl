# 2.8 个性化作为隐式防御：对照原文的重审（2026-12-04）

> 节号说明：12-03 版节号 2.8；12-04 撤掉独立 2.4 后顺延为 2.7。原文：Qin 等（KDD 2023，`qin2023revisiting`，全文 13 页）与 Bad-PFL（ICLR 2025，`fan2025bad`，正文第 1–10 页 + 附录 B）。
> 审读页 `s28a1`：https://claude.ai/artifact/NaVCuCnCBpvaxZLoNEYoh4（slug `aebcd69c-7ece-4ddc-8a38-1263295c9953`，卡 A、P1、P2、P3、P3b、P4，问题 Q1–Q3；读回 `db_query` collection `review`，文档号前缀 `s28a1`）。
> 作者尚未审；**审过之前不改 tex**。下面是建议的英文稿（中文全译在审读页里）。

## 发现（对照原文）

**错 2 处**：① 「四种攻击、六种方法」有出处（Qin 摘要与结论：4 attacks × 6 pFL methods，FEMNIST 与 CIFAR-10，600 个实验），之前删错；② 「ASR 低于 30%」是 Bad-PFL 引言对 Qin 的转述，不是 Qin 的数（Qin：FedRep 低于 20% / 10%，ResNet-18 上 FedBN 低于 20%）。
**说过头 4 处**：Bad-PFL「攻破带防御的方法」（只测了 FedBN / FedRep 上四种稳健聚合，Sign 压到 24.13 / 20.32 但干净精度约 31 / 34）；人工触发器失效只是三个原因之一；Simple-Tuning 只用在 FedAvg 与 Ditto 上；表 21 没有 IBA / PFedBA 不设防的数，只能写「剩下」。
**该补 3 处**：Qin 的机制证据（图 6）；Bad-PFL 的冻结共享参数对照（表 12）；Qin 的 BN 发现（Fed-sta 与 Fed-para，待问题 1）。
**已核**：Bad-PFL 的 δ / ξ 结构与消融（表 4：去 δ 13.74 / 12.82，去 ξ 68.56 / 79.32），提纲里「要对着原文核」一条可以写。

## 建议英文稿（待作者审）

### ¶1 Qin 等

Personalization may provide a defense without any additional mechanism. Qin et al. [qin2023revisiting] carried out the first systematic study of the robustness of personalized FL against backdoor attacks. They tested four black-box attacks, in which the attacker can only change the training data of its own client. The triggers are edge-case samples, a BadNets patch, a blended image, and a sinusoidal signal (SIG). Each attack was run against six personalized methods on FEMNIST and CIFAR-10, in a total of 600 experiments. A single adversarial client took part in training once every ten rounds, and for three of the attacks half of its training samples carried the trigger. The authors report a clear difference between two kinds of methods. Methods that share the full model, namely fine-tuning, Ditto, and FedEM, gave no clear gain over plain FedAvg. pFedMe was more robust than the others in this group, but the authors still call it vulnerable. Methods that keep part of the model private were much more robust. On CIFAR-10 with ResNet-18, FedBN, which keeps the batch-normalization layers private, held the attack success rate of all four attacks below 20%. FedRep, which keeps the classification head private, held it below 20% for the blended trigger and below 10% for the others. The authors also propose Simple-Tuning, in which each client re-initializes the classification head of a finished model and retrains it on its local data for ten epochs. Applied to FedAvg and Ditto models, it lowered the success rate of BadNets and the blended trigger by 56.6 percentage points on average, but it did not remove the backdoor completely.

### ¶2 机制

Two experiments point to where the protection comes from. Qin et al. visualized the features that the shared feature extractor of FedRep produces for the training samples of four benign clients and the attacker. The backdoored samples gather in a single cluster of their own, which shows that the shared part has learned the backdoor. The authors conclude that the robustness of FedRep comes from the private classification heads. These heads are trained only on clean local data and never learn the mapping from backdoor features to the target label. Fan et al. [fan2025bad] tested the same explanation on FedBN and FedRep. When the shared parameters are frozen and only the private parameters are fine-tuned on a mix of triggered and clean data for one epoch, the attack success rate of Neurotoxin and PGD-Bkd rises to between 96.01 and 98.72%. On models that were trained without any attack, it stays near 10%. Both studies therefore describe one mechanism. The backdoor is embedded in the shared part of the model, and the private part does not adapt to it unless it is trained on triggered data, which a benign client never does. A trigger that needs no such training would avoid this protection, and this is what Bad-PFL attempts.

### ¶3 Bad-PFL 的设计

Bad-PFL [fan2025bad] attacks this protection directly. Its authors name three reasons why earlier attacks fail against personalized FL. First, with full model sharing, a regularization term that keeps the personalized model close to the global one does not carry the backdoor over by itself. In their test, the global models reached 90 to 95% attack success and the personalized models only 69 to 80%, and removing the regularization lowered the latter to about 10 to 14%. Second, with partial sharing, the private parameters stay dormant, as described above. Third, the backdoor is diluted when the personalized model is trained further on clean data, or when the server selects the attacker only rarely. Bad-PFL answers all three with one idea. Instead of a trigger that the model has to be taught, it uses features that the target class already has in natural data. A generator, which is a small encoder-decoder network, takes an image x and produces a perturbation δ that makes the model see more of the target class. A second perturbation ξ, obtained from one gradient-sign step that increases the loss of the true label, disturbs the features of the true class. The trigger is the sum δ + ξ, and each part is limited to 4/255 per pixel. Benign clients train on natural data of the target class, so their personalized models learn these features as well, and clean local training reinforces them instead of erasing them. The generator and the global model are also trained in alternation, so each adapts to the other. In an ablation on FedBN and FedRep, removing δ lowers the attack success rate from 82.22 and 97.95% to 13.74 and 12.82%, and removing ξ lowers it to 68.56 and 79.32%.

### ¶3 续 Bad-PFL 的结果

The experiments of Fan et al. cover CIFAR-10, SVHN, and CIFAR-100 with 100 clients, ten of them compromised, and 1000 rounds. On CIFAR-10, Bad-PFL reaches an attack success rate of at least 80% on all seven training methods in the study, which are FedAvg and six personalized methods. It reaches 97.95% on FedRep and 82.22% on FedBN, where the strongest of six earlier attacks reaches 28.41% and 59.48%. Fine-tuning on local data for 15, 30, and 45 steps leaves 97.31, 97.76, and 97.01% on FedRep. Simple-Tuning leaves 88.82%, compared with 49.31% for IBA and 42.36% for PFedBA. Among four robust aggregation rules tested on FedBN and FedRep, only sign-based gradient quantization lowered the success rate below 25%, and it cut the clean accuracy to about 31 and 34%. The median rule left 50.52 and 77.21%.

### ¶4 两条结论

Two conclusions follow, and both shape the rest of this thesis. First, the robustness that personalization provides is conditional and not structural. It was measured against triggers that the benign clients never see, and it fails against a trigger built from features that their own data already contain. It also depends on the data. Qin et al. found that FedBN loses much of its protection when the data are IID across clients, and on ResNet-18 it showed no defensive effect in that case. A claim that personalization is a defense must therefore state which triggers and which data splits it covers. Second, the evaluation has to be done on the personalized models. In the study of Fan et al., Neurotoxin and PGD-Bkd reached 90 to 95% attack success on the global model but only 69 to 80% on the personalized models of FedProx, Ditto, and pFedMe. The global model is not what a client uses at inference, so its success rate does not describe the clients. We therefore report the attack success rate on the personalized model of each client (Section 3.1). A defense that lowers the success rate of the global model but leaves some personalized models fully compromised is ineffective.

## 原文口径提醒

- Bad-PFL 的指标是「over triggered samples … personalized models … test sets」，论文没说是否排除目标类；本文口径只数非目标类（CLAUDE.md 陷阱 22）。引用时写「原文口径」，不与第 5 章数字并排比较。
- Bad-PFL 正文与附录 B.1 对第三种配置（未受攻击的模型）的微调数据说法不一致（正文 similarly to the second；附录 solely on clean data）→ 稿中不写微调用的数据。
- 从图上目测、没有表格数字的（Qin 附录 A3 里 FedRep 在 ResNet-18 的 Blended 约 50%；ConvNet 上 FedBN 曲线较高）一律不进正文。
- `main.bib` 缺：pFedMe、FedEM、IBA、PFedBA、BAERASER 的条目；Qin 与 Bad-PFL 条目已有。

## 待作者决定

Q1 是否写 Qin 的 BN 发现（倾向：在 ¶2 加一句，只写观察）；Q2 数字写文字还是做小表（倾向：文字留四个数、其余做表）；Q3 稳健聚合那句放 2.8 还是 2.6（倾向：留 2.8）。
