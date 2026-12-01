"""tests/test_thesis_pdf.py — harness/thesis_pdf.py 的纯函数（2026-11-30）

编译本身要 xelatex / latexdiff，本地 L1 不依赖它们；这里只测「对照哪些文件」「临时副本里改了什么」这两件
会悄悄出错的事。真正的编译在工具可用时由 `test_build_smoke` 跑一次（没有 xelatex 就 skip）。
"""

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))

import thesis_pdf as tp  # noqa: E402


def test_chapter_files_exclude_preamble_and_acronyms():
    names = tp.chapter_files(tp.LATEX)
    assert names == [f"{c}.tex" for c in tp.CHAPTERS]
    assert not any(n.startswith("00_") for n in names)


def test_swap_arial_only_touches_the_copy(tmp_path):
    (tmp_path / "kth").mkdir()
    f = tmp_path / "kth" / "kth-fonts.tex"
    f.write_text("\\newfontfamily\\coverlfont{Arial}\n\\newfontfamily\\coverbfont{Arial Bold}\n", encoding="utf-8")
    assert tp.swap_arial(tmp_path) is True
    assert "Arial" not in f.read_text(encoding="utf-8")
    assert "Arial" in (tp.LATEX / "kth" / "kth-fonts.tex").read_text(encoding="utf-8")   # 仓库源码没动


def test_diff_preamble_is_appended_once(tmp_path):
    p = tmp_path / "pre.tex"
    p.write_text("\\usepackage{x}\n", encoding="utf-8")
    block = "%DIF PREAMBLE EXTENSION\n\\providecommand{\\DIFadd}[1]{#1}\n%DIF END PREAMBLE EXTENSION"
    tp.append_diff_preamble(p, block)
    tp.append_diff_preamble(p, block)
    assert p.read_text(encoding="utf-8").count("%DIF PREAMBLE") == 1


def test_extract_diff_preamble_keeps_every_tagged_line():
    """latexdiff 1.3.2 的 --show-preamble：每行命令末尾带 %DIF PREAMBLE，没有结束标记（反向锚点：按起止截取得到空串）。"""
    out = ("\nPreamble commands:\n%DIF UNDERLINE PREAMBLE %DIF PREAMBLE\n"
           "\\RequirePackage[normalem]{ulem} %DIF PREAMBLE\n"
           "\\providecommand{\\DIFadd}[1]{{\\protect\\color{blue}\\uwave{#1}}} %DIF PREAMBLE\n"
           "\\providecommand{\\DIFdel}[1]{{\\protect\\color{red}\\sout{#1}}} %DIF PREAMBLE\n")
    block = tp.extract_diff_preamble(out)
    assert block.count("\n") == 3 and "\\DIFadd" in block and "\\DIFdel" in block and "Preamble commands" not in block
    assert out[out.find("%DIF PREAMBLE"): out.find("%DIF END PREAMBLE") + len("%DIF END PREAMBLE")] == ""


@pytest.mark.skipif(not (shutil.which("xelatex") and shutil.which("biber")), reason="没有 xelatex / biber")
def test_build_smoke(tmp_path):
    out = tp.build(tmp_path / "t.pdf")
    assert out.is_file() and out.stat().st_size > 100_000
