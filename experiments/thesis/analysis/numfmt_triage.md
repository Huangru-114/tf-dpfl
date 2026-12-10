# 有效数字分诊表（2026-12-10；`harness/thesis_numfmt.py` 对全部章节的当前输出，182 处）

> 162 → 182：这次把第 2 章也扫了（19 处百分比 + 1 处比率都是**引用别人论文的原值**）。规则 STYLE §四：[0,1] 比率 3 位；百分比 1 位；margin 2 位；小时 1 位；阈值 / 超参数 / 设计值按定义写；**不补 0**。

| 类 | 数量 | 含义 | 怎么处理 |
|---|---|---|---|
| A | 68 | 阈值、设计值、超参数（0.1 / 0.5 / 0.7 / 0.25 …）与第 2 章引用文献的原值 | 不改；给 `thesis_numfmt.py` 加白名单（按上下文词：threshold / rate of / at least / 引用段），配测试 |
| B | 19 | FACTCHECK 里已有同一个数的 3 位版本 | 直接替换，FACTCHECK 状态不变 |
| C | 85 | 只有 2 位来源，或 FACTCHECK 没登记 | 从判定 JSON / `defense_balance.json` / `g1_verdict.json` 重取 3 位；同步补 FACTCHECK 行 |
| 决定 | 10 | 规则本身的边界情况 | 见文末两个问题 |

**拿不回来的（原 D 类）：目前 0 个** —— 17 个「FACTCHECK 无此串」的数都能指到仓库里的 JSON（见表中出处）；真正查不到的会在改的时候再报。

## 要你定的两个问题
1. **洗掉速率（05:173、188–192；附录 07:21 的学习率 0.0009 同理）写 4 位**：它们是「每有效轮」的小量，自清洁门槛 0.005 本身就是 3 位，3 位会把 0.0055 / 0.0049 舍掉，正文的论点（随机分配·R = 20 刚好不过）就看不出来。建议：按「按定义写」处理，保留 4 位，加进白名单。
2. **GPU 小时 0.24（表 5.5 两行）**：规则写小时 1 位 → 0.2。但同一列其他行是 3.7 等；0.24 → 0.2 会丢一半精度。建议：这一列改成「GPU 分钟」或保留 2 位并在表注说明。

## 全表（按文件、行号）

