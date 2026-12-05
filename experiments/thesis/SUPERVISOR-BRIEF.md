# 项目实验简报 / Experiment brief（2026-12-05；给导师）

**题目 / Topic**：Backdoors in Hierarchical Personalized Federated Learning —— 一个优化型触发器如何在机构之间扩散，边缘服务器能做什么。
All numbers below come from Chapters 4–5 of the thesis draft; ASR = attack success rate (benign clients, personalized models, mean of the last 10 evaluations, mean of 3 seeds unless stated).

---

## 中文

**设定**　CIFAR-10、ResNet-10、FedRep 个性化；1 个云服务器 + 4 个边缘服务器 × 每边缘 25 个客户端；10 个恶意客户端（Bad-PFL，投毒率 0.2）；300 个有效轮；3 个种子（42–44）；每个运行固定 4 核时逐位可复现。TensorFlow 重实现，对照官方代码找出 24 处差异，修正 14 处，有意保留 10 处。

**五个主要发现**

1. **植入**：攻击者所在边缘的良性客户端一开始投毒就饱和，与训练阶段无关（起点从第 20 到第 180 个有效轮，高出触发器底线 0.61–0.96）。触发器底线本身很低（0.04–0.10）。
2. **扩散是锯齿**：后门只经云聚合进入干净边缘。每次聚合灌入 0.13–0.27，边缘内训练在下一次聚合前洗掉 0.11–0.22，净值为正，受害边缘从 0.03–0.08 升到 0.85–0.98。
3. **衰减**：攻击者停止后，ASR 降到 0.5 以下平均需要 32 个有效轮（分层）/ 40（不分层）；105–150 轮后仍剩停止时超出底线部分的约 0.15–0.17；分层并不比不分层更持久。
4. **边缘没有检测优势**：分散布点下边缘视角与全局视角的 AUROC 相同（权重范数 0.78 对 0.77）；集中布点下边缘视角更差（0.65 对 0.79），因为攻击者污染了自己边缘的比较池。最好的信号是上传的批归一化统计量的变化（AUROC 0.90–0.91），但攻击者原则上可以免费伪造它（从代码推断，**未测**）。
5. **防御**（目标：ASR 降 ≥ 0.5，精度代价 ≤ 0.02）：

| 防御 | 受害边缘 ASR | 攻击者边缘 | 分散布点 | 精度代价 | GPU 小时 / 运行 |
|---|---|---|---|---|---|
| 不设防 | 0.996 | 0.999 | 0.986 | — | 0 |
| 边缘层坐标中位数 | 0.976 | 1.000 | 0.950 | 0.002 | ≈ 0 |
| 云层坐标中位数 | 0.935 | 0.998 | 0.991 | 0.001 | ≈ 0 |
| **边缘共享块（B = 1，最后一个残差块不上云）** | **0.281** | 0.988 | 0.956 | 0.002 | 0 |
| 上传前加固（SAU） | 0.587 | 0.982 | 0.713（单种子） | 0.012 | 3.7 |
| 参照过滤（边缘干净集） | 0.536 | 0.781 | 0.607 | 0.021 | 0.24 |
| 过滤 + B = 1 | 0.184 | 0.800 | 0.622 | 0.015 | 0.24 |

块数扫描（集中布点）：B = 2 → 0.046（精度代价 0.010，上云 6.3%）；B = 4 → 0.027（精度代价 0.022，超限，上云 0.04%）。B = 1 上云约 25%。

**一句话结论**　边缘服务器的杠杆在机构边界（控制什么离开机构），而不在检查单个更新。防御只在「攻击者集中在一个机构」时保护其他机构；一个攻击者就足以破坏所在边缘的保护，分散布点下几乎失效，攻击者所在边缘得不到保护。

**结论可信度**

