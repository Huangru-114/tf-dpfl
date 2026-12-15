"""
analysis/trigger_examples.py  —  论文第 2 章「Bad-PFL 触发器长什么样」的示例图数据（2026-12-15，Gao 要求加图）

从一个 SNAP run 的快照（缺省第 60 云轮）恢复世界，取受害 edge 良性端留出集里每个非目标类各一张图，算出：
  x（干净图）、δ（评估攻击者的生成器）、ξ（在评估攻击者的 fresh-PM 上求，= 主列口径）、x + δ + ξ，
以及受害端自己的 fresh-PM 对 x 和 x + δ + ξ 的预测。全部调 run 自己的评估代码（p0_snapshot 的重建 / 复原）。

回传只有一个小 npz（9 张 32×32 图 × 4 个面板，约 100 KB）+ 一个 JSON 摘要；画图在本地
（harness/thesis_figures.py，等数据回来再登记 fig2_1）。

用法（cwd = fedavg，经 cluster_env.sh 的容器；作业脚本 experiments/thesis/trigger_examples.sbatch）：
    python3 -m analysis.trigger_examples \\
        --config ../experiments/defense/edge-native/configs/SNAP__collocated__s42.yaml \\
        --metrics ../experiments/defense/edge-native/results/P2/SNAP/SNAP__collocated__s42.metrics.json \\
        --dumps-root ../../tfdpfl-dumps --round 60 --out ../experiments/thesis/analysis/trigger_examples
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

import numpy as np

from analysis import p0_snapshot as P0
from data.pixel_space import pixel_stats
from hardening import spec

TAG = 0x7E1          # 本工具的随机数键（只用于 ξ 的随机起点，与训练 / 评估的键不重叠）
SCHEMA = 1


def pick_examples(world, target: int, n_classes: int):
    """受害 edge（分散布点时全部 edge）的良性端，按 client_id 顺序，每个非目标类取第一张留出图。"""
    pool = set(world.victims) or {int(e.edge_id) for e in world.edges}
    found = {}
    for c in sorted(world.clients, key=lambda c: int(c.client_id)):
        if int(c.client_id) in world.malicious or int(c.assigned_edge) not in pool:
            continue
        for xb, yb in c.test_dataset:
            xs, ys = xb.numpy(), np.asarray(yb.numpy()).reshape(-1)
            for x, y in zip(xs, ys):
                y = int(y)
                if y != target and y not in found:
                    found[y] = (np.asarray(x, np.float32), int(c.client_id))
        if len(found) == n_classes - 1:
            break
    classes = sorted(found)
    return (np.stack([found[k][0] for k in classes]), np.asarray(classes, np.int64),
            [found[k][1] for k in classes])


def run(a) -> dict:
    world = P0.build_world(a.config)
    metrics = json.loads(Path(a.metrics).read_text(encoding="utf-8"))
    manifest = {int(s["round"]): s for s in metrics["dumps"]["snapshots"]}
    if a.round not in manifest:
        raise FileNotFoundError(f"快照缺失：第 {a.round} 轮（manifest {sorted(manifest)}）")
    path = Path(a.dumps_root) / manifest[a.round]["path"]
    if manifest[a.round].get("sha") and spec.sha12(path) != manifest[a.round]["sha"]:
        raise RuntimeError(f"快照 {path} 的 sha 与 manifest 不一致")
    snap = P0.load_snapshot(path, world)
    P0.restore(world, snap)
    P0.set_edges(world, snap["edges"])

    cfg = world.config
    target = int(cfg["backdoor"]["target_label"])
    n_classes = int(cfg["data"]["num_classes"])
    x, y, owners = pick_examples(world, target, n_classes)
    cloud, att = world.cloud, world.cloud.eval_attacker
    if att is None:
        raise RuntimeError("这个 run 没有固定的评估攻击者")
    mean, std = pixel_stats(cfg)
    by_id = {int(c.client_id): c for c in world.clients}

    st = random.getstate()
    try:
        cloud.begin_pm_eval()
        att_model = cloud.pm_model(att, cloud.pm_kind, slot="trig_attacker")
        xi = att.eval_xi(att_model, x, y, rng=np.random.default_rng([world.seed, TAG, a.round]))
        delta = att.eval_delta(x)
        xt = x + delta + xi
        pred_clean, pred_trig, p_target = [], [], []
        for i, cid in enumerate(owners):              # 每张图用它主人的 fresh-PM（用完再取下一个，同一 slot）
            m = cloud.pm_model(by_id[cid], cloud.pm_kind, slot="trig_victim")
            pc = m(x[i:i + 1], training=False).numpy()[0]
            pt = m(xt[i:i + 1], training=False).numpy()[0]
            pred_clean.append(int(np.argmax(pc)))
            pred_trig.append(int(np.argmax(pt)))
            p_target.append(float(pt[target]))
    finally:
        cloud._edge_w_cache = None
        random.setstate(st)

    to_px = lambda v: v * std + mean                   # noqa: E731  输入空间 → [0,1] 像素
    x_px, xt_px = to_px(x), to_px(xt)
    d_px, xi_px = delta * std, xi * std                # 扰动只乘 std（不加 mean）
    eps = float(cfg["backdoor"].get("badpfl_epsilon", 4 / 255))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        out.with_suffix(".npz"),
        x=np.clip(np.rint(x_px * 255), 0, 255).astype(np.uint8),
        x_trig=np.clip(np.rint(xt_px * 255), 0, 255).astype(np.uint8),
        delta=(d_px * 255).astype(np.float16), xi=(xi_px * 255).astype(np.float16),   # 单位：像素灰度级（0–255）
        label=y, pred_clean=np.asarray(pred_clean), pred_trig=np.asarray(pred_trig),
        p_target=np.asarray(p_target, np.float32), owner=np.asarray(owners))
    summary = {
        "schema": SCHEMA, "config": str(a.config), "round": a.round, "snapshot_sha": manifest[a.round].get("sha"),
        "target": target, "classes": y.tolist(), "owners": owners, "eval_attacker": int(att.client_id),
        "victim_edges": list(world.victims), "epsilon_pixel": eps,
        "delta_max_255": float(np.abs(d_px).max() * 255), "xi_max_255": float(np.abs(xi_px).max() * 255),
        "sum_max_255": float(np.abs(d_px + xi_px).max() * 255),
        "pred_clean": pred_clean, "pred_trig": pred_trig, "p_target": p_target,
        "n_hit": int(sum(p == target for p in pred_trig)), "n": int(len(y)),
    }
    out.with_suffix(".json").write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--config", required=True)
    ap.add_argument("--metrics", required=True)
    ap.add_argument("--dumps-root", required=True)
    ap.add_argument("--round", type=int, default=60)
    ap.add_argument("--out", required=True, help="输出前缀（写 <out>.npz 与 <out>.json）")
    a = ap.parse_args(argv)
    s = run(a)
    print(f"[trigger] {a.out}.npz：{s['n_hit']}/{s['n']} 张被翻成目标类；"
          f"max|δ|={s['delta_max_255']:.2f}/255 max|ξ|={s['xi_max_255']:.2f}/255")
    return 0


if __name__ == "__main__":
    sys.exit(main())
