# 第 3 章修订草稿（前半：3.1–3.8 + 3.11 研究空白）

> **⚠️ 结构已被取代（2026-12-03）**：下文的节号（3.1–3.11）是旧结构。作者决定：文献全部进第 2 章，第 3 章只留形式化与指标、系统模型、威胁模型。
> 本稿的**英文正文与 `[Check]` 标注仍作底稿**：草稿 3.1、3.4 → 新 2.6；3.5 → 2.7.1–2.7.5；3.6 → 2.7.7；3.7 → 2.8；3.8 → 2.9；3.11 → 2.10；3.2 + 3.3 → 新 3.1。对照表与段落提纲见 `../outlines/ch2-ch3-reorg.md`。
> 文中写死的节号（「Section 3.9 / 3.10」「Section 3.3」「Section 3.7」等）在搬进 tex 时一律换成 `\cref`，新编号：系统模型 = 3.2、威胁模型 = 3.3、指标 = 3.1、隐式防御 = 2.8。


> 2026-12-02 起草，**作者未审，tex 未改**。结构与理由见 `outlines/ch3-adversarial-system-model.md`（诊断表 A1–A10、B1–B8；三个待拍板的问题）。
> 3.9 系统模型、3.10 威胁模型是下一步，本稿不含。
> **怎么读**：分隔线以下是英文正文（`tests/test_thesis_figures.py` 守着：分隔线以下不许有中文和内部名词）。数学里的希腊字母（ρ、τ）为避开该测试写成 Unicode，进 tex 时换成 `\rho`、`\tau`。
> 英文里的方括号 `[Check: …]` 是给作者的提示，定稿删掉；`\cite{…}` 里带 `TODO` 的键还不在 `main.bib`。「Section 3.x」按本稿的新编号，进 tex 一律改 `\cref`。

## 各节改了什么（中文对照）

| 节 | 与现稿的关系 | 需要你看的 |
|---|---|---|
| 章导读 | 6 句 → 4 句，补上系统 / 威胁模型 | — |
| 3.1 | 保留；位置分类改成正常段落；「不考虑推断攻击」并入末句 | 「模型投毒远强于数据投毒」加了 Bagdasaryan 引用（bib 摘要里有这句） |
| 3.2 | 现 3.2 + 3.3 合并；目标函数里的 α 换成投毒率 ρ；去掉函数 B；ỹ → y_t；四阶段改编号列表 | **改了公式**（问题 3）；「SoK 的流程分类」引用保留，原文我没有核；去掉「ρ 通常取 10%（BadNets）」（没证据） |
| 3.3 | 指标升为一节；MTA → clean accuracy；ASR 加「只数非目标类」；持久性与 5.1.4 一致；FPR 限定在过滤类防御 | **Neurotoxin 提出 τ = 0.5 那句我没写**（没证据）；FPR 不再是「主要指标」 |
| 3.4 | 补模型替换、边缘案例各一段；DBA 按摘要重写；CerP 改成「作者报告」口吻；表加引用与 Bad-PFL 一行 | DBA 的说法来自我对摘要的记忆，**没有原文**；表里 Bad-PFL 的「共谋」格写成 shared generator（现稿威胁模型：恶意端共用一个生成器；官方代码是否也共用，我没有核） |
| 3.5 | 五类假设的框架不动；「positive」全改 benign、「symbol」改 sign、「Post-remittance」改 Post-Aggregation Repair；修 FLAME、Multi-Krum、FoolsGold 的描述错误；3.5.3 末尾那条矛盾改正 | 3.5.4 末尾**我加了一句**连到本文的边缘干净集（论证性，请定去留）；3.5.5 对 Neurotoxin 的说法比现稿弱（现稿说「结构上与未用参数无法区分」，我没有证据） |
| 3.6 | 四条机制保留、改语言；末句改成「不止一种划分」；**新增两段分层** | 问题 2 |
| 3.7 | 保留；Qin 的「四种攻击、六种方法」「ASR 低于 30%」删；加 Bad-PFL 原文的数 | 数字取自 `LITERATURE.md` §2.1（读原文 PDF 的摘录），**FACTCHECK 还没有这几行** |
| 3.8（新） | HFL 安全、HFL + PFL、PFL 专用与统计量检测 | 只用综述里「已核查」的条目，与第 4 章 4.3.2 / 4.3.4 的描述一致；**多数条目还不在 main.bib** |
| 3.11（新写） | 四条观察 + 对照表 | 论证性，请作者改；「据我们所知没有」那句要在提交前复查文献 |

