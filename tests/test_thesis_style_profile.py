"""harness/thesis_style_profile.py 的计数在手写的小段文字上逐项精确；入库的参考论文文字与 PDF 页数对得上。"""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "harness"))
import thesis_style_profile as sp  # noqa: E402

PAGES = (
    "=== page 1 ===\n"
    "12 | Methodology\n"
    "3.1 Data Collection\n"
    "We collected the data from the public archive in two separate steps; the\n"
    "first step used the official interface, which is documented online.\n"
    "Table 3.1: Summary of the data.\n"
    "col a col b\n"
    "1 2\n"
    "=== page 2 ===\n"
    "Methodology | 13\n"
    "However, the second step was performed by hand, e.g. for the rare cases that\n"
    "every automatic tool missed. The model is trained with a fixed learning rate.\n"
)


def test_page_markers_and_ranges():
    p = sp.load_pages(PAGES)
    assert sorted(p) == [1, 2]
    assert len(sp.page_range(p, 1, 2)) == 2 and len(sp.page_range(p, 2, 5)) == 1


def test_headers_headings_and_table_rows_are_not_prose():
    blocks = sp.prose_blocks(sp.page_range(sp.load_pages(PAGES), 1, 2))
    text = " ".join(sp.join_block(b) for b in blocks)
    assert "Methodology" not in text            # 页眉
    assert "Data Collection" not in text        # 标题
    assert "col a" not in text and "Summary of the data" not in text   # 表格碎片与短题注
    assert len(blocks) == 2                     # 表格把两段正文隔开


def test_sentences_respect_abbreviations_and_block_ends():
    blocks = sp.prose_blocks(sp.page_range(sp.load_pages(PAGES), 1, 2))
    sents = [s for b in blocks for s in sp.split_sentences(sp.join_block(b))]
    assert len(sents) == 3                      # "e.g." 不切句
    assert sents[1].startswith("However, the second step") and sents[1].endswith("missed.")


def test_counts_are_exact():
    prof = sp.profile(sp.page_range(sp.load_pages(PAGES), 1, 2))
    # 句 1：We collected … online.（23 词）；句 2：However, … missed.（19 词：分词把 "e.g." 算成 e、g 两个，
    # 对所有文本一视同仁）；句 3：The model … rate.（9 词）
    assert prof["sentences"] == 3
    assert prof["words"] == 23 + 19 + 9
    assert prof["sent_max"] == 23 and prof["sent_gt35_pct"] == 0.0
    w = prof["words"]
    assert prof["semicolon_pk"] == round(1000 * 1 / w, 2)
    assert prof["which_pk"] == round(1000 * 1 / w, 2)
    assert prof["every_pk"] == round(1000 * 1 / w, 2)
    assert prof["we_pk"] == round(1000 * 1 / w, 2)
    assert prof["however_pk"] == round(1000 * 1 / w, 2)
    assert prof["passive_pk"] == round(1000 * 3 / w, 2)   # is documented / was performed / is trained
    assert prof["captions_per10p"] == round(10 * 1 / 2, 1)
    assert prof["top_starters"][0][1] == 1


def test_caption_needs_number_and_colon():
    assert sp.CAPTION.match("Table 3.1: Summary of the data.")
    assert sp.CAPTION.match("Figure 4.1.1: MulVAL probability assessment example")   # Hugo 的三级编号
    assert not sp.CAPTION.match("Figure 4.1.1 gives examples of probability calculations.")  # 行首的正文引用


def test_line_end_hyphenation_is_joined():
    assert sp.join_block(["the latent repre-", "sentation of data"]) == "the latent representation of data"
    assert sp.join_block(["a well-", "Known case"]) == "a well- Known case"   # 下一行大写：不是断词


def test_tex_to_prose_drops_commands_math_and_floats():
    tex = ("% comment\n\\section{Intro}\nWe use $\\epsilon=8/255$ as in \\cite{x}; see \\cref{fig:a}.\n"
           "\\begin{table}[t]\\caption{T}hidden words\\end{table}\n\n\\textbf{Bold.} Next para.\n")
    out = sp.tex_to_prose(tex)
    assert "comment" not in out and "hidden" not in out and "epsilon" not in out
    assert "We use X as in REF ; see REF ." in out
    assert out.split("\n\n")[1] == "Bold. Next para."


def test_reference_texts_match_pdf_page_counts():
    # 抽取文字：页码标记数 = PDF 页数（2026-12-01 用 pypdf 7.2.0 抽出，见 reference-theses/README.md）。
    # 参考论文是别人的论文，是否入库由作者决定；不在仓库里时跳过（统计要用时请作者重新上传）。
    if not sp.REF_DIR.is_dir():
        pytest.skip("reference-theses/text 不在仓库里（参考论文未入库）")
    expected = {"zainab_nef-api-llm.txt": 92, "llm_cybersecurity-awareness.txt": 82,
                "hexu_cacc-misbehavior-detection.txt": 90, "hugo_mbse-cps-security.txt": 140}
    for name, n in expected.items():
        text = (sp.REF_DIR / name).read_text(encoding="utf-8")
        assert text.count("=== page ") == n, name
        assert (sp.REF_DIR.parent / name.replace(".txt", ".pdf")).is_file()


def test_methods_ranges_lie_inside_the_body():
    for spec in sp.REFERENCES.values():
        (b0, b1), (m0, m1) = spec["body"], spec["methods"]
        assert b0 <= m0 <= m1 <= b1
