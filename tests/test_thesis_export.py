"""tests/test_thesis_export.py — Overleaf 导出包的不变量（harness/thesis_export.py，2026-11-30）

纯标准库。守的是「导进 Overleaf 能编译」的必要条件：主文件在、正文引用的每张实验图都在 zip 的
figures/ 里、不夹带编译产物；以及 LaTeX 源码里 \\graphicspath 同时覆盖仓库路径与导出路径。
"""

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))

import thesis_export as te  # noqa: E402


def test_every_referenced_figure_is_packed(tmp_path):
    out = tmp_path / "x.zip"
    names = set(te.build_zip(out))
    assert {"main.tex", "main.bib", "kththesis.cls", "Sections/00_preamble.tex"} <= names
    stems = te.referenced_figures()
    assert len(stems) >= 18                                   # 2026-11-30 正文引用 18 张实验图
    for stem in stems:
        assert f"figures/{stem}.pdf" in names or f"figures/{stem}.png" in names, stem
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None


def test_no_build_artifacts(tmp_path):
    names = te.build_zip(tmp_path / "x.zip")
    assert not [n for n in names if n.endswith((".aux", ".log", ".bbl", ".bcf", ".xdv")) or n == "main.pdf"]


def test_graphicspath_covers_repo_and_export_layouts():
    pre = (te.LATEX / "Sections" / "00_preamble.tex").read_text(encoding="utf-8")
    assert r"\graphicspath{{figures/}{../figures/}{Figures/}}" in pre


def test_referenced_figures_ignores_commented_lines(tmp_path):
    d = tmp_path / "latex"
    d.mkdir()
    (d / "a.tex").write_text("% \\includegraphics{fig5_3_sawtooth}\n\\includegraphics[width=1cm]{fig5_1_floor.png}\n")
    assert te.referenced_figures(d) == ["fig5_1_floor"]