---

This chapter reviews backdoor attacks and defenses in federated learning and fixes the setting that the rest of the thesis studies. Sections 3.1 to 3.4 cover the attack surface, a formal description of backdoor attacks, their metrics, and representative attacks. Sections 3.5 to 3.8 review defenses, grouped by the statistical assumption on which each relies, and argue that heterogeneity, hierarchy, and personalization weaken these assumptions. Sections 3.9 and 3.10 define the system model and the threat model, and Section 3.11 states the research gap.

## 3.1 The Attack Surface of Federated Learning

Federated learning (FL) keeps the raw data on the clients and gives the server no access to it. This protects privacy, but it also gives each participant full control over its local training. Two facts follow. First, a model trained with many clients cannot be guaranteed to have only benign ones. Second, the server cannot verify how an update was produced, because that would require the data that the design keeps private [bellachia2026sok].

Attacks during training can be divided by the goal of the attacker. Untargeted attacks, also called Byzantine attacks, aim to prevent convergence or to lower the accuracy of the model in general. They are destructive and therefore relatively easy to notice. Targeted attacks make the model produce attacker-chosen outputs on selected inputs while the accuracy of the main task stays intact. Backdoor attacks belong to this second group and are the subject of this thesis.

A second axis is where the adversary acts. In data poisoning, the adversary modifies only the training data of the clients that it controls. In model poisoning, the adversary can also change the local training procedure or the uploaded update. An attacker that controls a client normally controls its whole local procedure, so model poisoning is the realistic assumption in FL. It is also much stronger than data poisoning alone [pmlr-v108-bagdasaryan20a], and several attacks in Section 3.4 depend on it. Inference attacks, which try to recover training data from updates, address a different problem and are outside the scope of this thesis.

## 3.2 Backdoor Attacks: Formalization

Let $\mathcal{X}$ be the input space, $\mathcal{Y}$ the label space, and $f_{\mathbf{w}}:\mathcal{X}\to\mathcal{Y}$ a classifier with weights $\mathbf{w}$. The attacker wants $f_{\mathbf{w}}$ to assign a target class $y_t\in\mathcal{Y}$ to every input that carries a trigger and to classify clean inputs correctly. A trigger is applied by an embedding function $E:\mathcal{X}\to\mathcal{X}$, and $x'=E(x)$ is the triggered version of $x$. When a fraction ρ of the training samples carries the trigger, the training objective of the attacker is

$$
\min_{\mathbf{w}}\ (1-ρ)\,\mathbb{E}_{(x,y)}\big[\mathcal{L}\big(f_{\mathbf{w}}(x),y\big)\big]
+ ρ\,\mathbb{E}_{(x,y)}\big[\mathcal{L}\big(f_{\mathbf{w}}(E(x)),y_t\big)\big],
$$

where $\mathcal{L}$ is the cross-entropy loss. The poisoning ratio ρ sets the balance between the strength of the backdoor and the accuracy of the main task [bellachia2026sok].

A federated backdoor attack can be described in four stages [bellachia2026sok]. The adversary controls the first three, and the fourth takes place at inference. Let $\mathcal{M}$ be the set of clients under the control of the adversary, and $\mathcal{D}_i$ the local dataset of client $i\in\mathcal{M}$ with $N_i$ samples.

1. *Sample selection.* A selection rule picks the indices $\mathcal{I}_i\subset\{1,\dots,N_i\}$ of the samples to poison, with $|\mathcal{I}_i|\approx ρN_i$.
2. *Trigger embedding.* The embedding function turns each selected sample into $x'=E(x)$. In dirty-label attacks, the label of the sample is also set to $y_t$.
3. *Model poisoning.* The client trains on a mixture of triggered and clean samples and uploads the resulting local model. Some attacks also change the upload, for example by scaling it before it is sent [pmlr-v108-bagdasaryan20a].
4. *Backdoor activation.* At inference, the deployed model maps $x'=E(x)$ to $y_t$. In personalized FL, the deployed model is the personalized model of a client (Section 3.7).

