# 第 1 章英文拟稿（审议稿 s1a1 的英文栏；未写进 tex，等作者审）

> 方括号里的 [key] 是 bib 键，写 tex 时换成 \cite；“Section x.y” 换成 \cref。【作者】标记处写进 tex 时加红框。

## I 章首导读

This chapter introduces the problem that this thesis addresses. Section 1.1 gives the background, and Section 1.2 states the problem. Section 1.3 gives the purpose and the goals, and Section 1.4 states the research questions. Section 1.5 describes the research method and the limits of the study. Section 1.6 discusses ethics and sustainability, and Section 1.7 reports the use of generative AI. Section 1.8 outlines the rest of the thesis.

## 1.1a 1.1 背景与动机 ¶1：联邦学习的动机

Many valuable datasets cannot be collected on one server. They sit on phones, Internet of Things (IoT) devices, and the systems of hospitals and banks, and they hold sensitive information. Data protection laws, such as the General Data Protection Regulation (GDPR) of the European Union and the California Consumer Privacy Act (CCPA), restrict how such data may be moved and used [GDPR2016, CCPA2018]. Uploading raw data over wide-area networks is also costly, and many organizations cannot hand their data to a third party. Federated learning (FL) addresses these obstacles [mcmahan2017communication]. Each participant trains a model on its own data and shares only model updates, so the raw data never leave the participant.

## 1.1b 1.1 ¶2：异质性与个性化

The data of different participants are rarely drawn from the same distribution. A single global model then fits no participant well, and the participants with unusual data suffer most [kairouz2021advances]. Personalized federated learning (PFL) responds to this by letting each participant keep a part of the model private and adapt it to its own data (Section 2.3).

## 1.1c 1.1 ¶3：机构式场景（全书「机构边界」叙事的起点）

In many settings the participants are grouped. A hospital network, a regional authority, or a company may manage many devices or departments, aggregate their updates locally, and only then take part in training across institutions. This gives a three-tier structure of clients, edge servers, and a cloud server, known as hierarchical federated learning [liu2020client]. The cloud sees only the aggregated model of each institution and never the individual clients inside it. The boundary between institutions is therefore also a boundary of visibility. [AUTHOR: one real example of such a system, with a reference.]

## 1.1d 1.1 ¶4：安全

The server cannot see the training data, so it cannot check how an update was produced, and a malicious client can use this. In a backdoor attack, a client trains the model to output a label chosen by the attacker on inputs that carry a trigger, while the model behaves normally on clean inputs [gu2017badnets]. Studies found that personalized methods that keep part of the model private resist ordinary backdoor attacks better than methods that share the whole model [qin2023revisiting]. A recent attack, Bad-PFL, builds its trigger from natural features of the target class and passes this protection [fan2025bad]. How such an attack behaves when personalization meets a hierarchy is not known.

## 1.2 1.2 问题陈述（两段）

Three observations frame the problem. First, personalization alone does not stop an optimized trigger such as that of Bad-PFL (Section 2.8). Second, the defenses that were proposed for hierarchical FL were evaluated against weak attacks, such as label flipping, sign flipping, and basic backdoors, and none of them was tested against an optimized trigger. The one defense that combines a hierarchy with personalization reports only accuracy (Section 2.9). Third, defenses that were designed for personalized FL assume two tiers and do not use the edge layer, and the works that combine hierarchy with personalization use the edge as a tool for accuracy and not for security (Section 2.9). In our literature search, we found no study that measures how an optimized backdoor spreads across institutions in a three-tier personalized system, or what an edge server can do about it. [AUTHOR: date of the search.]
This thesis therefore asks how a backdoor spreads in such a system and where an edge server can act against it. The edge server is the first point at which the updates of one institution are combined, before the cloud merges them with those of other institutions.

## 1.3 1.3 目的与目标（含「贡献」那一句）

