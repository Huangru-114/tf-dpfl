"""
harness/thesis_style_profile.py  —  论文文字的量化风格画像（纯标准库）

用途：拿同一套指标量 4 篇参考论文（`experiments/thesis/reference-theses/text/*.txt`）与本文各章，
给 `experiments/thesis/REVIEW-CHECKLIST.md` 提供「参考论文的范围」。读法见 `experiments/thesis/STYLE.md` 第八节。

输入是**带页码标记的纯文字**（每页前一行 `=== page N ===`，`pypdf` 从 PDF 抽出；参考论文的在 `reference-theses/text/`，是否入库由作者决定）。
本文的章节也从**编译出的 PDF** 抽（`--pdf`，要 `pypdf`），这样两边经过同一条清洗流程，抽取方式带来的偏差相同。
`tex_to_prose` 只给不想编译时粗看用，不进对照表。

    python3 harness/thesis_style_profile.py                      # 4 篇参考论文：全书正文 + 方法章
    /opt/venv311/bin/python harness/thesis_style_profile.py --pdf scratch/thesis.pdf --pages 63-83 --name ours-ch4

清洗规则（`prose_blocks`）：去掉页眉页脚行（「12 | Introduction」「Introduction | 13」「CHAPTER 2. …」、纯页码）；
行尾连字符断词接回；一行 ≥ 8 个词，或以句末标点结尾且上一行是正文，才算正文行；非正文行（标题、表格、
图里的文字）当作断点。句子只在正文块内部切分，所以表格碎片不会粘进句子。
**这些都是近似**：段落边界是按「短行 + 句末标点」猜的，被动语态是按 be + 过去分词的形式数的。
"""

from __future__ import annotations

import argparse
import re
import statistics
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REF_DIR = ROOT / "experiments" / "thesis" / "reference-theses" / "text"

# 各篇的章节范围（PDF 页序，含两端）：正文 = 第 1 章到参考文献之前；方法章 = 与本文第 4 章对应的章。
# 页码来自各篇 `Chapter N` 标题所在页（2026-12-01 核对，见 reference-theses/README.md）。
REFERENCES = {
    "zainab": {"file": "zainab_nef-api-llm.txt", "body": (23, 76), "methods": (43, 55),
               "methods_title": "Ch. 3 Methodology and Proposed Solution"},
    "llm": {"file": "llm_cybersecurity-awareness.txt", "body": (19, 67), "methods": (33, 45),
            "methods_title": "Ch. 3 Methodology + Ch. 4 Implementation"},
    "hexu": {"file": "hexu_cacc-misbehavior-detection.txt", "body": (23, 76), "methods": (39, 56),
             "methods_title": "Ch. 3 Methodology"},
    "hugo": {"file": "hugo_mbse-cps-security.txt", "body": (15, 119), "methods": (61, 86),
             "methods_title": "Ch. 4 Proposed Solution"},
}

PAGE_MARK = re.compile(r"^=== page (\d+) ===$", re.M)
HEADER = [re.compile(p) for p in (
    r"^\d+\s*\|\s*\S.*$",                 # 12 | Introduction
    r"^\S.*\s*\|\s*\d+$",                 # Introduction | 13
    r"^[ivxlc]+\s*\|\s*\S.*$", r"^\S.*\s*\|\s*[ivxlc]+$",
    r"^CHAPTER \d+\.\s.*$",               # CHAPTER 2. PRELIMINARIES …（Hugo 的页眉）
    r"^\d+$",                             # 纯页码
    r"^Chapter \d+$",
)]
ABBREV = ("e.g.", "i.e.", "et al.", "etc.", "Fig.", "Figs.", "Eq.", "Eqs.", "vs.", "cf.", "approx.", "No.",
          "Sec.", "resp.", "w.r.t.", "Dr.", "Prof.")
WORD = re.compile(r"[A-Za-z][A-Za-z'’\-]*|\d[\d.,]*")
SENT_SPLIT = re.compile(r"(?<=[.?!])\s+(?=[A-Z(\[\"“])")
END_PUNCT = (".", "?", "!", ":")