## 3.3 Evaluation Metrics

This section defines the metrics in general terms. The exact protocol, including the model and the data on which each metric is measured, is given in Section 4.7.

*Clean accuracy* is the accuracy of the model on clean test data. A visible drop reveals that the model has been tampered with, so a stealthy attack has to keep it high.

The *attack success rate* (ASR) is the fraction of triggered inputs that the model classifies as the target class $y_t$. It is the main measure of how effective a backdoor is. We count only inputs whose true class differs from $y_t$, since the model classifies an input of the target class correctly without any backdoor (Section 4.7).

*Durability* is the time for which the backdoor outlives the attacker. Neurotoxin [zhang2022neurotoxin] made durability an explicit goal of the attack. We measure it from the last round in which the attackers poison to the first evaluation at which the ASR of the benign clients is below a threshold τ = 0.5, counted in effective rounds (Section 3.9). Below this threshold, the backdoor no longer decides the output for most triggered inputs. [Check: the original draft says that τ = 0.5 was proposed by Neurotoxin and adopted by later work. We could not verify this and left it out. Restore it only if the original paper says so.]

A defense that filters uploads is also judged as a detector. Let $\mathcal{B}$ be the set of benign clients and $\mathcal{F}$ the set of clients that the defense flags as malicious. Then

$$
\mathrm{TPR}=\frac{|\mathcal{F}\cap\mathcal{M}|}{|\mathcal{M}|},\qquad
\mathrm{FPR}=\frac{|\mathcal{F}\cap\mathcal{B}|}{|\mathcal{B}|}.
$$

The false positive rate (FPR) has a second meaning besides detection accuracy, namely fairness. A defense that filters out an honest client with an unusual data distribution excludes this client from training, and the resulting model is less accurate for underrepresented groups [kairouz2021advances]. Under heterogeneity, an unusual distribution is the norm for benign clients. For the filtering defenses in this thesis, we therefore report how the FPR is distributed over benign clients and not only its mean (Section 5.3.3). For all other defenses, the primary metrics are the ASR and the clean accuracy.

## 3.4 Representative Attacks

We review the attacks by the problem that each one addresses. Table 3.1 summarizes them.

BadNets [gu2017badnets] is one of the earliest backdoor constructions. The trigger is a small pixel pattern at a fixed position in the image. The attacker pastes the pattern onto a part of the training set and changes the labels of these samples to $y_t$. The model then learns the association between the pattern and the target label. The trigger is local and visible in pixel space.

Blended [chen2017targeted] replaces the local patch by a pattern that is blended with the whole image,

$$
x \oplus t = (1-α)\,x + α\,t,
$$

where the blend ratio α trades stealthiness against effectiveness. For small α, the trigger is almost invisible but still sufficient to establish the association.

BadNets and Blended are centralized attacks. They assume that the attacker controls the training set and that the trained model is deployed directly. In FL, the contribution of a malicious client is diluted by many benign updates during aggregation. The attacks below address this problem or the defenses that were built against it.

Model replacement [pmlr-v108-bagdasaryan20a] scales the malicious update until the aggregate is close to the model of the attacker. This maximizes the influence of a single attacker. The same work introduces constrain-and-scale, which adds the evasion of anomaly detection to the training loss of the attacker.

Edge-case attacks [wang2020attack] choose the backdoor inputs from the tail of the data distribution. Benign clients hold few such samples, so their gradients hardly oppose the backdoor.

DBA [xie2019dba] splits a global trigger into several non-overlapping local patterns. Each colluding client embeds only one pattern into its own data, and the full trigger is used only at test time. The authors report that the resulting backdoor is more persistent and effective than a centralized attack with the same global trigger, and that it evades RFA and FoolsGold better. [Check against the paper: this follows our recollection of the abstract. The original draft instead said that identical triggers make the malicious models similar and detectable, which is the argument of CerP and not of DBA.]

CerP [lyu2023poisoning] replaces the manual decomposition of DBA by optimization. It jointly optimizes the trigger and the local model of each malicious client under two constraints in the objective. The poisoned local model should stay close to the benign model, and the poisoned models of different colluders should not be too similar. The first constraint works against detection based on norm or magnitude, and the second against detection that relies on the similarity of colluders. The authors report that the attack bypasses both Byzantine-robust aggregation and similarity-based defenses. The lesson is general. If the defender discloses its criterion, the attacker can write this criterion into its loss, and any detection that relies on a fixed statistical clue can be adapted to.