- **强**：灌入—洗掉的锯齿（三个种子、五个格子一致）；B = 1 对集中布点有效（三个种子 0.331 / 0.197 / 0.315，白盒探针排除「触发器没传过去」）。
- **中**：衰减（用的是旧划分；预注册规则把这一格留给我们判断）；边缘无检测优势（只在轻度同质的划分上测，TV 比 0.79）。
- **弱**：假设 2「晚开始更难植入」的检验（每个种子仅 5 个起点，攻击者边缘饱和）；**加固**（平均降 0.41 < 目标 0.5，三个种子 0.48 / 0.52 / 0.23，分散布点只有 1 个种子且精度代价 0.030 超限；训练时间 +113–122%；只在线上跑了一个配置）；参照过滤（降幅 0.46、精度代价 0.021，两项都略未达标；离线 AUROC 0.85–0.999，在线只降到 0.536；反馈回路只有单种子；更同质划分上冷启动死锁，无结论）。
- 统计量聚类与对抗训练只在不分层设定做，与主设定不可比；CCS 官方代码跑不起来，我们照意图复现。

**尚未做的实验**　① 自适应攻击者（知道最后一块不上云）；② 较弱基线攻击（BadNets、Blended、DBA）；③ 公平的边缘中位数（参与率 0.2）；④ 阶段一（官方代码复现）的数字尚未写入论文；⑤ 更强 / 更频繁的加固（每个边缘轮之后加固是唯一可能触及攻击者边缘的做法）；⑥ B = 2 的威胁边界与分散布点；⑦ 更同质划分上的检测检验；⑧ 第二个数据集 / 网络 / 个性化方法 / 拓扑。目前只有一个数据集、一个网络、一种方法、一种主攻击、一个拓扑。

**需要导师定的事**

1. **加固怎么定位**：作为「提出的防御」，还是「部分有效 / 未达标的结果」？（它没有达到自定目标；离线筛选没有任何候选达标，但在线精度代价低于离线预测。）
2. **B = 1 还是 B = 2 做主推**：B = 2 同样达标且效果更强，但只有 B = 1 做过威胁边界、分散布点与白盒探针。
3. **补哪些实验**：①–③ 按原计划应在 12-06 前接通（这是计划里自己定的内部时间盒，可以调整）；⑤–⑥ 是否做；⑧ 是否做，还是写进局限。
4. **论文结构**：现在是 6 章，综合讨论并入第 6 章（Discussion and Conclusions）；是否需要独立的讨论章。

**论文进度**　第 1–5 章已写，第 2 章定稿；第 6 章英文稿在审；摘要（中 / 瑞典语）与附录 A 已有草稿；符号表、致谢、个人信息待填。

---

## English

**Setting**　CIFAR-10, ResNet-10, FedRep personalization; one cloud server + 4 edge servers × 25 clients; 10 malicious clients (Bad-PFL, poisoning ratio 0.2); 300 effective rounds; 3 seeds (42–44); bit-reproducible with exactly 4 CPU cores per run. TensorFlow reimplementation checked against the official code: 24 differences found, 14 resolved, 10 kept deliberately.

**Five main findings**

1. **Implantation.** Benign clients of the attacker edge saturate as soon as poisoning starts, at every stage of training (start points from effective round 20 to 180; peak 0.61–0.96 above the trigger floor). The trigger floor itself is low (0.04–0.10).
2. **Spread is a sawtooth.** The backdoor enters clean edges only through cloud aggregation. Each aggregation injects 0.13–0.27 of ASR, training inside an edge washes out 0.11–0.22 before the next one, the net is positive, and the victim edges rise from 0.03–0.08 to 0.85–0.98.
3. **Decay.** After the attackers stop, ASR takes 32 effective rounds on average (hierarchical) / 40 (flat) to fall below 0.5; about 0.15–0.17 of the excess over the floor remains after 105–150 rounds; the hierarchy does not prolong it.
4. **No detection advantage at the edge.** With dispersed attackers the edge and global views separate attackers equally (weight-norm AUROC 0.78 vs 0.77); with concentrated attackers the edge view is worse (0.65 vs 0.79) because the attackers contaminate their own edge's comparison pool. The best signal, the change in uploaded batch-normalization statistics (AUROC 0.90–0.91), could in principle be forged at no cost (inferred from the code, **not tested**).
5. **Defenses** (goal: ASR down by ≥ 0.5, accuracy cost ≤ 0.02):

