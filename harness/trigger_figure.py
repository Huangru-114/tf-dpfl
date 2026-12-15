"""
harness/trigger_figure.py  —  论文第 2 章的 Bad-PFL 触发器示例图（2026-12-15）

    python3 harness/trigger_figure.py [--data experiments/thesis/analysis/trigger_examples.npz] [--rows 5]

数据来自 fedavg/analysis/trigger_examples.py（集群上从快照算，回传一个小 npz）。
每列一张受害端的留出图；四行 = 干净图 x / 生成部分 δ / 梯度符号部分 ξ / 加触发器后的 x + δ + ξ。
δ 与 ξ 只有 ±4/255，按 0.5 + d / (2ε) 线性放大到 [0, 1] 显示（ε = 数据里的 epsilon_pixel，两列同一个比例）。
列标题写真实类别，底部写受害端自己的个性化模型在加触发器前后的预测。外观来自 thesis_style。
数据回来、图定稿后再登记进 thesis_figures.FIGURES（fig2_1）并补 FIGURE-NOTES。
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import thesis_style as TS                                          # noqa: E402

DATA = TS.ROOT / "experiments/thesis/analysis/trigger_examples.npz"
NAME = "fig2_1_badpfl_examples"
CIFAR10 = ("airplane", "automobile", "bird", "cat", "deer", "dog", "frog", "horse", "ship", "truck")


def data_trigger_examples(path: Path = DATA, rows: int | None = 5, correct_only: bool = True) -> dict | None:
    """correct_only：只取受害端模型在干净图上判对的例子（判错的图「加触发器前后」两种读法混在一起），按类别顺序取前 rows 个。"""
    path = Path(path)
    if not path.exists():
        return None
    z = np.load(path)
    meta = json.loads(path.with_suffix(".json").read_text(encoding="utf-8"))
    idx = [i for i in range(len(z["label"])) if not correct_only or z["pred_clean"][i] == z["label"][i]]
    idx = idx if rows is None else idx[:rows]
    eps255 = float(meta["epsilon_pixel"]) * 255.0
    return {"x": z["x"][idx], "x_trig": z["x_trig"][idx],
            "delta": z["delta"][idx].astype(np.float32), "xi": z["xi"][idx].astype(np.float32),
            "label": z["label"][idx].tolist(), "pred_clean": z["pred_clean"][idx].tolist(),
            "pred_trig": z["pred_trig"][idx].tolist(), "p_target": z["p_target"][idx].tolist(),
            "eps255": eps255, "target": int(meta["target"])}


def _show_pert(d, eps255):
    return np.clip(0.5 + d / (2.0 * eps255), 0.0, 1.0)


def plot_trigger_examples(d: dict):
    """行 = x / δ / ξ / x + δ + ξ；列 = 示例图。列标题 = 真实类别，底部 = 个性化模型在加触发器前后的预测。"""
    n = len(d["label"])
    rows = ("clean $x$", r"$\delta$ (amplified)", r"$\xi$ (amplified)", r"$x+\delta+\xi$")
    fig, axes = TS.figure(4, n, height=0.98 * TS.TEXTWIDTH / n * 4 + 0.45)
    for c in range(n):
        imgs = (d["x"][c] / 255.0, _show_pert(d["delta"][c], d["eps255"]),
                _show_pert(d["xi"][c], d["eps255"]), d["x_trig"][c] / 255.0)
        for r, im in enumerate(imgs):
            ax = axes[r][c]
            ax.imshow(im, interpolation="nearest")
            ax.set_xticks([]), ax.set_yticks([]), ax.grid(False)
            if c == 0:
                ax.set_ylabel(rows[r], fontsize=TS.FS_SMALL)
        axes[0][c].set_title(CIFAR10[d["label"][c]], fontsize=TS.FS_SMALL)
        axes[3][c].set_xlabel(f"{CIFAR10[d['pred_clean'][c]]} $\\to$ {CIFAR10[d['pred_trig'][c]]}",
                              fontsize=TS.FS_SMALL)
    return fig


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--data", default=str(DATA))
    ap.add_argument("--rows", type=int, default=5)
    ap.add_argument("--out", default=str(TS.OUT))
    a = ap.parse_args(argv)
    d = data_trigger_examples(Path(a.data), a.rows)
    if d is None:
        print(f"[trigger_figure] 没有数据：{a.data}")
        return 2
    for p in TS.save(plot_trigger_examples(d), NAME, Path(a.out)):
        print(f"[trigger_figure] {p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