Neurotoxin [zhang2022neurotoxin] targets the durability of the backdoor. After the attackers stop, the ongoing training of the benign clients gradually overwrites the backdoor. Neurotoxin projects the malicious update onto the coordinates in which the benign gradient is smallest. Benign training rarely changes these coordinates, so the backdoor can remain long after the attackers leave.

Bad-PFL [fan2025bad] is designed against personalized FL. We describe it in Section 3.7, because its design follows from the way in which personalization acts as a defense.

Table 3.1: Representative federated backdoor attacks. "Assumption attacked" names the defensive assumption that the attack is designed to defeat.

| Attack | Trigger | Stage | Collusion | Assumption attacked |
|---|---|---|---|---|
| BadNets | fixed patch | 1–2 | no | none (centralized baseline) |
| Blended | global blend | 2 | no | visual inspection |
| Model replacement | any | 3 | no | none (maximizes influence) |
| Edge-case | natural tail inputs | 1 | no | benign gradients oppose the target |
| DBA | decomposed patch | 2 | yes | magnitude of a single update |
| CerP | optimized | 2–3 | yes | update norm, pairwise similarity |
| Neurotoxin | any | 3 | no | the backdoor decays after the attackers leave |
| Bad-PFL | generator output plus adversarial noise | 2 | shared generator | personalization removes the backdoor |

[Check: in the table, the entry "shared generator" follows our threat model. We did not verify whether the official code also shares one generator among the attackers.]

## 3.5 The Defense Landscape

We group defenses by the assumption that they use to tell benign updates from malicious ones, and not by mechanism. The grouping is deliberate. Section 3.6 argues that in the setting of this thesis the assumptions fail, and not the designs of the individual defenses.

### 3.5.1 Norm Bounds and Noise

*Assumption: malicious updates have a larger norm than benign updates.* Sun et al. [sun2019can] clip every update to a fixed $\ell_2$ bound before aggregation and optionally add Gaussian noise, which is a weak form of differential privacy. The defense is cheap and needs no comparison between clients. It directly limits model replacement, because the influence of that attack comes from magnitude alone.

*Failure mode.* The bound is public or can be inferred from the effect of clipping on the global model. An attacker that trains under the constraint instead of violating it keeps the backdoor within the allowed norm [pmlr-v108-bagdasaryan20a]. The defense then limits only the speed of implantation. Adding enough noise to remove the backdoor also lowers the accuracy of the main task. With heterogeneous data, this happens earlier, because the benign updates are themselves large and divergent.

### 3.5.2 Byzantine-Robust Aggregation

*Assumption: benign updates form a cluster, and malicious updates are outliers.* Krum [blanchard2017machine] selects the single update with the smallest sum of squared distances to its $K-f-2$ nearest neighbors. Here $f$ bounds the number of Byzantine clients, and $K\ge 2f+3$ is required. Multi-Krum averages the $m$ updates with the best scores. The coordinate-wise median and the trimmed mean [yin2018byzantine] apply a robust univariate statistic to each coordinate. RFA [pillutla2022robust] replaces the arithmetic mean by the geometric median.

*Failure modes.* There are two. The first is a mismatch of goals. These rules limit the damage that arbitrary updates can do to convergence, and they succeed at that. A backdoor update, however, does not have to be an outlier. It can lie within the range of benign updates and still carry the trigger association, because the components of the main task dominate its geometry. The second is heterogeneity. When benign updates are spread out, a majority direction no longer exists. Krum selects one client to represent the federation, and under non-IID data it discards most of the information even without an attack.

### 3.5.3 Similarity and Clustering

*Assumption: benign updates differ from each other because the data of each client are unique, and colluders resemble each other because they share an objective.*

FoolsGold [fung2020limitations] keeps the aggregated history of the updates of each client and computes pairwise cosine similarities between these histories. It lowers the learning rate of clients whose histories keep resembling each other and keeps the rate of clients that contribute unique directions. A pardoning term rescales the similarity scores to avoid penalizing honest clients that happen to resemble an attacker.

