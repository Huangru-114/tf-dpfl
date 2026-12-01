"""harness/thesis_export.py — 把论文 LaTeX 打成一个可以直接导入 Overleaf 的 zip（2026-11-30）

仓库里图只有一份：`experiments/thesis/figures/`（由 harness/thesis_figures.py 生成），
LaTeX 经 `\\graphicspath{{figures/}{../figures/}{Figures/}}` 引用它。Overleaf 项目不能引用
项目外的路径，所以导出时把正文实际引用到的图拷进 zip 里的 `figures/`。

    python3 harness/thesis_export.py                     # -> scratch/thesis-overleaf.zip
    python3 harness/thesis_export.py --out /path/x.zip

Overleaf：New Project → Upload Project → 选这个 zip；Menu → Compiler 选 XeLaTeX。
纯标准库，不 import TF。
"""

import argparse
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LATEX = ROOT / "experiments" / "thesis" / "latex"
FIGURES = ROOT / "experiments" / "thesis" / "figures"

# LaTeX 编译产物：不进 zip（Overleaf 自己编译）
BUILD_SUFFIXES = {".aux", ".log", ".out", ".toc", ".lof", ".lot", ".bbl", ".blg", ".bcf", ".run.xml",
                  ".fdb_latexmk", ".fls", ".xdv", ".synctex.gz", ".glo", ".gls", ".glg", ".acn", ".acr",
                  ".alg", ".ist", ".lol", ".nlo", ".nls", ".ilg"}
INCLUDE_RE = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}")
COMMENT_RE = re.compile(r"(?<!\\)%.*")              # 未转义的 % 起到行尾是注释


def _is_build_artifact(p: Path) -> bool:
    name = p.name
    return any(name.endswith(s) for s in BUILD_SUFFIXES) or name == "main.pdf"


def referenced_figures(latex_dir: Path = LATEX):
    """正文 \\includegraphics 引用的、在 figures 目录里能找到的图名（不含扩展名，去重保序）。"""
    out = []
    for tex in sorted(latex_dir.rglob("*.tex")):
        text = "\n".join(COMMENT_RE.sub("", line)
                         for line in tex.read_text(encoding="utf-8", errors="replace").splitlines())
        for name in INCLUDE_RE.findall(text):
            stem = Path(name).stem if Path(name).suffix in {".pdf", ".png", ".jpg", ".jpeg"} else name
            if stem not in out and any((FIGURES / f"{stem}{ext}").is_file() for ext in (".pdf", ".png")):
                out.append(stem)
    return out


def figure_files(stems, figures_dir: Path = FIGURES):
    """每张图取 PDF（矢量）；没有 PDF 才取 PNG。"""
    files = []
    for stem in stems:
        pdf, png = figures_dir / f"{stem}.pdf", figures_dir / f"{stem}.png"
        files.append(pdf if pdf.is_file() else png)
    return files


def build_zip(out: Path, latex_dir: Path = LATEX, figures_dir: Path = FIGURES):
    out.parent.mkdir(parents=True, exist_ok=True)
    stems = referenced_figures(latex_dir)
    names = []
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(latex_dir.rglob("*")):
            if p.is_file() and not _is_build_artifact(p):
                arc = p.relative_to(latex_dir).as_posix()
                z.write(p, arc)
                names.append(arc)
        for f in figure_files(stems, figures_dir):
            arc = f"figures/{f.name}"
            z.write(f, arc)
            names.append(arc)
    return names


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=ROOT / "scratch" / "thesis-overleaf.zip")
    args = ap.parse_args()
    names = build_zip(args.out)
    n_fig = sum(1 for n in names if n.startswith("figures/"))
    print(f"{args.out}  ({len(names)} files, {n_fig} figures, {args.out.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
