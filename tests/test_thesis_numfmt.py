"""harness/thesis_numfmt.py：有效数字规则的真值表 + 一个固定的小 tex 夹具（误报的反向锚点）。"""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "harness"))

import thesis_numfmt as N  # noqa: E402


def _nums(text):
    return [(i["number"], i["category"]) for i in N.scan_text(text)]


@pytest.mark.parametrize("sentence,flagged", [
    ("The ASR of the victim edges is 0.78.", [("0.78", "ratio")]),
    ("The ASR of the victim edges is 0.780.", []),
    ("The accuracy falls by 0.0021.", [("0.0021", "ratio")]),
    ("The AUROC is 0.90--0.91 in the global view.", [("0.90", "ratio"), ("0.91", "ratio")]),
    ("The ASR lies at 0.27--0.410 here.", [("0.27--0.410", "range"), ("0.27", "ratio")]),
    ("The goal is a drop of at least 0.5 at an accuracy cost of at most 0.02.", []),      # 阈值按定义写
    ("We train with a learning rate of 0.01 and momentum 0.9.", []),                      # 超参数
    ("The median margin is 2.0 for benign clients.", [("2.0", "margin")]),
    ("The median margin is 2.00 for benign clients.", []),
    ("Hardening needs 3.72 GPU-hours per run.", [("3.72", "hours")]),
    ("Hardening needs 3.7 GPU-hours per run.", []),
    ("The share is 25.0\\%, 6.3\\% and 0.04\\% of the weights.", []),                    # < 0.1% 可以多位
    ("The share is 25.00\\% of the weights.", [("25.00%", "percent")]),
    ("We use 10\\% malicious clients.", []),                                               # 整数百分比是配置
    ("The original paper reports a clean accuracy of 80.29\\%.", []),                      # 引文按原文精度
    ("An AUROC of 0.5 means no separation.", []),
    ("Training follows Bad-PFL~\\cite{fan2025bad} (2025) with ASR 0.996.", []),
])
def test_truth_table(sentence, flagged):
    assert _nums(sentence) == flagged


FIXTURE = r"""
% The ASR is 0.78 in a comment and must be ignored.
The \gls{ASR} of all benign clients is 0.986 without defense
and 0.95 with the median.

\begin{equation}
  \theta \leftarrow 0.992^t \cdot 0.5
\end{equation}

\needsinput{Report the ASR, e.g. 0.12,
across two lines.}

\begin{tabular}{lcc}
  \toprule
  Setting & Victim edges & GPU-hours \\
  \midrule
  No defense & 0.996 & 0 \\
  Filtering  & 0.54  & 0.24 \\
  \bottomrule
\end{tabular}
"""


def test_fixture_reports_exactly_the_violations_with_line_numbers():
    got = [(i["line"], i["number"], i["category"], i["expected"]) for i in N.scan_text(FIXTURE, "f.tex")]
    assert got == [(4, "0.95", "ratio", 3), (18, "0.54", "ratio", 3), (18, "0.24", "hours", 1)]


def test_strip_comments_keeps_escaped_percent():
    assert N.strip_comments(r"share of 25.0\% here % comment") == r"share of 25.0\% here "


def test_default_scan_skips_the_cited_chapter():
    assert "02_preliminaries_and_rw.tex" in N.CITED_FILES