FLAME [nguyen2022flame] combines three steps. It clusters the updates with HDBSCAN on pairwise cosine distances, using a minimum cluster size of $K/2+1$. An accepted cluster therefore contains more than half of the updates, and under an honest-majority assumption it consists mostly of benign models. It then clips the surviving updates to the median $\ell_2$ norm and adds noise that is calibrated to this bound.

DeepSight [rieger2022deepsight] enriches the feature space instead of the procedure. It clusters on three quantities at once: pairwise cosine distances, normalized update energies of the output-layer neurons, and the differences between the predictions of a client model and of the global model on random inputs. A threshold classifier flags suspicious models, and a whole cluster is rejected if the share of flagged members exceeds a threshold.

*Failure mode.* CerP attacks this family directly. It adds a term that keeps the poisoned models of the colluders from being too similar, and so it creates the diversity that the defense expects from benign clients. The assumption also conflicts with the one in Section 3.5.2. Krum assumes that benign updates lie close together, while FoolsGold assumes that they point in different directions. Both statements describe the same population. They do not contradict each other in the literature, because each is a proxy for a quantity that neither measures, namely how heterogeneous the clients are. Section 3.6 argues that heterogeneity decides which proxy, if any, holds.

### 3.5.4 Reference-Based and Sign-Based Filtering

*Assumption: the server has an independent reference for what a healthy update looks like.*

FLTrust [cao2020fltrust] assumes that the server holds a small clean root dataset. The server computes its own update, normalizes every client update to the magnitude of this update, and weights it by a trust score. The score is the cosine similarity between the client update and the server update, truncated at zero by a ReLU.

The robust learning rate [ozdayi2021defending] needs no external data. For each coordinate, it sums the signs of the received updates. If the agreement is below a threshold, it reverses the learning rate in that coordinate. The model then moves away from the aggregate direction where the clients disagree.

*Failure mode.* The root dataset of FLTrust is a strong assumption. It is often unavailable in exactly the settings in which FL is chosen, because the server cannot obtain representative data. Under heterogeneity there is a further problem. The trust score measures the similarity to the root distribution and not benignity. Honest clients whose data differ from the root distribution are therefore penalized systematically. This is a structured false positive rate and not a random one, and it is a fairness problem in the sense of Section 3.3. Sign-based voting inherits the assumptions of Section 3.5.2 at the granularity of a single coordinate, and heterogeneity makes the sign agreement among benign clients the weakest of them. [New sentence, for the author to keep or drop:] In the system model of this thesis, each edge server holds a small clean set (Section 3.10). This makes a reference dataset more plausible than in a flat deployment, but it does not remove the fairness problem.

### 3.5.5 Post-Aggregation Repair

*Assumption: the backdoor and the main task use separable parts of the network.* These defenses do not filter updates but repair the aggregated model. Fine-pruning [liu2018fine], which was proposed for centralized training, removes the neurons that stay dormant on clean data and then fine-tunes the remaining network. The reasoning is that neurons dedicated to the trigger are inactive when the trigger is absent.

*Failure mode.* The separation is imperfect. Pruning enough to remove the backdoor also removes capacity that the main task uses. Neurotoxin challenges the premise more directly, because it places the backdoor in coordinates that benign training rarely changes. [Check: the original draft says that these coordinates are structurally indistinguishable from parameters that the main task does not use. We have no evidence for this and weakened the sentence.] Post-aggregation repair also needs clean data at the server, which raises the same objection as for FLTrust.

## 3.6 Heterogeneity and Hierarchy

Each defense in Section 3.5 rests on the claim that benign updates behave as a group under some measure. Data heterogeneity weakens this claim through four mechanisms. The hierarchical architecture adds a further problem, which we discuss at the end of the section.

*Loss of separability.* When the data are IID, benign updates form a tight cluster, and any deviation is informative. As the local distributions differ more, the benign updates spread out, until a malicious update is no farther from the benign centroid than two benign updates are from each other. Detection is a hypothesis test, and the two distributions begin to overlap. At a fixed TPR, the FPR rises. No threshold restores the separation, because the information is no longer in the statistic. Zawad et al. [zawad2021curse] show that the robustness of FL under attack depends strongly on the degree of heterogeneity.