| Defense | Victim edges | Attacker edge | Dispersed | Accuracy cost | GPU h / run |
|---|---|---|---|---|---|
| No defense | 0.996 | 0.999 | 0.986 | — | 0 |
| Median, edge layer | 0.976 | 1.000 | 0.950 | 0.002 | ≈ 0 |
| Median, cloud layer | 0.935 | 0.998 | 0.991 | 0.001 | ≈ 0 |
| **Edge-shared block (B = 1)** | **0.281** | 0.988 | 0.956 | 0.002 | 0 |
| Pre-upload hardening (SAU) | 0.587 | 0.982 | 0.713 (one seed) | 0.012 | 3.7 |
| Reference filtering | 0.536 | 0.781 | 0.607 | 0.021 | 0.24 |
| Filtering + B = 1 | 0.184 | 0.800 | 0.622 | 0.015 | 0.24 |

   Block sweep: B = 2 → 0.046 (cost 0.010, 6.3% uploaded); B = 4 → 0.027 (cost 0.022, above the limit, 0.04% uploaded); B = 1 uploads about 25%.

**Takeaway.** The leverage of an edge server lies at the institutional boundary (what leaves the institution), not in inspecting individual updates. Defenses protect other institutions only when the attackers sit in one institution; a single attacker breaks the protection of its own edge, the protection nearly vanishes under dispersed placement, and the attacker edge itself is not protected.

**How far the conclusions can be trusted.**
*Strong*: the sawtooth (consistent over three seeds and five cells); B = 1 under concentrated placement (0.331 / 0.197 / 0.315 in the three seeds; a white-box probe rules out a non-transferring trigger).
*Medium*: decay (measured on an older partition; the pre-registered rule left this cell to our judgment); no edge detection advantage (tested only on mildly homogeneous partitions, TV ratio 0.79).
*Weak*: the test of Hypothesis 2 (only five starting points per seed; attacker edge saturated); **hardening** (mean reduction 0.41 < goal 0.5; 0.48 / 0.52 / 0.23 per seed; dispersed placement has one seed and an accuracy cost of 0.030 above the limit; only one configuration was run online); reference filtering (reduction 0.46 and accuracy cost 0.021, slightly below both goals; offline AUROC 0.85–0.999 but only 0.536 online; the feedback loop rests on one seed; cold-start deadlock on the more homogeneous partition, no conclusion).
Statistics clustering and adversarial training were run in a flat setting only and are not comparable; the official CCS code does not run, so we followed its intent.

**Not yet done.** (1) An adaptive attacker that knows the last block stays local; (2) weaker baseline attacks (BadNets, Blended, DBA); (3) a fair edge-layer median (participation rate 0.2); (4) the phase-1 reproduction numbers (official code) are not yet in the thesis; (5) stronger or more frequent hardening (hardening after every edge round is the only candidate that could reach the attacker edge); (6) B = 2 on the threat boundary and under dispersed placement; (7) the detection test on the more homogeneous partition; (8) a second dataset / network / personalization method / topology. Currently: one dataset, one network, one method, one main attack, one topology.

**Decisions needed from the supervisor.**
1. **How to position pre-upload hardening**: a proposed defense, or a partial / below-goal result? (It misses the goal; no offline candidate met it, but the online accuracy cost was lower than the offline prediction.)
2. **B = 1 or B = 2 as the headline**: B = 2 also meets the goal with a stronger effect, but only B = 1 has the threat-boundary, dispersed and white-box tests.
3. **Which experiments to add**: (1)–(3) were planned to be wired by 6 December (an internal time box set in the plan, adjustable); whether to do (5)–(6); whether to do (8) or state it as a limitation.
4. **Thesis structure**: six chapters now, with the discussion folded into Chapter 6 (Discussion and Conclusions); is a separate discussion chapter wanted?

**Thesis status.** Chapters 1–5 written (Chapter 2 approved); Chapter 6 draft under review; abstracts (English / Swedish) and Appendix A drafted; nomenclature, acknowledgments and personal details outstanding.

---

出处与核对：见 `SUPERVISOR-BRIEF-SOURCES.md`（每条信息的出处、仓库里的记录值、核对方式）；群里发送的版本：`brief-chat/brief-zh.txt`、`brief-chat/brief-en.txt`。
