# 第 6 章英文拟稿（o6b1；2026-12-05；tex 未改）

> 节号取自 2026-12-05 编译的 PDF，写进 tex 时一律用 `\cref`。数字全部取自第 4、5 章。
> 每段之间用 `---` 分隔（守卫 `tests/test_thesis*` 的格式约定）。

## 章导读（三句）

Chapter 5 measured how the backdoor of Bad-PFL behaves in a three-tier personalized system and how the defenses fare against it. This chapter first answers the three research questions (Section 6.1). It then discusses what the results mean for where a defense has to act (Section 6.2), states the limits of the study (Section 6.3), lists the contributions (Section 6.4) and the directions for future work (Section 6.5), and returns to ethics and sustainability (Section 6.6).

---

## 6.1　RQ1（植入、扩散、衰减）

\textbf{RQ1: How is an optimized personalized backdoor implanted in, spread across, and lost from a three-tier system?} Bad-PFL saturates the benign clients of the attacker edge as soon as poisoning starts, at every stage of training that we tried (Section 5.1.2). It reaches the victim edges through cloud aggregation in a sawtooth pattern. Each aggregation injects 0.13 to 0.27 of attack success rate, and training inside an edge washes out 0.11 to 0.22 before the next one, so the value at the end of each cycle rises until it saturates (Section 5.1.3). After the attackers stop, the backdoor takes 32 effective rounds on average to fall below 0.5 in the hierarchical system and 40 in the flat one. About 105 to 150 rounds after the stop, about 0.15 to 0.17 of the excess over the trigger floor at the stop remains in the victim edges, and the flat system decays in the same way (Section 5.1.4).

---

## 6.1　RQ2（边缘能看到什么）

\textbf{RQ2: What can an edge server observe about the backdoor, and when can it intervene?} In our setting the edge has no detection advantage over the cloud. With dispersed attackers, the edge view and the global view separate attackers equally well, for example with an AUROC of 0.78 and 0.77 for the weight norm on the institution-style partition. With concentrated attackers, the view of the edge is worse (0.65 against 0.79), because the attackers contaminate the comparison pool of their own edge (Section 5.2). The best signal is the change in the batch-normalization statistics of an upload (AUROC 0.90 to 0.91 under dispersed placement). An attacker could in principle forge it, because these statistics do not enter the model of any victim. We inferred this from the code and did not test it. A defense therefore has to act from the first round, before cloud aggregation, and without relying on recognizing attackers inside an edge (Section 4.3.1).

---

## 6.1　RQ3（边缘侧防御）第一段：边缘共享块

\textbf{RQ3: Which edge-side defenses limit the spread of the backdoor, under which conditions, and at what cost?} Edge-shared blocks keep the last residual blocks of each edge from reaching the cloud, and they are the most effective defense that we tested. With concentrated attackers and one block kept in the edge, the attack success rate in the victim edges falls from 0.996 to 0.281 at an accuracy cost of 0.002, without extra computation and with about a quarter of the body uploaded (Section 5.3.1). Keeping two blocks gives 0.046 at a cost of 0.010. The protection belongs to the edge and not to the client. An edge with a single attacker stays at 0.93 to 1.00, and with dispersed attackers the attack success rate of all benign clients only falls from 0.986 to 0.956. The benign clients of the attacker edge are not protected either (0.988).

---

## 6.1　RQ3 第二段：加固与检测类对照

Pre-upload hardening lowers the attack success rate of the victim edges by 0.41 on average, with reductions of 0.48, 0.52 and 0.23 in the three seeds, at an accuracy cost of 0.012 and 3.7 GPU hours per run (116 percent more training time). It does not reach the attacker edge (0.982), and under dispersed placement it was run with one seed (0.713, at an accuracy cost of 0.030). Among the comparators, reference filtering is the only defense that lowers the attack success rate in the attacker edge (to 0.781), but its accuracy cost slightly exceeds the limit (0.021) and it weakens as the backdoor feeds back into the scores (Section 5.3.3). Together with edge-shared blocks it gives the lowest attack success rate of all in the victim edges (0.184). Statistics clustering protects only part of the seeds in the flat setting, adversarial training makes the training collapse, and the coordinate-wise median has almost no effect in a test that is not fair at this size (Sections 5.3.3, 5.3.4 and 5.4). No defense protects every group of clients.

---

## 6.2　讨论 ①：杠杆在哪里