*Contradictory prescriptions.* As Sections 3.5.2 and 3.5.3 showed, distance-based and similarity-based defenses require opposite properties of the benign group. Heterogeneity decides which of the two is closer to the truth, and both extremes favor the attacker. If the benign data are nearly homogeneous, benign updates look alike and FoolsGold penalizes them. If the data are highly heterogeneous, benign updates are dispersed and Krum discards them. No regime satisfies both assumptions. This is one reason why composite defenses such as FLAME combine several statistics. It also explains why CerP, which regularizes against several statistics at once, is a strong attack.

*Heterogeneity as camouflage.* The attacker does not merely have to tolerate heterogeneity, because it can hide in it. In a heterogeneous federation, a poisoned update is one of many unusual updates, and its anomaly score is bounded by that of the most eccentric honest participant. Edge-case backdoors [wang2020attack] use this as a design principle. They choose the target inputs in the tail of the distribution, where benign data, and with them the opposing benign gradients, are scarce.

*Fairness.* The false positives that heterogeneity causes are not random. They fall on the clients whose data resemble the majority least, which often represent minority groups or unusual operating conditions. A filtering defense then reproduces at the level of the federation the exclusion that it was meant to prevent [kairouz2021advances]. This is why Section 3.3 reports the FPR of filtering defenses as a distribution over benign clients.

Taken together, the four mechanisms mean that a defense result is informative only if the heterogeneity of the underlying partition is stated. We therefore report results under more than one data partition (Section 4.6).

[New paragraphs, for the author to keep, rewrite, or drop. They rest on Sections 2.4.2, 4.3.1, and 4.3.6 and contain no new data.] *Hierarchy.* In a three-tier system, the cloud sees only the models that the edge servers have already averaged. A malicious update is mixed with benign ones before any cloud-level defense can inspect it, and when attackers are spread over several edges, all edge models are affected. A cloud-level filter therefore works on a handful of averaged models and not on individual updates.

An edge server sees the individual uploads, but only a few in each round. In the main setting of this thesis, two or three of the 25 clients of an edge take part in an edge round (Section 3.9). Statistics that need many samples, such as a median or a cluster structure, are unreliable at this size. Section 2.4.2 argued that the clients of one edge are more similar to each other than to the whole population, which would make a detector at the edge more reliable than one in the cloud. Whether this holds is an empirical question, and we test it in Section 5.2.

## 3.7 Personalization as an Implicit Defense

Personalization may provide a defense without any additional mechanism. Qin et al. [qin2023revisiting] carried out the first systematic study of the robustness of personalized FL against backdoor attacks. They report a clear difference between two kinds of methods. Methods with partial model sharing, in which each client keeps private parameters that are never aggregated, are considerably more robust against existing federated backdoor attacks. Methods that share the full model are not. They also propose Simple-Tuning, a lightweight procedure that re-initializes the classification head and retrains it on clean local data, and they show that it improves robustness further. [Check: the original draft says that four attacks were tested against six personalization methods and that later work summarizes the effect as an ASR below 30%. We have no source for either and removed both.]

The mechanism deserves a precise explanation, because it accounts for the results and for their limit. A backdoor is a shortcut from trigger features to the target label, and this shortcut must be represented somewhere in the model. When the classification head is private and fit on the clean data of the client, the head is retrained even if the shared body still encodes the trigger features, and the poisoned mapping from features to label is replaced. The backdoor is not removed. Its path to the output is cut locally. The robustness is therefore a property of what is not shared. It depends on the trigger association residing in the shared part, so that the private head can override it.

Bad-PFL [fan2025bad] attacks exactly this dependency. Its authors observe that manually designed triggers fail against personalization because they do not survive local training. As a remedy, the trigger is built from features of natural data. Any model trained on natural data re-learns the association. The generator that produces the trigger and the model therefore reinforce each other, and the backdoor is strengthened by the fine-tuning that was meant to remove it. For FedRep on CIFAR-10, the authors report an ASR of 97.31, 97.76, and 97.01% after 15, 30, and 45 steps of clean fine-tuning, and 88.82% after Simple-Tuning. Simple-Tuning lowers the ASR of IBA to 49.31% and that of PFedBA to 42.36% in the same experiment. The attack also breaks a range of personalization methods, including those with additional defenses. [Check: the percentages are read from the tables of the Bad-PFL paper. They count all samples and not only non-target samples.]

