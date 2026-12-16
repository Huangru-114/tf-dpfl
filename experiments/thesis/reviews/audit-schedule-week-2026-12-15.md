# 本周全文检查与修改：半日计划（12-16 修订版：周四 12-17 — 周五 12-18 结束）

> 配套：`audit-checklist-2026-12-14.md`（下称「清单」，节号、P0 / P1 / N 编号都指它）、`repo-map-2026-12-14.md`。
> **12-16 修订**：周二、周三原定的 P0 与 5.1–5.3.2 核对没有做（时间用在第 2 章重写、标题层级、图注、触发器图上），整体顺延并压到周五结束。
> 第 1 章、第 2 章、摘要由你在 Overleaf 上改，不再占用下面的半日；你改完发回，我同步进仓库并对一遍 \gls / 引用 / 标签（不动措辞）。
> 行号指提交 `4db4705e`（第 3–7 章与导言区的新版）；`05:224` = `experiments/thesis/latex/Sections/05_evaluation.tex` 第 224 行。页码 = 该版编译出来的印刷页码。
> 每个半日约 3 小时，结束时把改动发给我（Overleaf 文件或直接说改哪句），我同步、更新 FACTCHECK、重新编译。

| 半日 | 做什么 | 打开哪些文件 | 产出 |
|---|---|---|---|
| **周四上午**（12-17） | **P0 快速拍板**（P0-2 五条文献、P0-4 有效数字、P0-5 表 5.4 的来源、P0-7 Overleaf 同步方式）+ **5.1 全部**：表 5.1–5.3、图 5.1–5.5（p. 71–80） | `05:29–337`；`python3 harness/thesis_numfmt.py`；`flr_verdict.json`、`g5_verdict.json`、`g1_verdict.json`（`3C`）、`decay_verdict.json`、`flat_verdict.json`、`mt_*_verdict.json`；FACTCHECK 5.2-S1…24 | P0 决定清单；P1-1 表注；P1-2 衰减措辞 |
| **周四下午** | **5.2 + 5.3 + 5.4–5.5**：表 5.4–5.7、图 5.6–5.19（p. 81–100）；重点是新合并的 5.3.3（清单 N2）与 `inconclusive` 那一半的语气 | `05:338–987`；`g1_verdict.json`（`3D`、`cells`）；`supp_verdict.json`、`p1_verdict.json`；`ccsd5_verdict.json`、`edge_ref_*`、`bnfd_verdict.json`、`bnfs_verdict.json`；`T/analysis/defense_balance.md` | 5.3.3 措辞定稿；P1-3、P1-4、P1-6 处理 |
| **周五上午**（12-18） | **第 6 章 + 第 3 章**：第 6 章逐句对第 5 章（RQ1–RQ3、6.4 局限要写进「没拿伪造攻击者打聚类」）；第 3 章表 3.1 / 图 3.1 / 威胁模型（p. 39–46、101–106） | `06_conclusion.tex` 全文；`03_adversary.tex`；`fedavg/utils/tier_split.py`、`fedavg/client/client_badpfl.py` | 第 6 章与第 5 章说法一致；清单 N4 |
| **周五下午** | **第 4 章 + 附录 A + 收尾**：表 4.1–4.9、图 4.1–4.3 对配置；4.5 差异表对 `AUDIT.md`、P0-3 红框结案；4.7 新说法（清单 N1）；附录表 A.1（p. 47–70、115–117）。收尾：同步你在 Overleaf 上改好的第 1、2 章与摘要，出终版 PDF + 修订对照 PDF | `04_methodology.tex`；`M/base.yaml`、`fedavg/config/alignment_p2.yaml`、`E/registry.yaml`、`M/AUDIT.md`、`fedavg/data/designed_partition.py` | 第 4 章核完；终版 PDF |

**穿插做**（不依赖别的部分）：P0-6 致谢、清单 N5（FACTCHECK 标「已不在正文」）、N6（方法名说明）。
**如果某个半日超时**：第 5 章不压缩；周五下午的第 4 章可以只核表 4.5–4.9 与 P0-3，其余放下周。

### 第 3–7 章新版页码对照（`4db4705e`）

| 节 | 页 | 节 | 页 |
|---|---|---|---|
| 第 3 章 / 3.3 | 39 / 44 | 5.1 / 5.1.5 | 71 / 78 |
| 第 4 章 / 4.3 | 47 / 49 | 5.2 | 81 |
| 4.4 / 4.6 / 4.7 | 59 / 63 / 67 | 5.3.1 / 5.3.2 / 5.3.3 / 5.3.4 | 84 / 87 / 89 / 95 |
| 5.4 / 5.5 | 96 / 97 | 第 6 章 / 6.4 | 101 / 104 |
| 附录 A | 115 | | |
