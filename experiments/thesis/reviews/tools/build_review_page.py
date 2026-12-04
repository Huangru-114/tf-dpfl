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
import argparse, json, pathlib, re, sys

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

# ---- 硬检查：「中文」栏必须是英文栏的逐句全译，不许写成概括 ----
# 起因（2026-12-04，作者指出）：审读页的中文栏曾被越写越短，变成概括而不是原文的译文。
# 规则：英文栏（en / rw_en）超过 150 字符时，对应的中文栏（zh / rw_zh）长度不得低于它的 0.28 倍，
# 且句数不得少于英文句数的 0.7 倍（英文句数 ≥ 3 时才查）。概括性的说明卡（英文栏为空或很短）不受影响。
# 某张卡确有理由例外，在该卡里写 "nolint": true，并在对话里说明理由。
def _lint(data_js):
    m = re.search(r"var PARAS\s*=\s*(\[.*?\])\s*;\s*var QS", data_js, re.S)
    if not m:
        sys.exit("无法解析 var PARAS（lint 需要它是合法 JSON 数组）")
    paras = json.loads(m.group(1))
    bad = []
    for c in paras:
        if c.get("nolint"):
            continue
        for zk, ek in (("zh", "en"), ("rw_zh", "rw_en")):
            en, zh = c.get(ek, "") or "", c.get(zk, "") or ""
            if len(en.strip()) < 150:
                continue
            ratio = len(zh) / len(en)
            # 句数：句点（或问号、叹号）后跟空白或行尾；不数单个大写字母的缩写（"S."）、"al." / "et al."、
            # 公式编号 "(2.1)" 前的句点；表格（含 " | "）按行比较，不数句子。
            if " | " in en:
                n_en = 0
            else:
                n_en = len([m for m in re.finditer(r"([A-Za-z0-9\)\]])([.?!])(?=\s|$)", en)
                            if not re.search(r"(^|[\s(])[A-Z]$", en[:m.end() - 1]) and not en[:m.end() - 1].endswith((" al", " seq"))
                            and not re.match(r"\s*\(\d+\.\d+\)", en[m.end():])])
            n_zh = len(re.findall(r"[。？！；]", zh))
            if ratio < 0.28:
                bad.append("卡 %s：%s 只有 %s 的 %.2f 倍（要求 ≥ 0.28），像是概括而不是译文" % (c.get("id"), zk, ek, ratio))
            elif n_en >= 3 and n_zh < 0.7 * n_en:
                bad.append("卡 %s：%s 有 %d 句，%s 有 %d 句，少于 0.7 倍，像是漏译" % (c.get("id"), zk, n_zh, ek, n_en))
    if bad:
        sys.exit("中文栏不是逐句全译，拒绝生成：\n  " + "\n  ".join(bad))
_lint(d)
for tok, val in (("__TITLE__", a.title), ("__H1__", a.h1), ("__BLOCK__", a.block), ("__H2__", a.h2),
                 ("__LEAD__", a.lead), ("__QLEAD__", a.qlead), ("__EXPORT__", a.export)):
    if tok not in t:
        sys.exit("模板缺占位符 " + tok)
    t = t.replace(tok, val)
t = t.replace("/*__DATA__*/", d)
pathlib.Path(a.out).write_text(t, encoding="utf-8")
print("wrote", a.out, len(t))
