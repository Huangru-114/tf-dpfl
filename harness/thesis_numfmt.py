#!/usr/bin/env python3
"""论文有效数字检查（导师意见：全文统一；规则由用户 2026-12-07 确认，REVISION-PLAN 第四节）。只报告、不改文件。

    python3 harness/thesis_numfmt.py                       # 扫 experiments/thesis/latex/Sections/*.tex
    python3 harness/thesis_numfmt.py --json out.json       # 另存逐条清单

规则：
  [0, 1] 内的比率（ASR、精度、AUROC、精度降、漏网率、灌入 / 洗掉量 …）→ 3 位小数（0.996、0.002、0.780）；
  区间两端同精度（0.510--0.620）；事先定义的阈值 / 目标与超参数按定义写，不补零（0.5、0.02、0.10、学习率 0.01）；
  百分比 → 1 位小数（只查写了小数的百分比：75.0\\%；整数百分比是配置，如 10\\% 恶意端，不查）；
  margin → 2 位；GPU 小时 / 墙钟小时 → 1 位；GiB → 整数；计数、轮次 → 整数。
**改 2 位为 3 位必须回判定 JSON / FACTCHECK 取数，不能补 0** —— 所以本工具只列清单。

归类是启发式的（按所在句子的关键词）：跳过注释、display 公式、\\cite / \\label / \\ref / \\includegraphics 的参数、
指数（0.992^t）与年份；句子里有阈值 / 超参数词时不按比率查。表格里的数按行首标签与表头归类（同样的关键词）。

豁免（A 类：阈值、设计值、超参数、按定义精确的值）：在**同一行**末尾写注释
    % numfmt-ok: 0.10 0.30 -- 设计值
冒号后、`--` 前列出的数在这一行不报；不列数（`% numfmt-ok -- 理由`）= 整行不报。理由必填（`--` 之后）。
豁免只认写出来的数，改了数就会重新报；`unused_marks()` 找出不再对应任何报告的豁免（陈旧标记）。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTIONS = ROOT / "experiments/thesis/latex/Sections"

NUM = re.compile(r"(?<![\w.\\])(\d+\.\d+)(?!\d|\.\d|\s*\^)")
RANGE = re.compile(r"(?<![\w.])(\d+\.\d+)\s*(?:--|–)\s*(\d+\.\d+)(?!\d|\.\d)")
PCT = re.compile(r"(?<![\w.])(\d+\.\d+)\s*\\%")
ARG_CMDS = re.compile(r"\\(?:cite[tp]?|label|ref|cref|Cref|eqref|includegraphics|todo|url|href|needsinput)\*?(?:\[[^\]]*\])?\{[^}]*\}")
OPTS = re.compile(r"\\begin\{[a-z*]+\}\[[^\]]*\]|\[[^\]\n]*=[^\]\n]*\]")
CITED_WORDS = ("original paper", "the authors report", "reports a", "reported by", "reports an")
DISPLAY = re.compile(r"\\begin\{(equation|align|gather|multline)\*?\}.*?\\end\{\1\*?\}", re.S)

THRESHOLD_WORDS = ("threshold", "goal", "limit", "at most", "at least", "nominal", "target", "learning rate",
                   "momentum", "epsilon", "decay", "\\rho", "dirichlet", "strength", "lambda", "\\alpha", "alpha",
                   "participation rate", "rate of 0.", "tolerance", "\\theta", "margin of", "temperature", "weight decay",
                   "\\le", "\\geq", "\\ge ", ">=", "<=", "τ", "\\tau", "cutoff", "cut-off",
                   "means", "exceed", "they set", "the share is", "share to")
RATIO_WORDS = ("asr", "accuracy", "auroc", "drop", "cost", "share", "rate", "score", "fraction", "injection",
               "wash", "jump", "recovery", "precision", "recall", "tpr", "fpr", "pass", "leak", "attack success")
MARGIN_WORDS = ("margin",)
HOUR_WORDS = ("gpu-hour", "gpu hour", "hours", "wall-clock", "wall clock")
GIB_WORDS = ("gib",)


def decimals(tok: str) -> int:
    return len(tok.split(".", 1)[1]) if "." in tok else 0


def strip_comments(line: str) -> str:
    out, i = [], 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line):
            out.append(line[i:i + 2])
            i += 2
            continue
        if c == "%":
            break
        out.append(c)
        i += 1
    return "".join(out)


def expected(context: str, value: float, local: str | None = None, table_cell: bool = False) -> tuple[str, int | None]:
    """(类别, 期望小数位数)。期望 None = 不查（阈值 / 超参数 / 大于 1 且无单位）。
    local = 数字前后几十个字符：单位（margin / 小时 / GiB）与阈值词只看这里（长句里别处的词不算）；比率词看整句。
    table_cell：表格里 [0, 1] 内、没有单位 / 阈值词的数默认按比率查（本文表格里的小数几乎都是比率）。"""
    c = context.lower()
    l = c if local is None else local.lower()
    if any(w in l for w in MARGIN_WORDS):
        return "margin", 2
    if any(w in l for w in HOUR_WORDS):
        return "hours", 1
    if any(w in l for w in GIB_WORDS):
        return "gib", 0
    if any(w in l for w in THRESHOLD_WORDS):
        return "threshold", None
    if 0.0 <= value <= 1.0 and (table_cell or any(w in c for w in RATIO_WORDS)):
        return "ratio", 3
    return "other", None


LOCAL_BEFORE, LOCAL_AFTER = 40, 25
# 引文的数字（别人论文里的值）按原文精度写，不按本文规则查
CITED_FILES = ("02_preliminaries_and_rw.tex",)


def _drop_braced(text: str, cmd: str) -> str:
    """去掉 \\cmd{…}（花括号配对、可跨行），换成同样多的换行（行号不变）。"""
    out, i, key = [], 0, "\\" + cmd + "{"
    while True:
        j = text.find(key, i)
        if j < 0:
            out.append(text[i:])
            return "".join(out)
        out.append(text[i:j])
        k, depth = j + len(key), 1
        while k < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[k], 0)
            k += 1
        out.append("\n" * text[j:k].count("\n"))
        i = k


def _clean(text: str) -> str:
    text = _drop_braced(text, "needsinput")
    text = DISPLAY.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    lines = [strip_comments(l) for l in text.split("\n")]
    return "\n".join(OPTS.sub("", ARG_CMDS.sub("", l)) for l in lines)


def _sentences(line_texts):
    """[(行号, 行)] → [(起始行号, 句子, [(行号, 行内偏移起点)])]：按句号切，表格行各自成句。"""
    out, buf, start = [], [], None
    for ln, t in line_texts:
        if "&" in t and t.rstrip().endswith("\\\\"):
            if buf:
                out.append((start, " ".join(x for _, x in buf), list(buf)))
                buf, start = [], None
            out.append((ln, t, [(ln, t)]))
            continue
        if not t.strip():
            if buf:
                out.append((start, " ".join(x for _, x in buf), list(buf)))
                buf, start = [], None
            continue
        if start is None:
            start = ln
        buf.append((ln, t))
    if buf:
        out.append((start, " ".join(x for _, x in buf), list(buf)))
    return out


MARK = re.compile(r"(?<!\\)%\s*numfmt-ok(?::\s*(?P<nums>[0-9.\s]+?))?\s*--\s*(?P<why>\S.*)$")


def marks(text: str) -> dict:
    """{行号: 豁免的数的集合；None = 整行}。没写理由的标记不算（见 MARK）。"""
    out = {}
    for i, line in enumerate(text.split("\n"), 1):
        m = MARK.search(line)
        if m:
            out[i] = set(m.group("nums").split()) if m.group("nums") else None
    return out


def _exempt(mk: dict, line, tok: str) -> bool:
    if line not in mk:
        return False
    return mk[line] is None or tok in mk[line] or any(p in mk[line] for p in tok.split("--"))


def scan_text(text: str, name: str = "<text>", table_header: str = "", use_marks: bool = True) -> list:
    """一段 tex 源码 → 不符合规则的数字清单（同一行的 `% numfmt-ok` 豁免过的不报，use_marks=False 时也报）。"""
    raw = scan_text(text, name, table_header, use_marks=False) if use_marks else None
    if raw is not None:
        mk = marks(text)
        return [i for i in raw if not _exempt(mk, i["line"], i["number"].rstrip("%"))]
    lines = _clean(text).split("\n")
    issues = []
    header = table_header
    for start, sent, parts in _sentences(list(enumerate(lines, 1))):
        is_row = len(parts) == 1 and "&" in sent
        if is_row and ("\\toprule" in sent or not re.search(r"\d\.\d", sent)):
            header = sent
        if "\\midrule" in sent or "\\toprule" in sent:
            continue
        if is_row:
            cells = sent.rstrip().rstrip("\\").split("&")
            hcells = header.rstrip().rstrip("\\").split("&") if header else []
            units = [(cells[0] + " " + (hcells[i] if i < len(hcells) else ""), cell) for i, cell in enumerate(cells)]
            units = [(ctx, cell) for i, (ctx, cell) in enumerate(units) if i > 0]
        else:
            units = [(sub, sub) for sub in re.split(r"(?<=[.;:])\s+(?=[A-Z\\])", sent)]
        for ctx, sub in units:
            cited = any(w in ctx.lower() for w in CITED_WORDS)
            ranges = [(m.group(1), m.group(2)) for m in RANGE.finditer(sub)]
            for a, b in ranges:
                if decimals(a) != decimals(b):
                    issues.append({"file": name, "line": _line_of(parts, a), "number": f"{a}--{b}",
                                   "category": "range", "expected": "both ends same precision", "context": ctx.strip()[:160]})
            for m in PCT.finditer(sub):
                v = float(m.group(1))
                if cited or (v < 0.1 and decimals(m.group(1)) >= 1):
                    continue
                if decimals(m.group(1)) != 1:
                    issues.append({"file": name, "line": _line_of(parts, m.group(1)), "number": m.group(1) + "%",
                                   "category": "percent", "expected": 1, "context": ctx.strip()[:160]})
            pct_spans = {m.start(1) for m in PCT.finditer(sub)}
            for m in NUM.finditer(sub):
                tok = m.group(1)
                if m.start(1) in pct_spans or cited:
                    continue
                v = float(tok)
                if 1900 <= v <= 2100:
                    continue
                local = ctx if is_row else sub[max(0, m.start(1) - LOCAL_BEFORE):m.end(1) + LOCAL_AFTER]
                cat, want = expected(ctx, v, local, table_cell=is_row)
                if want is None or decimals(tok) == want:
                    continue
                issues.append({"file": name, "line": _line_of(parts, tok), "number": tok, "category": cat,
                               "expected": want, "context": ctx.strip()[:160]})
    return issues


def _line_of(parts, tok):
    pat = re.compile(r"(?<![\d.])" + re.escape(tok) + r"(?![\d])")
    for ln, t in parts:
        if pat.search(t):
            return ln
    for ln, t in parts:
        if tok in t:
            return ln
    return parts[0][0] if parts else None


def unused_marks(text: str, name: str = "<text>") -> list:
    """陈旧的豁免：标记里列的数（或整行标记）在这一行已没有对应的报告。"""
    raw = scan_text(text, name, use_marks=False)
    out = []
    for line, nums in marks(text).items():
        hit = {i["number"].rstrip("%") for i in raw if i["line"] == line}
        parts = {p for h in hit for p in h.split("--")} | hit
        if nums is None and not hit:
            out.append((name, line, None))
        for n in sorted(nums or ()):
            if n not in parts:
                out.append((name, line, n))
    return out


def scan(paths) -> list:
    out = []
    for p in paths:
        out += scan_text(Path(p).read_text(encoding="utf-8"), Path(p).name)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="*", type=Path)
    ap.add_argument("--json", type=Path)
    a = ap.parse_args(argv)
    files = a.files or sorted(p for p in SECTIONS.glob("[0-9][0-9]_*.tex")
                              if not p.name.startswith("00_") and p.name not in CITED_FILES)
    issues = scan(files)
    by = {}
    for i in issues:
        by.setdefault((i["file"], i["category"]), 0)
        by[(i["file"], i["category"])] += 1
    for i in issues:
        print(f"{i['file']}:{i['line']}: {i['number']} [{i['category']}, want {i['expected']}]  {i['context'][:90]}")
    print("\n汇总（文件 × 类别）：")
    for (f, c), n in sorted(by.items()):
        print(f"  {f:32s} {c:10s} {n}")
    if a.json:
        a.json.write_text(json.dumps(issues, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
