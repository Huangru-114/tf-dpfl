#!/usr/bin/env python3
"""build_review_page.py —— 由模板 + 一块的数据文件生成「审读页面」的 HTML（只用标准库）。

用法（在仓库根目录）：
  python3 experiments/thesis/reviews/tools/build_review_page.py \\
      --data <本块数据 .js> --block b7r1 --out <输出 .html> \\
      --title "4.4 节审读台" --h1 "第 ⑦ 块审读台" --h2 "第 ⑦ 块：4.4 实验设置" \\
      --lead "对应论文 4.4 节。……" --qlead "……" --export "第 ⑦ 块审读意见（页面导出）"

数据文件格式见 `example-data-b6r2.js`（`var PARAS = [...]` 与 `var QS = [...]` 两段，是 JS，不是 JSON）。
**坑**：数据里的换行必须写成 `\\n`（反斜杠加 n），不要在 JS 字符串里放真实换行，否则页面脚本语法错误、整页空白。
发布前用 node 查语法：
  node -e "const s=require('fs').readFileSync('<out>.html','utf8');const m=s.match(/<script>([\\s\\S]*)<\\/script>/);new Function(m[1]);console.log('ok')"
发布：Artifact 工具，`capabilities: {"db": {}}`、`icon: "review"`（见 ../../current-focus.md 的「审读界面」一节）。
"""
import argparse, pathlib, re, sys

p = argparse.ArgumentParser()
p.add_argument("--template", default=str(pathlib.Path(__file__).with_name("review-page-template.html")))
p.add_argument("--data", required=True)
p.add_argument("--block", required=True, help="文档号前缀，如 b7r1（第 ⑦ 块第 1 轮）")
p.add_argument("--out", required=True)
for k in ("title", "h1", "h2", "lead", "qlead", "export"):
    p.add_argument("--" + k, required=True)
a = p.parse_args()
t = pathlib.Path(a.template).read_text(encoding="utf-8")
d = pathlib.Path(a.data).read_text(encoding="utf-8")
if "var PARAS" not in d or "var QS" not in d:
    sys.exit("数据文件里要有 var PARAS 与 var QS")
for tok, val in (("__TITLE__", a.title), ("__H1__", a.h1), ("__BLOCK__", a.block), ("__H2__", a.h2),
                 ("__LEAD__", a.lead), ("__QLEAD__", a.qlead), ("__EXPORT__", a.export)):
    if tok not in t:
        sys.exit("模板缺占位符 " + tok)
    t = t.replace(tok, val)
t = t.replace("/*__DATA__*/", d)
pathlib.Path(a.out).write_text(t, encoding="utf-8")
print("wrote", a.out, len(t))
