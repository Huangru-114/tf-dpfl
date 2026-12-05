"""harness/thesis_pdf.py — 编译论文 PDF，以及「修订对照」PDF（2026-11-30）

作者在 Claude 的 app 里看不到 Overleaf 那样的实时编译结果，所以每一轮改动后发两份 PDF：
  · 全文 PDF：当前 `experiments/thesis/latex/` 的编译结果；
  · 修订对照 PDF：与某个 git 版本相比，删掉的字红色删除线、新加的字蓝色波浪线（latexdiff）。
    只对正文章节文件（Sections/01–06）逐个做对照；导言区与缩略语表用新版本 —— 整本摊平做对照时 latexdiff 会去标记
    glossaries 的缩略语定义，编译出 300 多个错误（2026-11-30 实测）。

    python3 harness/thesis_pdf.py build --out scratch/thesis.pdf
    python3 harness/thesis_pdf.py diff --since 6a9291b --out scratch/thesis-diff.pdf

需要 xelatex / biber / makeglossaries / latexdiff。只在临时目录里编译，仓库里的源码不动。
本机没有 Arial（封面字体）时，只在临时副本里换成字形宽度相同的 Liberation Sans（`--keep-arial` 关掉这一步）。
"""

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LATEX = ROOT / "experiments" / "thesis" / "latex"
FIGURES = ROOT / "experiments" / "thesis" / "figures"
LATEX_REL = "experiments/thesis/latex"
CHAPTERS = ["01_introduction", "02_preliminaries_and_rw", "03_adversary",
            "04_methodology", "05_evaluation", "06_conclusion", "07_appendix"]


def chapter_files(latex_dir: Path):
    """正文章节文件：Sections/ 下文件名以两位数字开头、且不是 00_ 的 .tex（导言区与缩略语表不做对照）。"""
    return sorted(p.name for p in (latex_dir / "Sections").glob("[0-9][0-9]_*.tex") if not p.name.startswith("00_"))


def swap_arial(latex_dir: Path) -> bool:
    """临时副本里把封面字体 Arial 换成 Liberation Sans；返回是否改了。"""
    f = latex_dir / "kth" / "kth-fonts.tex"
    if not f.is_file():
        return False
    t = f.read_text(encoding="utf-8")
    t2 = t.replace("{Arial Bold}", "{Liberation Sans Bold}").replace("{Arial}", "{Liberation Sans}")
    f.write_text(t2, encoding="utf-8")
    return t2 != t


def extract_diff_preamble(show_preamble_output: str) -> str:
    """`latexdiff --show-preamble` 的输出里，每一行命令末尾都带 `%DIF PREAMBLE` 注释，没有「结束」标记
    （2026-11-30 实测：按「开始 … 结束」截取会截出空串，标记命令全部未定义，编译出 400 多个错误）。"""
    return "\n".join(line for line in show_preamble_output.splitlines() if "%DIF PREAMBLE" in line)


def append_diff_preamble(preamble: Path, diff_preamble: str) -> None:
    """把 latexdiff 的标记命令定义追加到导言区文件末尾（只追加一次）。"""
    t = preamble.read_text(encoding="utf-8")
    if "%DIF PREAMBLE" not in t:
        preamble.write_text(t.rstrip("\n") + "\n\n" + diff_preamble.strip("\n") + "\n", encoding="utf-8")


def _run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


def compile_pdf(work: Path) -> Path:
    """xelatex → biber → makeglossaries → xelatex × 2；返回 PDF。出错不中断（与 Overleaf 一样尽量出 PDF），错误数打印出来。"""
    x = ["xelatex", "-interaction=nonstopmode", "-shell-escape", "main.tex"]
    for cmd in (x, ["biber", "main"], ["makeglossaries", "main"], x, x):
        _run(cmd, work)
    log = (work / "main.log").read_text(encoding="utf-8", errors="replace") if (work / "main.log").is_file() else ""
    n_err = sum(1 for line in log.splitlines() if line.startswith("! "))
    n_ref = len({line.split("`")[1].split("'")[0] for line in log.splitlines() if "Reference `" in line and "undefined" in line})
    n_cit = len({line.split("'")[1] for line in log.splitlines() if "Citation '" in line and "undefined" in line})
    print(f"[thesis_pdf] errors={n_err} undefined_refs={n_ref} undefined_citations={n_cit}")
    return work / "main.pdf"


def _stage(src: Path, work: Path, keep_arial: bool) -> None:
    shutil.copytree(src, work, ignore=shutil.ignore_patterns("*.aux", "*.log", "*.pdf"))
    shutil.copytree(FIGURES, work / "figures", ignore=shutil.ignore_patterns("*.png"), dirs_exist_ok=True)
    if not keep_arial:
        swap_arial(work)


def build(out: Path, keep_arial: bool = False) -> Path:
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "latex"
        _stage(LATEX, work, keep_arial)
        pdf = compile_pdf(work)
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(pdf, out)
    return out


def diff(since: str, out: Path, keep_arial: bool = False) -> Path:
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        old = tmp / "old"
        old.mkdir()
        archive = subprocess.run(["git", "-C", str(ROOT), "archive", since, LATEX_REL], stdout=subprocess.PIPE, check=True)
        subprocess.run(["tar", "-x", "-C", str(old), "--strip-components=3"], input=archive.stdout, check=True)
        work = tmp / "latex"
        _stage(LATEX, work, keep_arial)
        for name in chapter_files(LATEX):
            old_f = old / "Sections" / name
            if not old_f.is_file():
                continue                                        # 新章节：整章都算新加，直接用新文件
            r = subprocess.run(["latexdiff", "--math-markup=0", "--type=UNDERLINE",
                                "--exclude-textcmd=section,subsection,subsubsection,chapter",
                                str(old_f), str(work / "Sections" / name)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                               text=True, check=True)
            (work / "Sections" / name).write_text(r.stdout, encoding="utf-8")
        pre = subprocess.run(["latexdiff", "--show-preamble", "--type=UNDERLINE"], stdout=subprocess.PIPE,
                             stderr=subprocess.DEVNULL, text=True).stdout
        block = extract_diff_preamble(pre)
        if "\\DIFadd" not in block or "\\DIFdel" not in block:
            raise RuntimeError("latexdiff --show-preamble 的输出里没有 \\DIFadd / \\DIFdel 定义")
        append_diff_preamble(work / "Sections" / "00_preamble.tex", block)
        pdf = compile_pdf(work)
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(pdf, out)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--out", type=Path, default=ROOT / "scratch" / "thesis.pdf")
    d = sub.add_parser("diff")
    d.add_argument("--since", required=True, help="对照的 git 版本（提交号、分支名或标签）")
    d.add_argument("--out", type=Path, default=ROOT / "scratch" / "thesis-diff.pdf")
    for p in (b, d):
        p.add_argument("--keep-arial", action="store_true")
    a = ap.parse_args(argv)
    out = build(a.out, a.keep_arial) if a.cmd == "build" else diff(a.since, a.out, a.keep_arial)
    print(f"[thesis_pdf] → {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
