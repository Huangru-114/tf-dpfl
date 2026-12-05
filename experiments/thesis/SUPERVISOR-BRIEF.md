# 项目实验简报 / Experiment brief（2026-12-05；给导师）

**题目 / Topic**：Backdoors in Hierarchical Personalized Federated Learning —— 一个优化型触发器如何在机构之间扩散，边缘服务器能做什么。
数字全部取自论文草稿第 4–5 章；出处与核对见 `SUPERVISOR-BRIEF-SOURCES.md`。群里发送的版本：`brief-chat/brief-zh.txt`、`brief-chat/brief-en.txt`。

---

## 中文

**先说几个词**

- **攻击成功率**（ASR）：加了触发器的图片被模型判成攻击者指定类别（目标类）的比例，越低越好。除非另说，指没有攻击者的良性客户端、三个种子的均值。
- **受害边缘**：没有攻击者的 3 个边缘服务器。**攻击者所在边缘**：恶意客户端所在的那个边缘。
- **集中布点**：10 个恶意客户端全在 1 个边缘。**分散布点**：分在 4 个边缘（3 / 3 / 2 / 2）。
- **触发器底线**：不投毒时，仅靠触发器本身（它是一种对抗扰动）也会让一部分图片被判成目标类，约 0.04–0.10。它是后门之外的自然基线，用来判断攻击成功率里有多少真是后门。
- **有效轮**：一个边缘轮算一个有效轮；300 个有效轮 = 60 个云轮 × 每个云轮 5 个边缘轮。
- **精度代价**：防御使干净精度比不设防时下降多少。
- **目标**（论文统一口径）：攻击成功率降低 ≥ 0.5，且精度代价 ≤ 0.02。

**设定**　CIFAR-10、ResNet-10、FedRep（一种个性化联邦学习方法：最后的分类层各客户端私有）；1 个云服务器 + 4 个边缘服务器 × 每个边缘 25 个客户端；10 个恶意客户端（Bad-PFL，一种针对个性化联邦学习的后门攻击，投毒率 0.2）；300 个有效轮；3 个种子（42–44）；每个运行固定 4 核时逐位可复现。

**四个主要发现**

1. **植入**：攻击者一开始投毒，所在边缘的良性客户端立刻饱和，与训练阶段无关（起点从第 20 到第 180 个有效轮，高出触发器底线 0.61–0.96）。
2. **扩散是锯齿**：后门只经云聚合进入干净边缘。每次聚合灌入 0.13–0.27 的攻击成功率，边缘内训练在下一次聚合前洗掉 0.11–0.22，净值为正，受害边缘从 0.03–0.08 升到 0.85–0.98。
3. **衰减**：攻击者停止后，攻击成功率降到 0.5 以下平均需要 32 个有效轮（不分层 40）；105–150 轮后仍剩停止时超出底线部分的约 0.15–0.17；分层并不比不分层更持久。
4. **边缘没有检测优势**：用 AUROC（区分攻击者与良性上传的能力，0.5 = 随机，1 = 完美）衡量。分散布点下边缘与全局视角相同（权重范数 0.78 对 0.77）；集中布点下边缘更差（0.65 对 0.79），因为攻击者污染了自己边缘的比较对象。最好的信号是上传的批归一化统计量的变化（0.90–0.91），但攻击者原则上可以免费伪造它（从代码推断，**未测**）。

**防御结果**（受害边缘的攻击成功率；不设防为 0.996）

1. **边缘共享块 B = 1**（每个边缘最后一个残差块不上传云，留在边缘内）
   - 受害边缘：0.996 → **0.281**（三个种子 0.331 / 0.197 / 0.315），达标
   - 精度代价 0.002；额外算力：无；上传云的参数量约 25%
   - 攻击者所在边缘：0.999 → 0.988（未保护）；分散布点（全体良性客户端）：0.986 → 0.956
   - 留两个块 B = 2：0.046（精度代价 0.010，达标，上传 6.3%）；留四个块 B = 4：0.027（精度代价 0.022，超限，上传 0.04%）
