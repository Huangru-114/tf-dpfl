# Overleaf ↔ 分支对表（2026-12-11）

输入：作者 12-11 16:41 从 Overleaf 导出的 12 个文本文件（`overleaf_1211.zip`，不含图片、`lib/`、`kth/`、Overleaf 审阅批注）。
对比对象：`claude/gallant-feynman-tu090c` @ `dd736c91`。比较前统一了换行（Overleaf 文件末尾无换行，不算差异）。

| 文件 | Overleaf 是哪一版 | 处理 |
|---|---|---|
| `main.bib` / `01_introduction.tex` / `02_preliminaries_and_rw.tex` / `00_acronyms.tex` | 与分支相同 | 无 |
| `main.tex` | 11-30 版（`6a9291b0`）：摘要、致谢还是模板占位，没有 `\input{Sections/07_appendix}` | 用分支 |
| `03_adversary.tex` / `04_methodology.tex` | 12-05 之前的版本（`f5f7094`），作者没改过 | 用分支 |
| `05_evaluation.tex` | 12-05 之前的版本 + 作者改了 3 处：`\Cref{fig:gating} (a)`、`\Cref{fig:sawtooth} (a)`、`\cref{fig:decay} (a)`（图号与面板字母之间加空格） | 用分支 + 并入这 3 处 |
| `00_preamble.tex` | 作者填了课程 / 学位 / 作者 / 导师 / 考官；但**标题与关键词是模板占位**，且**缺少第 609–635 行的符号宏块**（`\thc` `\needsinput` `\graphicspath` 等，03 / 04 / 05 章在用 → Overleaf 上这些章会报未定义命令） | 用分支 + 并入作者填的字段 |
| `06_conclusion.tex` | 空章（只有 `\chapter{Conclusion}`） | 分支仍是旧 Conclusion；新第 6 章写好后整章替换，**本轮不上传** |
| `07_appendix.tex` | Overleaf 没有 | 上传 |

## 并入作者字段时改动的三处（要作者确认）
1. `\authorsLastname{Ziang}` / `\authorsFirstname{Gao}` → 姓 Gao、名 Ziang（封面印成「ZIANG GAO」）。
2. `\supervisorBsLastname{Sheng}` / `\supervisorBsFirstname{Liu}` → 姓 Liu、名 Sheng（「Ahmed Hussien, Sheng Liu」）。
3. `\hostcompany{Företaget AB}` 在 Overleaf 上被取消注释了 —— 这是模板示例公司，**没有并入**（保持注释）。另 `\courseCredits{30.0 }` 去掉了多余空格。

## 仍是占位（作者在 Overleaf 填）
`\kthid`、`\authorsSchool`、导师 A / B 与考官的 `KTHID` / `School` / `Department`（封面显示「*****School of XXX*****」）、TRITA 编号。

## 待作者定
- 图号与面板字母之间：作者定统一加空格（Sheng 的批注）→ 全部 19 处改成 `\cref{fig:x}~(a)`（不换行空格），含作者手改的 3 处。

编译：`harness/thesis_pdf.py build` → errors=0, undefined_refs=0, undefined_citations=1（`TODO-RoHFL2023`，原有）。
测试：全量 5 failed（`test_designed_partition` ×3、`test_report_figures` ×1、`test_thesis_figures` ×1），**改动前同样 5 条**（`git stash` 对照），与本次无关。