Two conclusions follow, and both shape the rest of this thesis. First, the robustness that personalization provides is conditional and not structural. It protects against triggers that personalization can cover, and it fails against triggers that it cannot distinguish from natural features. A claim that personalization is a defense must therefore state which triggers it covers. Second, the evaluation has to change. The ASR of the global model is not informative when no client uses the global model at inference. The meaningful quantity is the ASR on the personalized model of each client, reported per client (Section 3.3). A defense that lowers the global ASR but leaves some personalized models fully compromised is ineffective.

## 3.8 Defenses in Hierarchical and Personalized Settings

Defenses for hierarchical FL are few, and most were evaluated against weak attacks. SHIELD [TODO-SHIELD2025] applies HDBSCAN recursively at every level. Lower aggregators upload several cluster means instead of one aggregate, and only the top level chooses among them. The method needs no reference data and does not assume a benign majority. RoHFL [TODO-RoHFL2023] and the cluster-based scheme of HaghighiFard and Coleri [TODO-DARCS2026] add reputation scores to norm and similarity checks in vehicular networks. Al-Maslamani et al. [TODO-AlMaslamani2023] run FoolsGold at each edge and select clients by reinforcement learning. The attacks in these studies are label flipping, sign flipping, Gaussian noise, or a basic backdoor, and none of them evaluates an optimized trigger.

Alqattan et al. [TODO-Alqattan2024] compare two-, three-, and four-layer hierarchies under label flipping, sign flipping, and backdoor attacks, and find the deepest hierarchy the most vulnerable. In their setup, a deeper hierarchy also performs more edge aggregations within the same number of cloud rounds, so the comparison mixes depth with the amount of training. This is why we compare settings at equal effective rounds (Section 3.9).

Two lines of work combine hierarchy or the edge with personalization. FLVaccin [FLVaccin2026] builds on FedPer in a hierarchy. It quarantines clients adaptively by depth and round, and its root rejects a body whose validation trend deteriorates. Its setting is the closest to ours, but it reports accuracy only, and its backdoor is a small white patch. He et al. [TODO-He2026] study backdoors in personalized FL under practical constraints. The "edge" in that work is a client of a two-tier system and not an edge server.

For personalized FL in a flat setting, defenses act at the client or on the whole population. FeatShield [Tan2025FeatShield] keeps a local feature extractor on each client and aligns it with the global one. Cui et al. [cui2026ccs] combine adversarial training at the clients with clustering of the uploaded batch-normalization statistics at the server, and they evaluate against optimized triggers including Bad-PFL. BNGuard [xu2025bnguard] also uses batch-normalization statistics for detection in a flat setting. Section 4.3 describes how we use these methods as comparators.

## 3.11 Research Gap

Three observations from this chapter define the gap. First, personalization alone is not a structural defense, because Bad-PFL passes through it (Section 3.7). Second, the assumptions behind the defenses of Section 3.5 weaken under heterogeneity and under hierarchy (Section 3.6). Third, work on hierarchical FL has evaluated defenses against weak or untargeted attacks, and the one defense that combines hierarchy and personalization reports accuracy only (Section 3.8). In addition, the edge layer has been used to save communication or to raise accuracy (Section 2.5). We found no work that uses it as the place where a defense acts.

Table 3.3 places the studies of Sections 3.7 and 3.8 on four dimensions.

Table 3.3: Position of this thesis relative to the closest studies.

| Study | Hierarchy | Personalization | Attack in the evaluation | Where the defense acts |
|---|---|---|---|---|
| Qin et al. (Simple-Tuning) | no | yes | existing fixed-trigger attacks | client |
| Cui et al. | no | yes | optimized triggers, including Bad-PFL | client and server |
| SHIELD | yes | no | label flipping, untargeted attacks, a basic backdoor | aggregators at every level |
| FLVaccin | yes | yes | fixed patch | root and lower aggregators |
| This thesis | yes | yes | Bad-PFL | edge server |

To our knowledge, no study evaluates a defense in a hierarchical personalized system against an optimized personalized trigger, and none lets the edge server act on what leaves the institution. This thesis studies this combination. [Check before submission: the claim that no such study exists depends on the date of the literature search. Repeat the search and state the date.]