\textbf{Where the leverage lies.} The injection--washing decomposition places the defenses on one scale. Edge-shared blocks and pre-upload hardening act on the injection, and the detection-based comparators act earlier, on what enters an edge model (Section 4.2). Each of them lowers the attack success rate in the victim edges only when the attackers sit in one institution. Two cases remain open. In the attacker edge, and with attackers in every edge, the problem has the shape of a flat personalized system, because no clean edge is left to protect. Fan et al. report that the defenses they tested lose against Bad-PFL in a flat setting (Section 2.8). One attacker that trains the last block is enough to break the protection of its own edge (Figure 5.8). The leverage of an edge server therefore lies at the institutional boundary, in what leaves the institution, and this holds for the placements that we tested.

---

## 6.2　讨论 ②：抑制，不是清除

\textbf{Suppression, not removal.} With edge-shared blocks the victim edges keep an attack success rate of 0.27 to 0.41, and the white-box probe shows that this is backdoor that was transmitted and not a trigger that fails to transfer (Section 5.3.1). With hardening, the benign clients of all edges stay at 0.65, far above the trigger floor of 0.06 to 0.10 (Section 5.3.2). A defense that acts at the boundary limits the spread. It does not clean an institution that is already poisoned. Concentrated placement corresponds to one compromised institution, and we consider this a realistic threat for institutions that share a model, but our experiments do not show how often it occurs.

---

## 6.2　讨论 ③：两个假设说明了什么

\textbf{What the hypotheses amount to.} Hypothesis 1 expected that clients under one edge are more alike and that an edge detector would therefore beat a cloud detector. The premise holds, but only mildly in the main partition (the distance within an edge is 0.79 of the distance between edges, Section 4.6), and the edge view gave no advantage (Section 5.2). We take Hypothesis 1 as not supported for edges that are only mildly homogeneous and for attackers that do not adapt. Whether a more homogeneous partition would change this remains open for the scores of Section 5.2. Hypothesis 2 expected that an attack that begins late is harder to implant. The rank correlation between the start of the attack and the peak that reaches the victim edges was $-0.07$ on average, so we take Hypothesis 2 as not supported for the victim edges. For the attacker edge the test could not decide, because that edge was saturated at every start (Section 5.1.2). The absence of a dependence on the stage of training is what requires a defense to be on from the first round.

---

## 6.2　讨论 ④：与已有工作的关系

\textbf{Relation to earlier work.} Qin et al. found that methods that keep part of the model private resist ordinary backdoor attacks (Section 2.8). Our baseline agrees with the limit of this finding, because FedRep reaches 0.996 against Bad-PFL. Edge-shared blocks can be read as the same idea applied between the edge and the cloud, since a part of the model stays out of the average that crosses the boundary. CCS and BNGuard detect attackers from batch-normalization statistics in flat systems (Section 2.6.6). In the flat setting, clustering on these statistics lowered the attack success rate by 0.523 on average over five seeds, with large differences between the seeds (Section 5.3.3). SHIELD and Al-Maslamani et al. also assume that the edge servers are trustworthy, as we do (Section 2.9). FoggyTrust relies on the clients of a group being alike, and our result for Hypothesis 1 shows that this premise should be checked before it is relied on (Section 2.9).

---

## 6.2　讨论 ⑤：会适应的攻击者会怎么做

\textbf{What an adaptive attacker would do.} We did not test attackers that know the defense, and this paragraph only sets out what each defense invites. Against edge-shared blocks, an attacker can concentrate the poisoning on the last blocks. The experiment with attackers in 9 and 1 clients (Figure 5.8) is the closest evidence, because a single attacker that trains the last block breaks the protection of its edge. Against reference filtering, an attacker can forge the batch-normalization statistics of its uploads, because these statistics do not enter any victim model, which we inferred from the code (Section 4.3.1). Against hardening, an attacker can craft a trigger that stays effective after adversarial unlearning. Attacks that poison only critical layers~\cite{LP2024} and triggers that stay effective after unlearning~\cite{Zhang2023A3FL} have been proposed.

---

## 6.2　讨论 ⑥：离线读数不能预测在线效果

\textbf{Offline readings do not predict online effects.} Before the training runs we did two analyses on frozen models, and both read differently online. The offline screening of hardening found no configuration that cut the injection by half at an accuracy cost below 0.02 (Section 5.3.2), while online the chosen configuration lowered the attack success rate by 0.41 at a cost of 0.012. Without discarding uploads, the reference scores separated attackers with an AUROC of 0.847 to 0.999, but once uploads were discarded the attack success rate in the victim edges only fell to 0.536 (Section 5.3.3). Offline analyses are therefore suited to choosing candidates and not to predicting the effect of a defense.

---

## 6.2　讨论 ⑦：一个机构能做什么

\textbf{What an institution can do.} For an institution that fears that another institution in the system is compromised, keeping the last residual block at the edge is the cheapest protection that we found. It needs no computation and costs 0.002 in accuracy, but it does not help the compromised institution itself. For an institution that fears attackers in every institution, none of the defenses that we tested is enough, and a defense inside the edge is needed.

