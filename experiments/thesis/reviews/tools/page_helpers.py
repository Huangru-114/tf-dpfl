"""page_helpers.py —— 写审读页数据文件的小工具（2026-12-04 从会话草稿整理）。

用法（在你的 gen.py 里）：
    import sys; sys.path.insert(0, "<仓库>/experiments/thesis/reviews/tools")
    from page_helpers import card, write, load, ok
    cards = [card("A", "名称", "出处", zh, en, [ok("要点")], rw_en, rw_zh), ...]
    write("<输出目录>/data.js", cards, qs)         # qs = 问题列表（可空）
    # 然后：python3 reviews/tools/build_review_page.py --data <输出目录>/data.js --block <块号> --out <输出目录>/index.html ...

卡片字段：id / name / src / zh / en / rv（审稿意见列表）/ 可选 rw_en、rw_zh（建议的改写）。
**zh 必须是 en 的逐句全译**（build_review_page.py 会检查，不达标拒绝生成）；英文栏为空或很短的说明卡不受影响。
rv 里每项是 (类型 t, 标题 n, 说明 s, 后续 f)：t ∈ ok / M / S / C（页面「怎么用」里有解释）。
"""
import json, re


def load(data_js_path):
    t = open(data_js_path, encoding="utf-8").read()
    return json.loads(re.search(r"var PARAS = (.*?);\n\nvar QS", t, re.S).group(1))


def card(id, name, src, zh, en, rv=None, rw_en=None, rw_zh=None):
    d = dict(id=id, name=name, src=src, zh=zh, en=en,
             rv=[dict(t=t, n=n, s=s, f=f) for (t, n, s, f) in (rv or [])])
    if rw_en:
        d["rw_en"] = rw_en
        d["rw_zh"] = rw_zh
    return d


def write(data_js_path, paras, qs=()):
    with open(data_js_path, "w", encoding="utf-8") as f:
        f.write("var PARAS = " + json.dumps(paras, ensure_ascii=False, indent=1)
                + ";\n\nvar QS = " + json.dumps(list(qs), ensure_ascii=False, indent=1) + ";\n")


ok = lambda n, s="", f="": ("ok", n, s, f)
