# 本周全文检查与修改：半日计划（2026-12-15 周二 — 12-19 周六）

> 配套：`audit-checklist-2026-12-14.md`（下称「清单」，节号、P0 / P1 编号都指它）、`repo-map-2026-12-14.md`。
> 页码 = `thesis-2026-12-14.pdf` 的印刷页码；`05:233` = `experiments/thesis/latex/Sections/05_evaluation.tex` 第 233 行。
> 每个半日约 3 小时。**每个半日结束**：把改动发给我（Overleaf zip 或直接说改哪句），我同步进仓库、更新 FACTCHECK、重新编译，第二天早上你拿到新 PDF。
> 安排原则：先第 5 章（结论），再第 6 章 / 摘要 / 第 1 章（结论的复述），然后第 4、3 章（设置），最后第 2 章（文献）。周六上午是缓冲。

| 半日 | 做什么 | 打开哪些文件 | 产出 |
|---|---|---|---|
| **周二上午**（12-15） | **P0 全部过一遍**（清单第 1 节）：能当场定的直接定 —— P0-4 有效数字 11 处、P0-5 表 5.4 的来源、P0-7 Overleaf 有无新改动；P0-3 红框先找你的 Phase 1 复现数字；P0-1 / P0-2 列出要下载的 6 篇原文 | `04:706–710`；`python3 harness/thesis_numfmt.py`；`T/analysis/numfmt_triage.md`；`M/analysis/g1_verdict.json`；`main.bib` 中 `kerckhoffs1883cryptographie`、`LP2024`、`hsieh2020non`、`GDPR2016`、`CCPA2018` | P0 的决定清单；需要下载的文献清单 |
| **周二下午** | **5.1.1–5.1.3**：表 5.1、图 5.1、图 5.2、表 5.2、图 5.3 + 正文的探索性读数（p. 69–75） | `05:29–209`；`M/registry.yaml`；`flr_verdict.json`、`g5_verdict.json`、`g1_verdict.json`（`3C`）；`T/FIGURE-NOTES.md` 图 5.1–5.3；FACTCHECK 5.2-S1…17 | 表 5.1 核完；P1-1 的表注；探索性句子的措辞 |
| **周三上午**（12-16） | **5.1.4–5.1.5 + 5.2**：图 5.4（P1-2 衰减措辞）、表 5.3、图 5.5、图 5.6、表 5.4（p. 74–81） | `05:210–458`；`decay_verdict.json`、`flat_verdict.json`；`mt_collocated_verdict.json`、`mt_distributed_verdict.json`；`g1_verdict.json`（`3D`、`cells`）；`M/FINDINGS.md` F-085 | P1-2 的改法定下来；P1-3、P1-6 处理 |
| **周三下午** | **5.3.1–5.3.2**：图 5.7–5.11、表 5.5（共享块、块数、威胁边界、白盒、加固，p. 81–87） | `05:459–637`；`supp_verdict.json`（`d1`、`d2`）；`d3_verdict.json`（`pb`）；`p1_verdict.json`、`h1_pre_verdict.json`、`p0/…screen.json`；`python3 harness/g6_verdict.py` | 单种子处是否都标了；「两边缘平均」口径 |
| **周四上午**（12-17） | **5.3.3–5.3.5**：图 5.12–5.17、表 5.6（统计量聚类、参照打分与过滤、自适应攻击者、客户端对抗训练，p. 86–94） | `05:638–872`；`ccsd5_verdict.json`、`ccsdp_verdict.json`、`bns_verdict.json`、`edge_ref_probe.json`、`edge_ref_filter_verdict.json`、`bnfd_verdict.json`、`bnfs_verdict.json`；FACTCHECK 5.3.4-a…m | P1-4「反馈循环」措辞；`inconclusive` 那一半的语气 |
| **周四下午** | **5.4–5.5 + 第 6 章**：表 5.7、图 5.18–5.19，然后第 6 章逐句对第 5 章（清单「第 6 章、摘要、第 1 章」表的前 7 行；p. 94–104） | `05:873–1031`；`T/analysis/defense_balance.md`；`flt_*_verdict.json`、`medh_verdict.json`；`06_conclusion.tex` 全文 | 第 6 章与第 5 章说法一致；6.4 局限清单补全 |
| **周五上午**（12-18） | **摘要 + 第 1 章 + 第 3 章**：两份摘要（重点核种子 44 拓扑与 FLTrust）、第 1 章（RQ 与第 6 章对应、1.7 生成式 AI 声明）、第 3 章表 3.1 / 图 3.1 / 威胁模型（p. 1–5、39–45） | `main.tex:22–65`；`01_introduction.tex`；`03_adversary.tex`；`fedavg/utils/tier_split.py`、`fedavg/models/cnn.py`、`fedavg/attack/backdoor_eval.py` | 摘要定稿；1.7 声明的写法（与导师确认） |
| **周五下午** | **第 4 章 + 附录 A**：表 4.1–4.9、图 4.1–4.3 对配置与代码；4.5 差异表对 `AUDIT.md`；附录表 A.1（p. 46–68、115–116） | `04_methodology.tex`；`M/base.yaml`、`fedavg/config/alignment_p2.yaml`、`E/registry.yaml`、`E/p0_configs.yaml`、`M/AUDIT.md`、`fedavg/data/designed_partition.py`；`d3pa2_frozen.json` | 表 4.5 逐项核完；P0-3 红框结案 |
| **周六上午**（12-19，缓冲） | **第 2 章文献**：9 处待核（清单第 2 章第一张表）+ P0-1 RoHFL；表 2.1–2.7 抽查；收尾：致谢（P0-6）、P1-5 / P1-7 | 已下载的原文；`02_preliminaries_and_rw.tex:291–339、559–667`；`E/LITERATURE.md`；FACTCHECK 2.9 节 | 文献核完；我出最终 PDF + 修订对照 PDF |

**如果某个半日超时**：第 5 章的半日不压缩，顺延；周六上午的文献可以拆一部分到周五晚上，或者只做 P0-1 和 2.9 节，表 2.1–2.7 的抽查放到下周。
**如果还要「用自己的话改写」我起草的段落**：这是另一份工作量（第 4 章第一稿、第 6 章、摘要），本周排不下全部；建议先做摘要和第 6 章（考官最先读），我可以先把全文逐段标出「我起草 / 你写 / 你改过」。
