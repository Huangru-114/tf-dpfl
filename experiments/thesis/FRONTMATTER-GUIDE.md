# 前置部分与附录：写在哪里、还差什么（2026-12-05）

> 全书是一个 LaTeX 项目（`experiments/thesis/latex/`）。前置部分（标题页、摘要、致谢）**不在** `Sections/01…06` 里，而在两个文件：
> - `Sections/00_preamble.tex`：**填表式**的信息（标题、学位、课程、作者、导师、考官、关键词、TRITA 编号、答辩安排）。
> - `main.tex` 第 20–75 行：**写文字**的地方（英文摘要、瑞典语摘要、致谢）。
> 附录是 `Sections/07_appendix.tex`，已在 `main.tex` 里 `\input`。

## 一、已经写好的（草稿，需要你读过认可）

| 内容 | 位置 | 状态 |
|---|---|---|
| 论文标题与副标题（英文、瑞典文） | `00_preamble.tex` 第 229–234 行 | 已填；副标题 "How an Optimized Trigger Spreads Across Institutions and What an Edge Server Can Do About It" 你要认可 |
| 英文摘要（约 340 词，三段，无引用、缩写已展开） | `main.tex` 第 29–40 行 | 草稿；**摘要最后要按第 6 章定稿后的结论再核一遍** |
| 瑞典语摘要 | `main.tex` 第 49–55 行 | 草稿；**我的瑞典语没有人核过，请母语者或导师看一遍**（专业术语如 "edge-servrar"、"bakdörrsattack"、"batchnormalisering" 要核） |
| 关键词（英 / 瑞，一一对应，7 个） | `00_preamble.tex` 第 461–462 行 | 已填 |
| 致谢 | `main.tex` 第 65–72 行 | 只有两句占位，**必须由你自己写**（只有你知道该谢谁）；末尾已指向 1.7 的生成式 AI 声明 |
| 附录 A：重训探针（对应 4.8 与 5.3.1 里的「??」） | `Sections/07_appendix.tex` | 已写；表 A.1 的 12 档数字已对 `analysis/d3pa2_frozen.json` 逐档核过 |
| 「Host company」一行 | `00_preamble.tex` | 已注释掉（没有合作公司） |

## 二、只有你能填的（我不能编）——都在 `00_preamble.tex`

| 要填什么 | 行（约） | 现在的值 | 怎么填 |
|---|---|---|---|
| 学位名称 `\degreeName` | 247 | `*****Unknown degree*****` | 例如 `Degree of Master of Science in Engineering` 或 `Master's degree`（看你的学位证） |
| 学科 `\subjectArea` | 250 | `*****Unknown subject area*****` | 例如 `Computer Science` |
| 学位周期 `\courseCycle` | 241 | `XXX` | 硕士写 `2` |
| 课程号 `\courseCode` | 242 | `XX100X` | 你的毕业设计课程号 |
| 学分 `\courseCredits` | 243 | `XXX` | 例如 `30.0` 或 `15.0` |
| 项目代码 `\programcode` | 246 | `TXXXX` | 你的硕士项目代码（形如 `TCSCM`） |
| 作者 | 335–340 | `Fake A. Student` | 姓、名、KTH 邮箱、KTH ID、所属学院 |
| **第二作者** | 355–361 | `Fake B. Student` | 若只有一位作者，**整段删除或注释掉**（标题页、版权行里的 "and Fake B. Student" 才会消失） |
| 导师 A / B / C | 371–398 | 三位虚构导师 | 填真实导师；不是三位就删多余的块；校外导师用 `\supervisorCsOrganization` |
| 考官 | 426–432 | `ExaminersFirstname` | 考官的姓名、邮箱、KTH ID、学院、系 |
| 学院缩写 | 所有 `\schoolAcronym{XXX}` | `XXX` | `EECS` 等 |
| TRITA 编号 | 486 | `TRITA -- XXX-EX`、`2025:0000` | 由学院在你提交最终版时给你；现在可以不动 |
| 答辩安排 | 466–470 | 2022 年的示例 | 考官排好答辩后再填；之前可以不动 |

填完后重新编译，PDF 第 1 页的 `*****Unknown …*****`、`FAKE …`、`XXX` 都应消失；`grep -n "XXX\|Fake\|Unknown" ` 用来检查。

## 三、还没有、也不属于「填表」的

- **瑞典语摘要的核对**（见上）。
- **符号表 `\nomenclature` 仍是空的**（等你的符号明细，见 `NOTATION.md`）。
- **生成式 AI 声明**在 1.7；KTH 模板要求你自己确认它是否完整（交接里提过：它没写「起草英文段落与逐句中文翻译」）。