---

## 6.3　局限（一）：饱和与评估口径

\textbf{Saturation.} Bad-PFL pushes the attack success rate to about 1.0 in the undefended runs. Differences between defenses are compressed near the ceiling, which is why we added the trigger margin (Section 4.7). Pre-upload hardening has no run without poisoning in the same setting, so we can say that it suppresses the backdoor but not that it removes it.

\textbf{Evaluation.} We evaluate every client on its current personalized model. The last-trained personalized model is reported as a secondary column and gives a higher clean accuracy, so absolute accuracies are underestimated, while the difference between a defense and its control is not affected (Section 4.7). With edge-shared blocks the cloud holds no complete model, so only personalized metrics exist. We evaluate on the local distribution of each client, which may understate the value of sharing across edges for classes that are rare locally.

---

## 6.3　局限（二）：范围与证据

\textbf{Scope.} The study covers one dataset (CIFAR-10), one network (ResNet-10), one personalization method (FedRep), one main attack (Bad-PFL) and one topology of four edges with 25 clients each. Each edge holds about 9,400 training images, which may understate the value of cross-edge sharing for institutions with less data. The edge servers are trusted and the attackers do not adapt. The clients of an edge are only mildly alike in the main partition. We tested no other attack.

\textbf{Evidence.} The main results rest on three seeds, and the bars show the minimum and the maximum, so small effects cannot be resolved. For example, the accuracy retained by keeping one block instead of four differs from the limit of 0.02 by less than the spread between the seeds. Several results rest on one seed: hardening under dispersed placement, the offline screening, the offline reference scores and the feedback loop of filtering (Section 5.3). The test of Hypothesis 2 has five starting points per seed. Hardening was run online in one configuration, so the results do not say whether stronger settings would reach the goal. As stated at the start of Chapter 5, some thresholds were written after the first data had been seen. Our implementation was checked against the official Bad-PFL code and deviates from it in ten deliberate points (Section 4.5).

---

## 6.4　贡献（三条，不带数字）

This thesis makes three contributions.

1. It measures how an optimized personalized backdoor is implanted in, spreads across and fades from a three-tier personalized system, and it describes the spread as a balance between what each cloud aggregation injects and what local training washes out.
2. It shows that, in this setting and for attackers that do not adapt, an edge server has no detection advantage over the cloud, and that the best signal per upload could be forged.
3. It compares two edge-side defenses with detection-based comparators and baselines on one scale, and it states for each the conditions under which it works and what it costs. Keeping the last residual block in each edge is effective when the attackers sit in one institution, and pre-upload hardening is only partly effective at a high compute cost.

---

## 6.5　未来工作（五个方向）

Five directions follow from our findings.

1. \emph{Adaptive attackers.} Test the three strategies of Section 6.2: poisoning concentrated on the last blocks, forged batch-normalization statistics against reference filtering, and triggers that stay effective after unlearning.
2. \emph{Weaker attacks and fairer baselines.} BadNets, Blended and DBA, and the coordinate-wise median with more uploads per aggregation (a participation rate of 0.2).
3. \emph{Stronger and more varied hardening, and combinations.} Hardening that is stronger than the setting that we tested, hardening after each edge round so that it can reach the attacker edge, and a combination with edge-shared blocks, since the two act on different terms of the decomposition.
4. \emph{Dual-boundary protection.} Combine isolation before the upload with a persistent, locally sanitized inference model after the download, in the manner of FeatShield~\cite{Tan2025FeatShield} or PFL-ALP~\cite{Jiang2025PFLALP}, to protect the benign clients inside a compromised institution.
5. \emph{Broader settings.} More datasets, networks, personalization methods, topologies and data-scarce institutions, a relaxation of the trusted-edge assumption through verifiable edge aggregation such as RaSA~\cite{RaSA2025}, and defenses inside the edge for the case in which every institution hosts attackers.

---

## 6.6　伦理与可持续性，以及章末收束

Our findings could help an attacker in two places: the batch-normalization statistics of an upload can be forged, and edge-shared blocks may invite attacks on the last block. Neither needs new attack code and both guide the design of defenses, so we report them (Section 1.6). With respect to fairness, the defenses that we prefer exclude no participant, whereas filtering discards a disproportionate share of the benign uploads of institutions with atypical data (Figure 5.15). With respect to compute, edge-shared blocks add no computation, whereas hardening needs about 3.7 GPU hours per run and more than doubles the training time.

In short, the leverage of an edge server lies at the institutional boundary. It can limit what leaves a compromised institution, and with the defenses that we tested it can neither clean that institution nor protect a system in which every institution hosts attackers.

---