The purpose of this thesis is to help institutions that run, or plan to run, three-tier personalized FL to understand how a backdoor spreads between institutions, and to decide which defenses are worth placing on the edge server. [AUTHOR: intended beneficiaries, and any partner organization.]
To reach this purpose, the thesis has three goals:
1. To characterize how the Bad-PFL attack is implanted in, spreads across, and fades from a three-tier personalized system, and to express the result as a balance between what each cloud aggregation injects and what local training removes.
2. To measure what an edge server can observe about the backdoor, and to test whether the edge has a detection advantage over the cloud.
3. To design and compare edge-side defenses, and to state for each the conditions under which it works and what it costs in accuracy and computation.
Together, the goals give a measurement of how an optimized backdoor spreads in a three-tier system, a test of what the edge can and cannot observe, and a comparison of edge-side defenses with their limits and costs. Chapter 6 lists the contributions.

## 1.4 1.4 研究问题

This thesis asks three research questions.
RQ1. How is an optimized personalized backdoor implanted in, spread across, and lost from a three-tier client–edge–cloud personalized FL system?
RQ2. What can an edge server observe about the backdoor, and when can it intervene?
RQ3. Which edge-side defenses limit the spread of the backdoor, under which conditions, and at what cost?
Chapter 2 ends with two hypotheses that follow from the research gap. Chapter 5 tests them and answers the questions, and Section 6.1 summarizes the answers.

## 1.5 1.5 研究方法与范围（并成一节，三段）

This thesis is a quantitative, experimental study, and it is driven by hypotheses. We start from a fixed attack and a fixed system and change one factor at a time, such as where the malicious clients sit, how much of the model stays at the edge, or which defense is used. Each comparison uses runs with the same random seed, and each conclusion states on how many of the three seeds it holds. The rules that decide whether a defense works were written down in advance (Section 4.1). We checked our implementation against the official Bad-PFL code (Section 4.5). We do not give formal proofs.
The work has three steps. We first measure the backdoor dynamics in a system without a defense. We then measure what an edge server can observe. Finally, we compare defenses in the same system (Figure 4.1).
The study has limits. It uses one dataset (CIFAR-10), one network (ResNet-10), one personalization method (FedRep), one main attack (Bad-PFL), and one topology of four edge servers with 25 clients each. The edge servers are assumed to be trusted, and the attackers do not adapt to the defenses. Weaker baseline attacks and an adaptive attacker are left to future work (Section 6.3). We do not study inference attacks, untargeted attacks, communication compression, or real deployment delays. Section 6.2 discusses these limits and what they mean for the validity of the results.

## 1.6 1.6 伦理与可持续性（约 0.3 页）

Ethics. This thesis describes how a published attack spreads in a system. It does not propose a new attack and does not release attack code. Two findings could help an attacker. The batch-normalization statistics that clients upload can in principle be forged, and keeping a part of the model at the edge may invite attacks that aim at that part. Neither needs new attack code, and both guide the design of defenses, so we report them. A second concern is fairness. A defense that filters out clients with unusual data excludes honest institutions from training (Section 5.3), and the defenses that we favor do not exclude any participant. [AUTHOR: your position, for example on the consequences for a medical institution that is wrongly flagged.]
Sustainability. Training neural networks costs energy. The experiments of this thesis used [AUTHOR/CLAUDE: GPU hours, to be recomputed]. Keeping a part of the model at the edge reduces the traffic to the cloud and adds no computation, whereas hardening the uploads before they are sent adds a large amount of computation at the edge (Section 5.3).

## 1.8 1.8 论文结构

This thesis has six chapters. Chapter 2 gives the background on federated, heterogeneous, personalized, and hierarchical learning, reviews backdoor attacks and defenses, and ends with the research gap and two hypotheses. Chapter 3 defines backdoor attacks and the metrics, and it presents the system model and the threat model. Chapter 4 describes the research approach, the defenses that we design, the experimental setup, the alignment with the official implementation, the data partitions, and the evaluation protocol. Chapter 5 reports the results on the backdoor dynamics, on what the edge can observe, and on the edge-side defenses, and it compares the defenses. Chapter 6 answers the research questions, discusses the limits of the study and future work, and returns to ethics and sustainability.

