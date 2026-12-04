# 2.9 需要确认的文献清单（2026-12-04，作者要求）

> **更新（同日深夜）**：作者发来 SHIELD、SCHFL（101055）、Al-Maslamani、Alqattan 2024、FoggyTrust 的摘要，已核并改 tex，见 `FACTCHECK.md` 2.9 分区与页面 `s29c1`。**这五篇的 bib 条目已加进 `main.bib`**（A 表里它们的占位键已不用）。仍待：RoHFL（正文还有 `[TODO-RoHFL2023]`）；真正的 DARCS（101055 是 SCHFL，对不上旧记录的「信誉分」描述）；B 表五篇。下面的表是核对前的原样。

**说明**：2.9 已按审过的稿写进 `02_preliminaries_and_rw.tex`。本会话**没有读过下列任何一篇的原文**；描述来自 `experiments/defense/edge-native/LITERATURE.md` 里更早会话的记录（该文件第 76–79、160–172 行说这 11 篇外部文献「收齐并核查」，SHIELD 记为「已读全文」，其余只写「已核查」，没有写读到哪一层），以及作者审过的 4.3.2 文字。凡标「待核」的，请作者上传 PDF，或确认下面「需要什么」一栏。

## A. main.bib 里还没有条目，正文用占位键（编译后显示 `[TODO-…]`，共 6 个）

| 占位键 | 论文 | 记录里已有的出处信息（待核） | 2.9 里依赖它的句子 | 需要什么 |
|---|---|---|---|---|
| `TODO-SHIELD2025` | SHIELD – Secure Aggregation Against Poisoning in Hierarchical Federated Learning | Siriwardhana 等；IEEE TDSC 22(2), 2025（页码、全部作者待补） | 递归 HDBSCAN；下层上传多个簇均值、顶层选择；不需要参考数据、不假设良性占多数；三层、250 客户端、25 个网络；源到目标标签翻转 + 六种非定向攻击 + 一个强度可变的模型投毒后门 | 作者全名、页码、DOI；记录为「已读全文」，PDF 可复核数字 |
| `TODO-RoHFL2023` | Toward Robust Hierarchical Federated Learning in Internet of Vehicles | Zhou 等；IEEE TITS 24(5), 2023 | 车联网中给范数 / 相似度检查加信誉分；攻击全部非定向（标签翻转、针对 Krum、针对截尾均值） | 作者全名、页码、DOI；注意记录说它的**威胁模型包含恶意 RSU（中间节点）**，与 P6「边缘可信」的对照有关 |
| `TODO-DARCS2026` | Secure Cluster-Based Hierarchical Federated Learning in Vehicular Networks（DARCS） | HaghighiFard 与 Coleri；Vehicular Communications 60 (2026) 101055 | 基于聚类的方案、信誉分；攻击只有高斯噪声和梯度上升 | 作者名拼写、DOI；记录里还有一个 2024 年的较早版本，要确认 2.9 引的是哪一个 |
| `TODO-AlMaslamani2023` | Reputation-Aware Multi-Agent DRL for Secure Hierarchical Federated Learning in IoT | Al-Maslamani 等；IEEE OJ-COMS 2023 | 每个边缘服务器跑 FoolsGold；强化学习选客户端 | 作者全名、卷期页、DOI |
| `TODO-Alqattan2024` | Security Assessment of Hierarchical Federated Deep Learning | Alqattan 等，2024（会议 / 期刊待补）；另有 2025 年 HCC 一篇（Analysis of DL under adversarial attacks in HFL）**2.9 暂未引** | 比较两、三、四层；三类攻击；最深最脆弱。**第二句「更深的层级在相同云轮数内多做边缘聚合」**：LITERATURE 记录里有具体数（20 个云轮内 3 层 / 4 层各有 40 / 120 个区域边缘聚合轮、多于 2 层），但本会话没核 | 原文，重点核 (1) 云轮数是否固定为 20；(2) 边缘聚合轮数的算法；(3) 这是否真的是他们设定里的事实 |
| `TODO-FoggyTrust2026` | FoggyTrust: Robust FL with Hierarchical Trust Networks | Rassou 与 Gonzalez；arXiv 2606.27622v1，2026-06-26，未见会议 | 每个雾节点（根以下的聚合节点）持一小份干净数据、在组内跑 FLTrust；**「组内差异大则信任分不可靠」**（记录来自作者对 Snapshot Safari 的讨论） | 确认 bib 类型（预印本）；PDF 复核后一句；2.10 再引用时要如实说明它是预印本、CIFAR-10 精度约 0.55 |

## B. 已有 bib 条目，但 2.9 的描述未对原文复核

| 条目 | 2.9 里依赖它的句子 | 需要什么 |
|---|---|---|
| `FLVaccin2026`（David 与 Udrescu；Computers 15(8), 547, 2026） | 建立在 FedPer 之上；100 客户端、25 聚合节点；按深度与轮次自适应隔离；根节点拒绝验证趋势变差的主干；只报精度；后门是 3×3 白块；无防御时五种混合攻击把精度降到约 21% | 机制两句与你审过的 4.3.2 一致；数字（100 / 25 / 3×3 / 约 21%）来自 LITERATURE，11-30 曾对着你的 PDF 更正过，本会话未重读。「私有头本身不提供保护」是我的推论，PDF 里有没有这句话要看 |
| `Tan2025FeatShield`（ACM MM '25） | 每个客户端保留从不聚合的本地特征提取器并与全局对齐 | 描述只来自 4.3.2；需原文 |
| `RaSA2025`（bib 作者写「Wang, Lingling and others」，卷 20、doi 10.1109/TIFS.2025.3559411） | 研究安全聚合；**「不假设边缘服务器可信」只有题名为据** | 作者顺序与页码未核；后半句需原文，否则建议删掉 |
| `liu2025hier`（Hier-pFedMe，ICME 2025） | 三层嵌套 Moreau 包络；**「没有把参数分成共享与私有」是我加的判断** | 需原文确认 |
| `lee2026personalizing`（PHE-FL，IEEE IoT-J 2026） | 排除自身的云聚合与边缘模型按验证精度加权；**同上「没有参数划分」** | 需原文确认；bib 缺卷期页 |
| `cui2026ccs`、`xu2025bnguard` | 只在 ¶4 指向 2.6.6 | 已在 2.6.6 审过，不需再核 |

## C. 与 2.9 无关但同在待补清单里的 bib 缺项

Ioffe 与 Szegedy（BatchNorm）；He 等 2026（出处不明，先问作者）；以及 `current-focus.md` 里记着的 pFedMe / FedEM / IBA / PFedBA 等第 2 章其他位置会用到的条目。