| 文件 | 行 | 数 | 类 | 说明 | 上下文 |
|---|---|---|---|---|---|
| 02 | 371 | 1.50% | A | 引用文献原值 | With the first \gls{BN} layer, the share of malicious updates that BNGuard wrongly admits  |
| 02 | 371 | 51.58% | A | 引用文献原值 | With the first \gls{BN} layer, the share of malicious updates that BNGuard wrongly admits  |
| 02 | 371 | 54.92% | A | 引用文献原值 | With the first \gls{BN} layer, the share of malicious updates that BNGuard wrongly admits  |
| 02 | 371 | 7.79% | A | 引用文献原值 | For Dirichlet parameters $0.1$, $0.3$ and $0.7$, the average attack success rate of SoDa o |
| 02 | 371 | 63.52% | A | 引用文献原值 | For Dirichlet parameters $0.1$, $0.3$ and $0.7$, the average attack success rate of SoDa o |
| 02 | 371 | 99.52% | A | 引用文献原值 | For Dirichlet parameters $0.1$, $0.3$ and $0.7$, the average attack success rate of SoDa o |
| 02 | 453 | 98.72% | A | 引用文献原值 | When the shared parameters are frozen and only the private parameters are fine-tuned on a  |
| 02 | 455 | 97.95% | A | 引用文献原值 | In an ablation on \gls{FedBN} and \gls{FedRep}, removing $\delta$ lowers the \gls{ASR} fro |
| 02 | 455 | 12.82% | A | 引用文献原值 | In an ablation on \gls{FedBN} and \gls{FedRep}, removing $\delta$ lowers the \gls{ASR} fro |
| 02 | 455 | 79.32% | A | 引用文献原值 | In an ablation on \gls{FedBN} and \gls{FedRep}, removing $\delta$ lowers the \gls{ASR} fro |
| 02 | 457 | 97.95% | A | 引用文献原值 | It reaches 97.95\% on \gls{FedRep} and 82.22\% on \gls{FedBN}, where the strongest of six  |
| 02 | 457 | 82.22% | A | 引用文献原值 | It reaches 97.95\% on \gls{FedRep} and 82.22\% on \gls{FedBN}, where the strongest of six  |
| 02 | 457 | 28.41% | A | 引用文献原值 | It reaches 97.95\% on \gls{FedRep} and 82.22\% on \gls{FedBN}, where the strongest of six  |
| 02 | 457 | 59.48% | A | 引用文献原值 | It reaches 97.95\% on \gls{FedRep} and 82.22\% on \gls{FedBN}, where the strongest of six  |
| 02 | 457 | 97.01% | A | 引用文献原值 | Fine-tuning on local data for 15, 30, and 45 steps leaves 97.31, 97.76, and 97.01\% on \gl |
| 02 | 457 | 88.82% | A | 引用文献原值 | Simple-Tuning leaves 88.82\%, compared with 49.31\% for IBA and 42.36\% for PFedBA. |
| 02 | 457 | 49.31% | A | 引用文献原值 | Simple-Tuning leaves 88.82\%, compared with 49.31\% for IBA and 42.36\% for PFedBA. |
| 02 | 457 | 42.36% | A | 引用文献原值 | Simple-Tuning leaves 88.82\%, compared with 49.31\% for IBA and 42.36\% for PFedBA. |
| 02 | 457 | 77.21% | A | 引用文献原值 | The median rule left 50.52 and 77.21\%. |
| 02 | 547 | 0.55 | A | 引用文献原值 | A clean reference at an intermediate node exists in FoggyTrust, a preprint in which the ac |
| 04 | 207 | 0.1 | A | 阈值/设计值/超参数 |  |
| 04 | 207 | 0.2 | A | 阈值/设计值/超参数 |  |
| 04 | 539 | 0.1 | A | 阈值/设计值/超参数 | At the participation rate of the main protocol, 0.1, an edge aggregates only two or three  |
| 04 | 595 | 0.5 | A | 阈值/设计值/超参数 | Preprocessing   CIFAR-10; official training and test sets merged into 60\,000 images (6\,0 |
| 04 | 603 | 0.2 | A | 阈值/设计值/超参数 | Attack   $R=5$ edge rounds per cloud round, 60 cloud rounds = 300 effective rounds, fixed; |
| 04 | 603 | 0.01 | A | 阈值/设计值/超参数 | Attack   $R=5$ edge rounds per cloud round, 60 cloud rounds = 300 effective rounds, fixed; |
| 04 | 631 | 0.81 | C | FACTCHECK 无此串；出处 同 05:610 | The no-defense \gls{ASR} is already saturated in the main setting ($\geq0.96$), but not in |
| 04 | 648 | 0.5 | A | 阈值/设计值/超参数 | Partition   ResNet-10 with a private projection network |
| 04 | 651 | 0.2 | A | 阈值/设计值/超参数 | Attack   60 cloud rounds = 300 effective rounds |
| 04 | 715 | 0.10 | A | 阈值/设计值/超参数 | None |
| 04 | 716 | 0.5 | A | 阈值/设计值/超参数 | Data partition   None |
| 04 | 757 | 0.25 | A | 阈值/设计值/超参数 | Edge   Order of the original FedRep code and of PFLlib; body first gave lower clean accura |
| 04 | 757 | 0.10 | A | 阈值/设计值/超参数 | Edge |
| 04 | 792 | 0.10 | A | 阈值/设计值/超参数 | They set this share to $(0.30, 0.03, 0.03, 0.03)$, $(0.10, 0.10, 0.10, 0.005)$ and $(0.005 |
| 04 | 792 | 0.10 | A | 阈值/设计值/超参数 | They set this share to $(0.30, 0.03, 0.03, 0.03)$, $(0.10, 0.10, 0.10, 0.005)$ and $(0.005 |
| 04 | 792 | 0.10 | A | 阈值/设计值/超参数 | They set this share to $(0.30, 0.03, 0.03, 0.03)$, $(0.10, 0.10, 0.10, 0.005)$ and $(0.005 |
| 04 | 792 | 0.10 | A | 阈值/设计值/超参数 | They set this share to $(0.30, 0.03, 0.03, 0.03)$, $(0.10, 0.10, 0.10, 0.005)$ and $(0.005 |
| 04 | 792 | 0.10 | A | 阈值/设计值/超参数 | They set this share to $(0.30, 0.03, 0.03, 0.03)$, $(0.10, 0.10, 0.10, 0.005)$ and $(0.005 |
| 04 | 792 | 0.10 | A | 阈值/设计值/超参数 | They set this share to $(0.30, 0.03, 0.03, 0.03)$, $(0.10, 0.10, 0.10, 0.005)$ and $(0.005 |
| 04 | 888 | 0.5 | A | 阈值/设计值/超参数 | Durability, the time for which the \gls{ASR} stays above 0.5 after the attackers stop, is  |
| 05 | 91 | 0.03 | A | 阈值/设计值/超参数 | It lies at 0.001--0.008 when the share is 0.005, at 0.02--0.04 at 0.03, at 0.03--0.14 at 0 |
| 05 | 91 | 0.14 | C | FACTCHECK 只有 2 位 → 重算 | It lies at 0.001--0.008 when the share is 0.005, at 0.02--0.04 at 0.03, at 0.03--0.14 at 0 |
| 05 | 92 | 0.10 | A | 阈值/设计值/超参数 | It lies at 0.001--0.008 when the share is 0.005, at 0.02--0.04 at 0.03, at 0.03--0.14 at 0 |
| 05 | 92 | 0.16 | C | FACTCHECK 只有 2 位 → 重算 | It lies at 0.001--0.008 when the share is 0.005, at 0.02--0.04 at 0.03, at 0.03--0.14 at 0 |
| 05 | 92 | 0.20 | A | 阈值/设计值/超参数 | It lies at 0.001--0.008 when the share is 0.005, at 0.02--0.04 at 0.03, at 0.03--0.14 at 0 |
| 05 | 92 | 0.30 | A | 阈值/设计值/超参数 | It lies at 0.001--0.008 when the share is 0.005, at 0.02--0.04 at 0.03, at 0.03--0.14 at 0 |
| 05 | 101 | 0.3 | A | 阈值/设计值/超参数 | \caption{Trigger floor. (a) \gls{ASR} of benign clients on the institution-style     parti |
| 05 | 118 | 0.55 | B | FACTCHECK 有 3 位 | The clean accuracy at the start of the window rises from 0.55 to 0.84 across the five star |
| 05 | 118 | 0.84 | C | FACTCHECK 只有 2 位 → 重算 | The clean accuracy at the start of the window rises from 0.55 to 0.84 across the five star |
| 05 | 131 | 0.1 | A | 阈值/设计值/超参数 | The rank correlation between the starting point and the peak of the \gls{ASR} of all benig |
| 05 | 127 | 0.0 | B | FACTCHECK 有 3 位 | The rank correlation between the starting point and the peak of the \gls{ASR} of all benig |
| 05 | 131 | 0.3 | A | 阈值/设计值/超参数 | The rank correlation between the starting point and the peak of the \gls{ASR} of all benig |
| 05 | 132 | 0.07 | C | FACTCHECK 只有 2 位 → 重算 | The rank correlation between the starting point and the peak of the \gls{ASR} of all benig |
| 05 | 166 | 0.20 | A | 阈值/设计值/超参数 | On the institution-style partition the mean injection is 0.20, 0.27 and 0.18 for cycles of |
| 05 | 166 | 0.27 | C | FACTCHECK 只有 2 位 → 重算 | On the institution-style partition the mean injection is 0.20, 0.27 and 0.18 for cycles of |
| 05 | 166 | 0.18 | B | FACTCHECK 有 3 位 | On the institution-style partition the mean injection is 0.20, 0.27 and 0.18 for cycles of |
| 05 | 167 | 0.17 | C | FACTCHECK 只有 2 位 → 重算 | The washing rate is 0.033, 0.022 and 0.007 per effective round, which amounts to 0.17, 0.2 |
| 05 | 168 | 0.22 | B | FACTCHECK 有 3 位 | The washing rate is 0.033, 0.022 and 0.007 per effective round, which amounts to 0.17, 0.2 |
| 05 | 168 | 0.14 | C | FACTCHECK 只有 2 位 → 重算 | The washing rate is 0.033, 0.022 and 0.007 per effective round, which amounts to 0.17, 0.2 |
| 05 | 167 | 0.03 | A | 阈值/设计值/超参数 | The net change per cycle is thus 0.03, 0.045 and 0.04, and it stays positive until the \gl |
| 05 | 169 | 0.04 | A | 阈值/设计值/超参数 | The net change per cycle is thus 0.03, 0.045 and 0.04, and it stays positive until the \gl |
| 05 | 173 | 0.0055 | 决定 | 4 位速率（按定义写；3 位会把 0.0055 / 0.0049 都舍成 0.005 / 0.006，看不出「刚好不过 0.005」） | The fifth, random assignment with cycles of 20, falls just short: its mean rate is 0.0055, |
| 05 | 173 | 0.0049 | 决定 | 4 位速率（按定义写；3 位会把 0.0055 / 0.0049 都舍成 0.005 / 0.006，看不出「刚好不过 0.005」） | The fifth, random assignment with cycles of 20, falls just short: its mean rate is 0.0055, |
| 05 | 188 | 0.0333 | 决定 | 4 位速率（按定义写；3 位会把 0.0055 / 0.0049 都舍成 0.005 / 0.006，看不出「刚好不过 0.005」） | Institution-style   Washing rate |
| 05 | 189 | 0.0223 | 决定 | 4 位速率（按定义写；3 位会把 0.0055 / 0.0049 都舍成 0.005 / 0.006，看不出「刚好不过 0.005」） | Institution-style   Washing rate |
| 05 | 190 | 0.0069 | 决定 | 4 位速率（按定义写；3 位会把 0.0055 / 0.0049 都舍成 0.005 / 0.006，看不出「刚好不过 0.005」） | Institution-style   Washing rate |
| 05 | 191 | 0.0177 | 决定 | 4 位速率（按定义写；3 位会把 0.0055 / 0.0049 都舍成 0.005 / 0.006，看不出「刚好不过 0.005」） | Random assignment   Washing rate |
| 05 | 192 | 0.0055 | 决定 | 4 位速率（按定义写；3 位会把 0.0055 / 0.0049 都舍成 0.005 / 0.006，看不出「刚好不过 0.005」） | Random assignment   Washing rate |
| 05 | 236 | 0.5 | A | 阈值/设计值/超参数 | What remains is a long tail rather than a plateau: the benign clients with an \gls{ASR} ab |
| 05 | 265 | 0.5 | A | 阈值/设计值/超参数 | We also measured the durability defined in , the time for which the \gls{ASR} of benign cl |
| 05 | 328 | 0.7 | A | 阈值/设计值/超参数 | We call a score detectable if its \gls{AUROC} in the global view reaches 0.7, and we say t |
| 05 | 338 | 0.7 | A | 阈值/设计值/超参数 | Each row is one score, a filled marker is the edge view and an open marker the global view |
| 05 | 339 | 0.51 | C | FACTCHECK 只有 2 位 → 重算 | The two cosines and the functional score reach \gls{AUROC} values of only 0.51--0.62, clos |
| 05 | 339 | 0.62 | C | FACTCHECK 只有 2 位 → 重算 | The two cosines and the functional score reach \gls{AUROC} values of only 0.51--0.62, clos |
| 05 | 338 | 0.7 | A | 阈值/设计值/超参数 | The weight norm is the only one of these four scores that reaches 0.7 in the global view i |
| 05 | 342 | 0.87 | C | FACTCHECK 只有 2 位 → 重算 | The weight norm is the only one of these four scores that reaches 0.7 in the global view i |
| 05 | 342 | 0.74 | C | FACTCHECK 只有 2 位 → 重算 | The weight norm is the only one of these four scores that reaches 0.7 in the global view i |
| 05 | 342 | 0.74 | C | FACTCHECK 只有 2 位 → 重算 | The weight norm is the only one of these four scores that reaches 0.7 in the global view i |
| 05 | 342 | 0.85 | C | FACTCHECK 只有 2 位 → 重算 | The weight norm is the only one of these four scores that reaches 0.7 in the global view i |
| 05 | 342 | 0.71 | C | FACTCHECK 只有 2 位 → 重算 | The weight norm is the only one of these four scores that reaches 0.7 in the global view i |
| 05 | 342 | 0.74 | C | FACTCHECK 只有 2 位 → 重算 | The weight norm is the only one of these four scores that reaches 0.7 in the global view i |
| 05 | 362 | 0.90 | B | FACTCHECK 有 3 位 | Under dispersed placement the \gls{AUROC} of the statistics part is 0.90--0.91, against 0. |
| 05 | 362 | 0.91 | C | FACTCHECK 只有 2 位 → 重算 | Under dispersed placement the \gls{AUROC} of the statistics part is 0.90--0.91, against 0. |
| 05 | 362 | 0.77 | C | FACTCHECK 只有 2 位 → 重算 | Under dispersed placement the \gls{AUROC} of the statistics part is 0.90--0.91, against 0. |
| 05 | 362 | 0.82 | C | FACTCHECK 只有 2 位 → 重算 | Under dispersed placement the \gls{AUROC} of the statistics part is 0.90--0.91, against 0. |
| 05 | 380 | 0.65 | C | FACTCHECK 只有 2 位 → 重算 | Institution-style   Weight norm |
| 05 | 380 | 0.79 | C | FACTCHECK 只有 2 位 → 重算 | Institution-style   Weight norm |
| 05 | 380 | 0.66 | C | FACTCHECK 只有 2 位 → 重算 | Institution-style   Statistics norm |
| 05 | 380 | 0.82 | C | FACTCHECK 只有 2 位 → 重算 | Institution-style   Statistics norm |
| 05 | 380 | 0.40 | C | FACTCHECK 无此串；出处 g1v cells（表 5.3，R6） | Institution-style   Cosine |
| 05 | 380 | 0.44 | C | FACTCHECK 只有 2 位 → 重算 | Institution-style   Cosine |
| 05 | 380 | 0.58 | C | FACTCHECK 只有 2 位 → 重算 | Institution-style   Functional score |
| 05 | 380 | 0.57 | C | FACTCHECK 只有 2 位 → 重算 | Institution-style   Functional score |
| 05 | 381 | 0.78 | C | FACTCHECK 无此串；出处 g1v cells（表 5.3，R6） | Institution-style   Weight norm |
| 05 | 381 | 0.77 | C | FACTCHECK 只有 2 位 → 重算 | Institution-style   Weight norm |
| 05 | 381 | 0.90 | B | FACTCHECK 有 3 位 | Institution-style   Statistics norm |
| 05 | 381 | 0.91 | C | FACTCHECK 只有 2 位 → 重算 | Institution-style   Statistics norm |
| 05 | 381 | 0.61 | B | FACTCHECK 有 3 位 | Institution-style   Cosine |
| 05 | 381 | 0.61 | B | FACTCHECK 有 3 位 | Institution-style   Cosine |
| 05 | 381 | 0.53 | C | FACTCHECK 无此串；出处 g1v cells（表 5.3，R6） | Institution-style   Functional score |
| 05 | 381 | 0.53 | C | FACTCHECK 无此串；出处 g1v cells（表 5.3，R6） | Institution-style   Functional score |
| 05 | 382 | 0.66 | C | FACTCHECK 只有 2 位 → 重算 | Random assignment   Weight norm |
| 05 | 382 | 0.77 | C | FACTCHECK 只有 2 位 → 重算 | Random assignment   Weight norm |
| 05 | 382 | 0.66 | C | FACTCHECK 只有 2 位 → 重算 | Random assignment   Statistics norm |
| 05 | 382 | 0.82 | C | FACTCHECK 只有 2 位 → 重算 | Random assignment   Statistics norm |
| 05 | 382 | 0.39 | C | FACTCHECK 无此串；出处 g1v cells（表 5.3，R6） | Random assignment   Cosine |
| 05 | 382 | 0.40 | C | FACTCHECK 无此串；出处 g1v cells（表 5.3，R6） | Random assignment   Cosine |
| 05 | 382 | 0.55 | B | FACTCHECK 有 3 位 | Random assignment   Functional score |
| 05 | 382 | 0.54 | B | FACTCHECK 有 3 位 | Random assignment   Functional score |
| 05 | 383 | 0.81 | C | FACTCHECK 无此串；出处 g1v cells（表 5.3，R6） | Random assignment   Weight norm |
| 05 | 383 | 0.82 | C | FACTCHECK 只有 2 位 → 重算 | Random assignment   Weight norm |
| 05 | 383 | 0.90 | B | FACTCHECK 有 3 位 | Random assignment   Statistics norm |
| 05 | 383 | 0.91 | C | FACTCHECK 只有 2 位 → 重算 | Random assignment   Statistics norm |
| 05 | 383 | 0.61 | B | FACTCHECK 有 3 位 | Random assignment   Cosine |
| 05 | 383 | 0.61 | B | FACTCHECK 有 3 位 | Random assignment   Cosine |
| 05 | 383 | 0.63 | C | FACTCHECK 无此串；出处 g1v cells（表 5.3，R6） | Random assignment   Functional score |
| 05 | 383 | 0.61 | B | FACTCHECK 有 3 位 | Random assignment   Functional score |
| 05 | 434 | 0.35 | C | FACTCHECK 只有 2 位 → 重算 | The \gls{ASR} of the victim edges stays low but does not go to zero, and in the last phase |
| 05 | 466 | 0.02 | A | 阈值/设计值/超参数 | Horizontal axis:     share of the body that is aggregated across edges (log scale), with t |
| 05 | 498 | 0.89 | C | FACTCHECK 只有 2 位 → 重算 | In the two clean edges the \gls{ASR} falls from 0.89--1.00 without defense to 0.25--0.50 w |
| 05 | 498 | 1.00 | C | FACTCHECK 只有 2 位 → 重算 | In the two clean edges the \gls{ASR} falls from 0.89--1.00 without defense to 0.25--0.50 w |
| 05 | 498 | 0.25 | A | 阈值/设计值/超参数 | In the two clean edges the \gls{ASR} falls from 0.89--1.00 without defense to 0.25--0.50 w |
| 05 | 498 | 0.50 | A | 阈值/设计值/超参数 | In the two clean edges the \gls{ASR} falls from 0.89--1.00 without defense to 0.25--0.50 w |
| 05 | 498 | 0.61 | B | FACTCHECK 有 3 位 | In the two clean edges the \gls{ASR} falls from 0.89--1.00 without defense to 0.25--0.50 w |
| 05 | 498 | 0.68 | C | FACTCHECK 只有 2 位 → 重算 | In the two clean edges the \gls{ASR} falls from 0.89--1.00 without defense to 0.25--0.50 w |
| 05 | 517 | 0.27 | C | FACTCHECK 只有 2 位 → 重算 | With $B=1$, the victim edges still have an \gls{ASR} of 0.27--0.41. |
| 05 | 517 | 0.41 | C | FACTCHECK 只有 2 位 → 重算 | With $B=1$, the victim edges still have an \gls{ASR} of 0.27--0.41. |
| 05 | 564 | 0.02 | A | 阈值/设计值/超参数 | No candidate lies in the shaded region: the candidates that cut the injection by more than |
| 05 | 566 | 0.58 | C | FACTCHECK 只有 2 位 → 重算 | It cut the injection by 0.58 and 0.44 on the two snapshots, at an accuracy cost of 0.032 a |
| 05 | 566 | 0.44 | C | FACTCHECK 只有 2 位 → 重算 | It cut the injection by 0.58 and 0.44 on the two snapshots, at an accuracy cost of 0.032 a |
| 05 | 574 | 0.98 | C | FACTCHECK 只有 2 位 → 重算 | The attacker edge is not affected ((c)): its \gls{ASR} goes from 0.999 to 0.98. |
| 05 | 575 | 0.71 | C | FACTCHECK 只有 2 位 → 重算 | The \gls{ASR} of all benign clients is 0.71 against 0.99 without defense, and the accuracy |
| 05 | 569 | 0.99 | C | FACTCHECK 无此串；出处 balance（加固分散 / 不设防） | The \gls{ASR} of all benign clients is 0.71 against 0.99 without defense, and the accuracy |
| 05 | 578 | 0.65 | C | FACTCHECK 只有 2 位 → 重算 | With concentrated attackers, the \gls{ASR} of all benign clients with hardening is 0.65, f |
| 05 | 578 | 0.06 | C | FACTCHECK 无此串；出处 balance（加固集中） | With concentrated attackers, the \gls{ASR} of all benign clients with hardening is 0.65, f |
| 05 | 578 | 0.10 | A | 阈值/设计值/超参数 | With concentrated attackers, the \gls{ASR} of all benign clients with hardening is 0.65, f |
| 05 | 610 | 0.81 | C | FACTCHECK 无此串；出处 E/analysis/ccsd5_verdict.json（不设防均值） | The no-defense \gls{ASR} in this setting is 0.81, the mean of three seeds. |
| 05 | 622 | 0.03 | A | 阈值/设计值/超参数 | A cache pool, which adds the latest upload of every other client to the clustering, repair |
| 05 | 642 | 0.75 | A | 阈值/设计值/超参数 | We first used the scores only, without discarding any upload, and asked whether they separ |
| 05 | 657 | 0.75 | A | 阈值/设计值/超参数 | The shaded     row is the score selected for the partition; the dotted line is 0.75.} |
| 05 | 681 | 0.07 | C | FACTCHECK 只有 2 位 → 重算 | In the same seed, the median score of the attackers follows the \gls{ASR} of the attacker  |
| 05 | 681 | 0.57 | C | FACTCHECK 只有 2 位 → 重算 | In the same seed, the median score of the attackers follows the \gls{ASR} of the attacker  |
| 05 | 725 | 0.70 | C | FACTCHECK 只有 2 位 → 重算 | A minority loses much more, up to 0.70, 0.38 and 0.79 of its uploads with filtering alone  |
| 05 | 725 | 0.38 | C | FACTCHECK 只有 2 位 → 重算 | A minority loses much more, up to 0.70, 0.38 and 0.79 of its uploads with filtering alone  |
| 05 | 725 | 0.79 | C | FACTCHECK 只有 2 位 → 重算 | A minority loses much more, up to 0.70, 0.38 and 0.79 of its uploads with filtering alone  |
| 05 | 726 | 0.77 | C | FACTCHECK 只有 2 位 → 重算 | A minority loses much more, up to 0.70, 0.38 and 0.79 of its uploads with filtering alone  |
| 05 | 726 | 0.41 | C | FACTCHECK 只有 2 位 → 重算 | A minority loses much more, up to 0.70, 0.38 and 0.79 of its uploads with filtering alone  |
| 05 | 726 | 0.86 | C | FACTCHECK 只有 2 位 → 重算 | A minority loses much more, up to 0.70, 0.38 and 0.79 of its uploads with filtering alone  |
| 05 | 768 | 0.09 | C | FACTCHECK 只有 2 位 → 重算 | Run alone in the flat setting, it lowers the \gls{ASR} to 0.09--0.13, but the accuracy fal |
| 05 | 768 | 0.13 | B | FACTCHECK 有 3 位 | Run alone in the flat setting, it lowers the \gls{ASR} to 0.09--0.13, but the accuracy fal |
| 05 | 768 | 0.42 | C | FACTCHECK 只有 2 位 → 重算 | Run alone in the flat setting, it lowers the \gls{ASR} to 0.09--0.13, but the accuracy fal |
| 05 | 768 | 0.62 | C | FACTCHECK 只有 2 位 → 重算 | Run alone in the flat setting, it lowers the \gls{ASR} to 0.09--0.13, but the accuracy fal |
| 05 | 768 | 0.84 | C | FACTCHECK 只有 2 位 → 重算 | Run alone in the flat setting, it lowers the \gls{ASR} to 0.09--0.13, but the accuracy fal |
| 05 | 769 | 0.89 | C | FACTCHECK 只有 2 位 → 重算 | Run alone in the flat setting, it lowers the \gls{ASR} to 0.09--0.13, but the accuracy fal |
| 05 | 771 | 0.11 | C | FACTCHECK 只有 2 位 → 重算 | Run together with statistics clustering, the full CCS lowers the accuracy by 0.11, 0.43 an |
| 05 | 771 | 0.43 | C | FACTCHECK 只有 2 位 → 重算 | Run together with statistics clustering, the full CCS lowers the accuracy by 0.11, 0.43 an |
| 05 | 771 | 0.50 | A | 阈值/设计值/超参数 | Run together with statistics clustering, the full CCS lowers the accuracy by 0.11, 0.43 an |
| 05 | 868 | 0.24 | 决定 | 小时：规则 1 位 → 0.2？ | Reference filtering        GPU-hours |
| 05 | 869 | 0.24 | 决定 | 小时：规则 1 位 → 0.2？ | Filtering with $B=1$       GPU-hours |
| 05 | 881 | 0.02 | A | 阈值/设计值/超参数 | \gls{ASR} in the victim edges, in the attacker     edge and over all benign clients under  |
| 05 | 893 | 0.94 | C | FACTCHECK 只有 2 位 → 重算 | In trigger margin the injection is 2.00, 2.00 and 1.75 without defense, 0.94, 1.20 and 1.0 |
| 05 | 912 | 0.72 | C | FACTCHECK 无此串；出处 balance（第 5.5 节小结） | Edge-shared blocks and pre-upload hardening lower the \gls{ASR} of the victim edges, by 0. |
| 05 | 912 | 0.41 | C | FACTCHECK 只有 2 位 → 重算 | Edge-shared blocks and pre-upload hardening lower the \gls{ASR} of the victim edges, by 0. |
| 05 | 912 | 0.99 | C | FACTCHECK 无此串；出处 balance（第 5.5 节小结） | Edge-shared blocks and pre-upload hardening lower the \gls{ASR} of the victim edges, by 0. |
| 05 | 913 | 0.98 | C | FACTCHECK 只有 2 位 → 重算 | Edge-shared blocks and pre-upload hardening lower the \gls{ASR} of the victim edges, by 0. |
| 05 | 914 | 0.78 | C | FACTCHECK 无此串；出处 balance（参照过滤） | Reference filtering alone lowers the \gls{ASR} of the attacker edge, to 0.78, but it weake |
| 05 | 916 | 0.6 | A | 阈值/设计值/超参数 | Reference filtering alone lowers the \gls{ASR} of the attacker edge, to 0.78, but it weake |
| 06 | 11 | 0.13 | B | FACTCHECK 有 3 位 | The backdoor propagates into clean victim edges via cloud aggregation in a sawtooth trajec |
| 06 | 11 | 0.27 | C | FACTCHECK 只有 2 位 → 重算 | The backdoor propagates into clean victim edges via cloud aggregation in a sawtooth trajec |
| 06 | 11 | 0.11 | C | FACTCHECK 只有 2 位 → 重算 | The backdoor propagates into clean victim edges via cloud aggregation in a sawtooth trajec |
| 06 | 11 | 0.22 | B | FACTCHECK 有 3 位 | The backdoor propagates into clean victim edges via cloud aggregation in a sawtooth trajec |
| 06 | 17 | 0.52 | C | FACTCHECK 无此串；出处 balance / 5.3-a | Keeping only the final residual block local to each edge ($B=1$) reduces victim-edge ASR o |
| 06 | 17 | 0.73 | C | FACTCHECK 只有 2 位 → 重算 | Keeping only the final residual block local to each edge ($B=1$) reduces victim-edge ASR o |
| 06 | 17 | 0.02 | A | 阈值/设计值/超参数 | A block-count sweep comparing $B=1$ against minimal cloud sharing ($B=4$, which retains $\ |
| 06 | 19 | 0.41 | C | FACTCHECK 只有 2 位 → 重算 | Pre-upload adversarial unlearning (SAU) reduces victim-edge ASR by $\approx 0.41$ on avera |
| 06 | 19 | 0.30 | A | 阈值/设计值/超参数 | By contrast, edge-reference filtering reaches inside the attacker edge ($0.781$) and aids  |
| 06 | 25 | 1.0 | C | FACTCHECK 只有 2 位 → 重算 | \paragraph{Internal validity.} Because Bad-PFL saturates near $1.0$, ceiling effects compr |
| 07 | 21 | 0.0009 | 决定 | 4 位速率（按定义写；3 位会把 0.0055 / 0.0049 都舍成 0.005 / 0.006，看不出「刚好不过 0.005」） | Each retraining took 75 steps with a learning rate of one tenth of the client learning rat |
| 07 | 46 | 0.18 | B | FACTCHECK 有 3 位 | At a learning rate of 0.1 with the linear head, the backdoor does disappear, but the clean |
| 07 | 46 | 0.43 | C | FACTCHECK 只有 2 位 → 重算 | At a learning rate of 0.1 with the linear head, the backdoor does disappear, but the clean |
| 07 | 46 | 0.06 | C | FACTCHECK 无此串；出处 E/analysis/d3pa2 或 d3_verdict.json（附录探针） | With a re-initialized head, the backdoor stays and the accuracy still falls by 0.06 to 0.1 |
| 07 | 46 | 0.10 | A | 阈值/设计值/超参数 | With a re-initialized head, the backdoor stays and the accuracy still falls by 0.06 to 0.1 |