2. **上传前加固**（SAU：每个云轮末，边缘服务器在上传前用自己保密的 500 张干净图，对上传副本做一次对抗式遗忘）
   - 受害边缘：0.996 → 0.587（三个种子分别降 0.48 / 0.52 / 0.23，平均降 0.41，**未达到目标 0.5**）
   - 精度代价 0.012；算力：每个运行 3.7 GPU 小时，训练时间约 +116%（三个种子 113–122%）
   - 攻击者所在边缘：0.983（未保护）；分散布点：0.986 → 0.713（**只跑了 1 个种子**，精度代价 0.030 超限）
   - 离线与在线：先在保存下来的模型快照上一次性试了 36 个配置（离线），没有找到达标的；真正开着加固重新训练 300 个有效轮（在线）时，精度代价反而更低（0.012，离线预测 0.032 / 0.023）
3. **参照过滤**（每个边缘服务器用自己保密的 500 张干净图检查客户端的上传，把可疑的丢掉）
   - 受害边缘：0.996 → 0.536（降 0.46，未达标）；精度代价 0.021（略超 0.02）；算力 0.24 GPU 小时；3 个种子
   - 攻击者所在边缘：0.999 → 0.781（唯一能降低它的防御）；分散布点：0.986 → 0.607
   - 与 B = 1 合用：受害边缘 0.184；攻击者所在边缘 0.800；分散布点 0.622；精度代价 0.015
4. **坐标中位数**（用逐坐标的中位数代替平均）
   - 受害边缘：边缘层 0.976，云层 0.935；精度代价 0.002 / 0.001；几乎无效
   - 注意：边缘服务器每轮只收到 2–3 个客户端的上传，而两个数的中位数就是它们的平均，等于没有做稳健聚合。所以这个检验**不能**说明中位数这类方法本身无效；更公平的检验（每次 5 个上传）尚未做。

**边界**　防御只在攻击者集中在一个机构时有效：攻击者所在边缘得不到保护；只要一个边缘里有 1 个攻击者，那个边缘的保护就被破坏（攻击成功率 0.93–1.00，干净边缘是 0.25–0.50）；分散布点下 B = 1 几乎失效（0.986 → 0.956）。

**一句话结论**　边缘服务器的杠杆在机构边界（控制什么离开机构），而不在检查单个更新。

**结论可信度**

- **强**：锯齿（3 个种子、5 种设置结论一致）；B = 1 在集中布点下有效（另做了白盒检验：让触发器直接针对受害者的模型计算，并没有更强，说明剩下的攻击成功率是真传过去的后门，不是触发器没传过去）。
- **中**：衰减（用的是旧的划分，而且事先写好的判定规则把「是否已退回底线」留给我们判断）；「边缘没有检测优势」（只在边缘内客户端略相似的划分上测过：同一边缘内客户端的类别分布差异是跨边缘的 0.79 倍，1 表示没有差别）。
- **弱**：假设 2「攻击开始得越晚越难植入」——没有发现这种依赖，但检验很弱（每个种子只有 5 个起点，攻击者所在边缘总是饱和）；加固（线上只跑了 1 个配置，分散布点只有 1 个种子）；参照过滤（离线时打分能很好地区分攻击者，但真正丢弃上传后效果差很多）。
- **范围**：一个数据集、一个网络、一种个性化方法、一种主攻击、一个拓扑。

**尚未做的实验**　备选的简单基线与补充检验都还没跑：① 较弱的攻击（BadNets、Blended、DBA）；② 更公平的边缘中位数（每次 5 个上传）；③ 自适应攻击者（知道最后一块不上云的攻击者）。阶段一（官方代码复现）的数字也还没有写进论文。

**需要导师定的事**

1. **加固怎么定位**：作为「提出的防御」，还是「部分有效 / 未达标的结果」？（它没有达到自定目标；但在线精度代价比离线预测低。）
2. **B = 1 还是 B = 2 做主推**：B = 2 同样达标且效果更强（0.046），但只有 B = 1 做过「一个边缘里有 1 个攻击者」、分散布点和白盒检验。
3. **是否补做**上面的备选简单基线与自适应攻击者。
4. **论文结构**：现在是 6 章，综合讨论并入第 6 章；是否需要单独的讨论章。

