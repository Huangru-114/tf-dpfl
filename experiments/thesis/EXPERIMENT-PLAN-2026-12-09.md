# 剩余实验计划（2026-12-09；BNFS 回传之后）

> 依据：导师 12-07 意见（原话见第〇节）、`REVISION-PLAN-2026-12-07.md`（用户 12-07 答复）、预注册 N-019 … N-023（`experiments/defense/edge-native/FINDINGS.md`）。
> 机时一律是**估计**（一卡三跑每 run 约 1.5 GPU 小时，F-146）；FLTrust 根客户端的额外开销与平铺臂的显存都**没测过**。

## 〇、导师原话（12-07）

> 整体来看 实验工作量和研究逻辑还可以 不过实验严谨性公平性可能需要再check一下
> - ① 50页 4.3.1.D3 可以补充补充自适应攻击者伪造 BN 统计量 因为性价比高 呼应前文
> - ② 89页 5.4.Baselines太弱 可以补第一个高参与率 Median 同时增加至少一种适用于当前hierarchical setting的代表性防御方法 BadNets Blended DBA 等较弱攻击可以不跑
> - ③ Flat 和 hierarchical setting好像存在多个混杂变量 可以建立一组真正 matched的flat/hierarchical experiments 保持模型、BN policy、data partition、attacker identities 和训练预算一致 只改变 aggregation topology
> - ④ 有效数字要全文保持一致
>
> 感觉做的差不多了 可以尽快补充完几个小实验 写完thesis 然后安排答辩

## 一、已完成

| 组 | 对应 | 结果 |
|---|---|---|
| BNFC（B = 1 集中 × 伪造 traj × 只打分，3 种子） | ① | 检测被绕过：参照打分区分度 ≈ 1.0 → 0.56–0.59，漏网 68–95%；受害边缘攻击成功率 +0.16–0.27（F-145） |
| **BNFS**（安慰剂：同样大小、方向随机，3 种子） | ① | **`forged_effect_supported`**：随机扰动只给 +0.03–0.08，且极易被认出（区分度 ≈ 1.0）→ 绕过检测与削弱隔离都来自伪造的**方向**（F-147） |

## 二、还要跑的（代码、登记、判定脚本都已就绪）

| 顺序 | 组 | run | 机时（估） | 对应意见 | 回答什么 | 判定 |
|---|---|---|---|---|---|---|
| 1 | **BNFD**：分散 [3,3,2,2] × B = 0 × 只打分 × {诚实, 伪造 traj} × s42–44 | 6 | 9 | ① | 论文 5.2 里「统计量范数 AUROC 0.90–0.91」是分散布点、B = 0 下的数；BNFC 是集中 × B = 1，对不上。BNFD 在**同一设定**下问：伪造能不能把这个分数抹掉（问题 1）、要不要付攻击代价（问题 2） | N-020，`bnf_verdict.py dispersed` |
| 1 | **MEDH**：集中 × B = 0 × **参与率 0.2**（每次边缘聚合 5 个上传）× {不设防, 边缘层中位数} × s42–44 | 6 | 9 | ② 前半 | 原表 5.5 的中位数每次只有 2–3 个上传（2 个数的中位数 = 平均），不是公平检验。把参与率翻倍、对照同样翻倍，看中位数在「能起作用」的条件下有没有用 | N-021，`baseline_verdict.py medh` |
| 1 | **MTH1**：4 边缘 × R = 1 × 300 云轮 × {集中, 分散} × s42–44 | 6 | 9 | ③ | 「只改聚合频率」那一半：与 SNAP（R = 5）只差上云频率 | N-023，`matched_topology.py` |
| 1 | **MTF**：1 边缘 × `virtual_groups: 4` × 300 轮 × {集中, 分散} × s42–44 | 6 | 9 | ③ | 真正匹配的平铺：模型、BN 策略、划分（逐索引）、攻击者编号、每有效轮选人、lr 日程、评估网格都与分层相同，**只差聚合拓扑**。与 H1 合起来把差别拆成「频率」与「两级分组」两部分 | N-023 |
| 1 | **FLTP**：FLTrust 探路，集中 × s42 × 4 云轮，同配置两次 | 2 | < 1 | ② 后半 | 确定性、无崩溃、每个边缘轮都有信任分、良性端信任分不全为 0 —— 过了才交 FLT | `baseline_verdict.py fltp` |
| 2 | **FLT**：边缘层 FLTrust × B = 0 × 参与率 0.1 × {集中, 分散} × s42–44，对照 = SNAP | 6 | 9–11 | ② 后半 | 「适用于分层设定的代表性防御」：边缘可信且有 500 张干净图 = FLTrust 的根数据集，不加新假设；逐上传打分、不靠多数良性，每次 2–3 个上传也成立 → 直接进表 5.5 | N-022，`baseline_verdict.py flt` |