# 每千词计数的词组（小写、整词匹配）
PHRASES = {
    "which": r"\bwhich\b", "that is": r"\bthat is\b", "so that": r"\bso that\b", "thus": r"\bthus\b",
    "therefore": r"\btherefore\b", "however": r"\bhowever\b", "in contrast": r"\bin contrast\b",
    "every": r"\bevery\b", "all": r"\ball\b", "we": r"\bwe\b", "our": r"\bour\b",
    "this thesis": r"\bthis thesis\b",
}
PASSIVE = re.compile(r"\b(?:is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?\w+(?:ed|en|wn|lt|nt)\b", re.I)
CAPTION = re.compile(r"^(Figure|Table|Algorithm|Listing)\s+\d+(?:\.\d+)+\s*:", re.M)   # 题注 = 编号 + 冒号（行首的正文引用不算）
EQUATION = re.compile(r"\(\d+\.\d+\)\s*$", re.M)
CITATION = re.compile(r"\[\d+(?:\s*[,–\-]\s*\d+)*\]")


# ── 读入与清洗 ─────────────────────────────────────────────────────────────

def load_pages(text: str) -> dict[int, str]:
    """`=== page N ===` 标记切开 → {N: 这一页的文字}。"""
    parts = PAGE_MARK.split(text)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def page_range(pages: dict[int, str], first: int, last: int) -> list[str]:
    return [pages[p] for p in range(first, last + 1) if p in pages]


def is_header(line: str) -> bool:
    s = line.strip()
    return any(h.match(s) for h in HEADER)


def _nwords(s: str) -> int:
    return len(WORD.findall(s))


def prose_blocks(page_texts: list[str]) -> list[list[str]]:
    """正文块：每块是若干正文行（已接回断词）。非正文行（标题、表格碎片、图里的字、页眉页脚）当断点。"""
    lines = []
    for t in page_texts:
        lines.extend(ln.rstrip() for ln in t.splitlines() if ln.strip() and not is_header(ln))
    blocks, cur = [], []
    for ln in lines:
        s = ln.strip()
        is_caption = bool(CAPTION.match(s))                         # 题注不是正文（以句号结尾也不算）
        is_prose = not is_caption and (_nwords(s) >= 8 or (cur and s.endswith(END_PUNCT) and _nwords(s) >= 1))
        if is_prose:
            cur.append(s)
        else:
            if cur:
                blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    return blocks


def join_block(block: list[str]) -> str:
    """接回行尾断词（「repre-」+「sentation」），其余行之间补空格。"""
    out = ""
    for ln in block:
        if out.endswith("-") and ln[:1].islower():
            out = out[:-1] + ln
        else:
            out = (out + " " + ln) if out else ln
    return out


def split_sentences(text: str) -> list[str]:
    protected = text
    for i, a in enumerate(ABBREV):
        protected = protected.replace(a, f"\x00{i}\x00")
    sents = [s.strip() for s in SENT_SPLIT.split(protected) if s.strip()]
    restored = []
    for s in sents:
        for i, a in enumerate(ABBREV):
            s = s.replace(f"\x00{i}\x00", a)
        restored.append(s)
    return [s for s in restored if _nwords(s) >= 3]


def paragraphs(block: list[str]) -> list[str]:
    """按「明显短于本块中位行长、且以句末标点结尾」的行猜段落结尾（近似）。"""
    if not block:
        return []
    med = statistics.median(len(ln) for ln in block)
    paras, cur = [], []
    for ln in block:
        cur.append(ln)
        if len(ln) < 0.75 * med and ln.endswith((".", "?", "!")):
            paras.append(join_block(cur))
            cur = []
    if cur:
        paras.append(join_block(cur))
    return paras


# ── 指标 ───────────────────────────────────────────────────────────────────