**论文进度**　第 1–5 章正文已写（第 2 章已定稿），第 6 章在审。

---

## English

**A few terms first**

- **Attack success rate (ASR)**: the share of triggered images that the model classifies as the class chosen by the attacker (the target class); lower is better. Unless stated otherwise: benign clients, mean of three seeds.
- **Victim edges**: the 3 edge servers without attackers. **Attacker edge**: the edge that hosts the malicious clients.
- **Concentrated placement**: all 10 malicious clients in one edge. **Dispersed placement**: spread over the 4 edges (3 / 3 / 2 / 2).
- **Trigger floor**: without any poisoning, the trigger alone (it is an adversarial perturbation) already makes some images classified as the target class, about 0.04–0.10. It is the natural baseline outside the backdoor and tells us how much of the ASR is really backdoor.
- **Effective round**: one edge round counts as one effective round; 300 effective rounds = 60 cloud rounds × 5 edge rounds.
- **Accuracy cost**: how much the clean accuracy drops compared with no defense.
- **Goal** (the thesis' common standard): ASR reduced by ≥ 0.5 with an accuracy cost ≤ 0.02.

**Setting**　CIFAR-10, ResNet-10, FedRep (a personalized FL method in which the final classification layer is private to each client); one cloud server + 4 edge servers × 25 clients each; 10 malicious clients (Bad-PFL, a backdoor attack aimed at personalized FL, poisoning ratio 0.2); 300 effective rounds; 3 seeds (42–44); bit-reproducible with exactly 4 CPU cores per run.

**Four main findings**

1. **Implantation.** As soon as poisoning starts, the benign clients of the attacker edge saturate, at every stage of training (start points from effective round 20 to 180; peak 0.61–0.96 above the trigger floor).
2. **Spread is a sawtooth.** The backdoor enters clean edges only through cloud aggregation. Each aggregation injects 0.13–0.27 of ASR, training inside an edge washes out 0.11–0.22 before the next one, the net is positive, and the victim edges rise from 0.03–0.08 to 0.85–0.98.
3. **Decay.** After the attackers stop, ASR takes 32 effective rounds on average to fall below 0.5 (flat system: 40); about 0.15–0.17 of the excess over the floor remains after 105–150 rounds; the hierarchy does not prolong it.
4. **No detection advantage at the edge**, measured by AUROC (how well uploads of attackers are separated from benign ones; 0.5 = chance, 1 = perfect). With dispersed attackers the edge and global views are equal (weight norm 0.78 vs 0.77); with concentrated attackers the edge view is worse (0.65 vs 0.79), because the attackers contaminate the reference used by their own edge. The best signal is the change in uploaded batch-normalization statistics (0.90–0.91), which an attacker could in principle forge at no cost (inferred from the code, **not tested**).

**Defense results** (ASR in the victim edges; no defense: 0.996)

1. **Edge-shared block, B = 1** (the last residual block of each edge is not uploaded to the cloud and stays in the edge)
   - Victim edges: 0.996 → **0.281** (seeds 0.331 / 0.197 / 0.315); meets the goal
   - Accuracy cost 0.002; extra compute: none; about 25% of the body uploaded to the cloud
   - Attacker edge: 0.999 → 0.988 (not protected); dispersed placement (all benign clients): 0.986 → 0.956
   - Two blocks, B = 2: 0.046 (accuracy cost 0.010, meets the goal, 6.3% uploaded); four blocks, B = 4: 0.027 (accuracy cost 0.022, above the limit, 0.04% uploaded)
2. **Pre-upload hardening** (SAU: at the end of each cloud round, before uploading, the edge server applies adversarial unlearning to a copy of its model using its own secret 500 clean images)
   - Victim edges: 0.996 → 0.587 (reductions 0.48 / 0.52 / 0.23 in the three seeds, mean 0.41, **below the goal of 0.5**)
   - Accuracy cost 0.012; compute: 3.7 GPU hours per run, training time about +116% (113–122% over the seeds)
   - Attacker edge: 0.983 (not protected); dispersed placement: 0.986 → 0.713 (**one seed only**, accuracy cost 0.030, above the limit)
   - Offline vs online: we first tried 36 configurations once on saved model snapshots (offline) and none met the goal; when the hardening was actually switched on during 300 effective rounds of training (online), the accuracy cost was lower (0.012; offline prediction 0.032 / 0.023)
3. **Reference filtering** (each edge server checks the uploads of its clients against its own secret 500 clean images and discards suspicious ones)
   - Victim edges: 0.996 → 0.536 (reduction 0.46, below the goal); accuracy cost 0.021 (slightly above 0.02); 0.24 GPU hours; 3 seeds
   - Attacker edge: 0.999 → 0.781 (the only defense that lowers it); dispersed placement: 0.986 → 0.607
   - Together with B = 1: victim edges 0.184; attacker edge 0.800; dispersed 0.622; accuracy cost 0.015
4. **Coordinate-wise median** (replaces the average by the median of each coordinate)
   - Victim edges: 0.976 at the edge layer, 0.935 at the cloud layer; accuracy cost 0.002 / 0.001; almost no effect
   - Note: an edge server receives only 2–3 client uploads per round, and the median of two numbers is their mean, so no robust aggregation takes place. This test therefore does **not** show that the median approach itself is ineffective; a fairer test (5 uploads per aggregation) has not been run.

**Boundary.** The defenses work only when the attackers sit in one institution: the attacker edge is not protected; one attacker in an edge breaks the protection of that edge (ASR 0.93–1.00, against 0.25–0.50 in clean edges); under dispersed placement B = 1 almost fails (0.986 → 0.956).

**Takeaway.** The leverage of an edge server lies at the institutional boundary (what leaves the institution), not in inspecting individual updates.

**How far the conclusions can be trusted**

- *Strong*: the sawtooth (consistent over 3 seeds and 5 settings); B = 1 under concentrated placement (a white-box check, in which the trigger is computed directly on the victim's model, was not stronger, so the remaining ASR is backdoor that really arrived and not a trigger that failed to transfer).
- *Medium*: decay (older partition, and the rule written in advance left the question "has it returned to the floor?" to our judgment); "no detection advantage at the edge" (tested only on a partition in which clients within an edge are mildly alike: the distance within an edge is 0.79 of the distance between edges, where 1 means no difference).
- *Weak*: Hypothesis 2, "an attack that begins late is harder to implant": no dependence was found, but the test is weak (only 5 start points per seed, attacker edge always saturated); hardening (one configuration run online, one seed under dispersed placement); reference filtering (offline, its scores separate attackers very well, but once uploads are really discarded the effect is much smaller).
- *Scope*: one dataset, one network, one personalization method, one main attack, one topology.

**Not yet done.** Alternative simple baselines and complementary checks have not been run: (1) weaker attacks (BadNets, Blended, DBA); (2) a fairer edge-layer median (5 uploads per aggregation); (3) an adaptive attacker (one that knows the last block stays in the edge). The phase-1 numbers (reproduction with the official code) are also not yet in the thesis.

**Decisions needed from the supervisor**

1. **How to position pre-upload hardening**: a proposed defense, or a partial / below-goal result? (It misses the goal, but its online accuracy cost is lower than the offline prediction.)
2. **B = 1 or B = 2 as the headline**: B = 2 also meets the goal with a stronger effect (0.046), but only B = 1 has the "one attacker in an edge", dispersed and white-box checks.
3. **Whether to run** the alternative simple baselines and the adaptive attacker above.
4. **Thesis structure**: six chapters now, with the discussion folded into Chapter 6; is a separate discussion chapter wanted?

**Thesis status.** Chapters 1–5 are written (Chapter 2 approved), Chapter 6 is under review.