合计 **32 run，约 46–48 GPU 小时**（一周预算约 100）。第 1 批 26 run 可以一次交，FLT 等 FLTP 回传（约 1 小时）。

集群命令（`git pull` 之后）：

```bash
PACK=3 PROBE_K=2 RUN_GROUPS="BNFD MEDH MTH1 MTF" bash experiments/defense/edge-native/submit.sh
RUN_GROUPS=FLTP bash experiments/defense/edge-native/submit.sh
```

FLTP 判 `pass` → `registry.yaml` 的 `available` 加 `fltp-ok` → **不带 `--group`** 全量 materialize → 提交 → `PACK=3 RUN_GROUPS=FLT bash …/submit.sh`。

## 三、待你决定的可选项

| 组 | run | 机时 | 什么时候要 | 建议 |
|---|---|---|---|---|
| MEDH 分散布点 | 6 | 9 | 你 12-07 定了「先做集中」。集中格判 `meets_goal` / `partial` 时补分散，表 5.5 两列才齐；判 `no_effect` 可以不补，写「集中布点下已无效」 | 看集中结果 |
| BNFCF 重设计（B = 1 分散 × 伪造 × 参照过滤 + 缺的「伪造 × 不设防」一臂） | 6–9 | 9–13 | 只在你想写「伪造能打穿过滤」时需要。BNFS 去掉了一条暂停理由，另一条（缺不设防臂）还在 | 不做；论文写「过滤下未测」 |
| BadNets 单格（集中 × B = 0 × 3 种子） | 3 | 4.4 | 导师说可以不跑、你说不跑；答辩被问「固定触发器会不会跨边缘传播」时才有用 | 不做，写进局限 |

## 四、每组结果回来后论文怎么改

| 组 | 填哪里 | 结果不同时 |
|---|---|---|
| BNFS（已回） | 5.x `sec:eval-adaptive` 加一段 B = 1 集中的结果：检测被绕过 + 受害边缘 +0.16–0.27，安慰剂 +0.03–0.08 | — |
| BNFD | 同一节主体；4.3.1 D3 的结论句 | `stats_forgeable` → 5.2 的统计量分数要加「对自适应攻击者不稳健」；`stats_robust` → 反过来是一条正面结果 |
| MEDH | 5.4 `sec:baselines-median`，表 5.5 加一行 | 有效 → 「中位数在参与率 0.2 下有效」改写 5.4 的结论；无效 → 删掉「不是公平检验」的限定 |
| FLT | 5.4 `sec:baselines-fltrust`，表 5.5 加两行 | 拦得住 → 要讨论它与本文防御的关系（同样用干净集）；拦不住 → 支持「边缘看不出谁在投毒」的主线 |
| MTH1 / MTF | 5.x `sec:topology`；4.x「两种平铺设置」表 | `hier_amplifies` → 支持「云聚合时跨边缘扩散」；`topology_neutral` → 原来平铺 vs 分层的差别来自混杂变量，相关结论要收窄 |

## 五、非实验的收尾

1. 有效数字：162 处 2 位比率回判定 JSON 取 3 位（`experiments/thesis/analysis/numfmt_issues.json`），可以和实验并行做。
2. 图的格式（导师 Overleaf 批注）：你说之后处理。
3. 全部数据回来后：FACTCHECK 补出处、REPORT 补新组、编译全文 + 修订对照 PDF 发导师。