def profile(page_texts: list[str]) -> dict:
    blocks = prose_blocks(page_texts)
    prose = " ".join(join_block(b) for b in blocks)
    sents = [s for b in blocks for s in split_sentences(join_block(b))]
    lens = [_nwords(s) for s in sents]
    words = _nwords(prose)
    per_k = (lambda n: round(1000.0 * n / words, 2)) if words else (lambda n: None)
    low = prose.lower()
    paras = [p for b in blocks for p in paragraphs(b) if _nwords(p) >= 15]
    plens = sorted(_nwords(p) for p in paras)
    starts = Counter(s.split()[0].strip("(\"“") for s in sents if s.split())
    raw = "\n".join(page_texts)
    n_pages = len(page_texts)
    out = {
        "pages": n_pages,
        "words": words,
        "sentences": len(lens),
        "sent_mean": round(statistics.mean(lens), 1) if lens else None,
        "sent_median": statistics.median(lens) if lens else None,
        "sent_p90": sorted(lens)[int(0.9 * (len(lens) - 1))] if lens else None,
        "sent_gt35_pct": round(100.0 * sum(l > 35 for l in lens) / len(lens), 1) if lens else None,
        "sent_gt45_pct": round(100.0 * sum(l > 45 for l in lens) / len(lens), 1) if lens else None,
        "sent_max": max(lens) if lens else None,
        "para_median": plens[len(plens) // 2] if plens else None,
        "para_max": plens[-1] if plens else None,
        "semicolon_pk": per_k(prose.count(";")),
        "colon_pk": per_k(prose.count(":")),
        "paren_pk": per_k(prose.count("(")),
        "passive_pk": per_k(len(PASSIVE.findall(prose))),
        "citations_pk": per_k(len(CITATION.findall(prose))),
        "captions_per10p": round(10.0 * len(CAPTION.findall(raw)) / n_pages, 1) if n_pages else None,
        "equations_per10p": round(10.0 * len(EQUATION.findall(raw)) / n_pages, 1) if n_pages else None,
        "starter_the_pct": round(100.0 * starts.get("The", 0) / len(sents), 1) if sents else None,
        "top_starters": starts.most_common(8),
    }
    for k, pat in PHRASES.items():
        out[f"{k}_pk"] = per_k(len(re.findall(pat, low)))
    return out


# ── .tex 粗读（不进对照表）──────────────────────────────────────────────────

def tex_to_prose(tex: str) -> str:
    """去注释、浮动体与数学环境、行内公式、命令，留下正文（段落之间保留空行）。"""
    t = re.sub(r"(?<!\\)%.*", "", tex)
    t = re.sub(r"\\begin\{(table|figure|algorithm|align\*?|equation\*?|tikzpicture)\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t = re.sub(r"\$[^$]*\$", " X ", t)
    t = re.sub(r"\\(?:cref|Cref|ref|cite|label|gls|glspl)\{[^}]*\}", " REF ", t)
    t = re.sub(r"\\(?:textbf|emph|textit|texttt)\{([^}]*)\}", r"\1", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", t)
    t = re.sub(r"[{}~]", " ", t)
    return "\n\n".join(" ".join(p.split()) for p in re.split(r"\n\s*\n", t) if p.strip())


# ── 命令行 ─────────────────────────────────────────────────────────────────

ROWS = ("pages", "words", "sentences", "sent_mean", "sent_median", "sent_p90", "sent_gt35_pct", "sent_gt45_pct",
        "sent_max", "para_median", "para_max", "semicolon_pk", "colon_pk", "paren_pk", "which_pk", "that is_pk",
        "so that_pk", "thus_pk", "therefore_pk", "however_pk", "in contrast_pk", "every_pk", "all_pk", "we_pk",
        "our_pk", "this thesis_pk", "passive_pk", "citations_pk", "captions_per10p", "equations_per10p",
        "starter_the_pct")


def reference_profiles() -> dict:
    out = {}
    for name, spec in REFERENCES.items():
        pages = load_pages((REF_DIR / spec["file"]).read_text(encoding="utf-8"))
        out[f"{name}:body"] = profile(page_range(pages, *spec["body"]))
        out[f"{name}:methods"] = profile(page_range(pages, *spec["methods"]))
    return out


def pdf_pages(pdf: Path, first: int, last: int) -> list[str]:
    import pypdf                                                    # 只在 --pdf 时需要
    r = pypdf.PdfReader(str(pdf))
    return [(r.pages[i - 1].extract_text() or "") for i in range(first, last + 1)]


def markdown_table(profiles: dict) -> str:
    cols = list(profiles)
    lines = ["| 指标 | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
    for r in ROWS:
        lines.append(f"| {r} | " + " | ".join("" if profiles[c].get(r) is None else str(profiles[c][r]) for c in cols) + " |")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--pdf", type=Path, help="再量一份编译出的 PDF（要 pypdf）")
    ap.add_argument("--pages", help="PDF 页序范围，如 63-83")
    ap.add_argument("--name", default="ours")
    a = ap.parse_args(argv)
    profs = reference_profiles()
    if a.pdf:
        first, last = (int(x) for x in a.pages.split("-"))
        profs[a.name] = profile(pdf_pages(a.pdf, first, last))
    print(markdown_table(profs))
    print()
    for k, v in profs.items():
        print(k, "top starters:", v["top_starters"])


if __name__ == "__main__":
    main()
