"""BNFC 对比图（2026-12-06 给用户看的说明图，不进论文流程；改进论文图要另走 thesis_figures + FIGURE-NOTES）：沿用 harness/thesis_style + thesis_figures 的数据与外观。

四个配置（主划分、集中布点、种子 42–44，均值线 + 种子间最小–最大带）：
  不设防（B=0）/ 共享块 B=1（诚实统计量）/ B=1 + 参照过滤 / B=1、攻击者伪造统计量（BNFC，不设防）
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "harness"))
import report_figures as R      # noqa: E402
import thesis_figures as TF     # noqa: E402
import thesis_style as TS       # noqa: E402

E = TF.P2_EDGE
SEEDS = (42, 43, 44)
FORGED = {"color": TS.MATLAB[1], "ls": (0, (3, 1, 1, 1, 1, 1)), "marker": "X",
          "label": "edge-shared block, attacker forges BN statistics"}
ARMS = ("none", "tier", "filter+tier")
LABEL = {"none": "no defense", "tier": "edge-shared block (honest BN statistics)",
         "filter+tier": "edge-shared block + reference filtering"}
CHANNEL_CLOSED_EFF = 50          # 第 10 云轮末：三个种子里最后一个客户端首次接收在第 9 / 10 / 11 云轮（F-145）


def acc_curve(m, edges):
    """per_edge_acc_rounds 的 pm_acc，若干 edge 按客户端数加权平均 → [(有效轮, 值)]。"""
    R_ = int(m["run"]["edge_rounds"])
    out = []
    for g, rows in sorted(m["per_edge_acc_rounds"].items(), key=lambda kv: int(kv[0])):
        rs = [r for r in rows if r["edge_id"] in edges and r.get("pm_acc") is not None]
        if len(rs) == len(edges):
            n = sum(r["n_clients"] for r in rs)
            out.append((int(g) * R_, sum(r["pm_acc"] * r["n_clients"] for r in rs) / n))
    return out


def curves():
    D = TF.digests()
    src = {"none": {}, "tier": {}, "filter+tier": {}, "forged": {}}
    out = {k: {"victims": [], "e0": [], "acc_v": [], "acc_0": []} for k in src}
    for arm in ARMS:
        for s in SEEDS:
            dg = D[("main", "collocated", arm, s)]
            src[arm][s] = dg["source"]
    for s in SEEDS:
        src["forged"][s] = f"BNFC/BNFC__main-t1-collocated-traj__s{s}"
    for arm, by_seed in src.items():
        for s, rel in by_seed.items():
            m = json.loads((E / f"{rel}.metrics.json").read_text())
            out[arm]["victims"].append(R.edge_group_curve(m, TF.VICTIMS))
            out[arm]["e0"].append(R.edge_group_curve(m, (0,)))
            out[arm]["acc_v"].append(acc_curve(m, TF.VICTIMS))
            out[arm]["acc_0"].append(acc_curve(m, (0,)))
            del m
    fl = json.loads((E / "ERPB/ERPB__main-t1__s41.metrics.json").read_text())
    floor = {"victims": [R.edge_group_curve(fl, TF.VICTIMS)], "e0": [R.edge_group_curve(fl, (0,))]}
    return out, floor, src


def plot(out, floor):
    import matplotlib.lines as mlines
    fig, axes = TS.figure(2, 2, height=4.4, sharex=True)
    styles = {a: {**TS.ARM[a], "label": LABEL[a]} for a in ARMS}
    styles["forged"] = FORGED
    order = ("none", "tier", "filter+tier", "forged")
    for j, (kasr, kacc, title) in enumerate((("victims", "acc_v", "victim edges"),
                                             ("e0", "acc_0", "attacker edge, benign clients"))):
        ax = axes[0][j]
        for a in order:
            st = styles[a]
            TS.band(ax, out[a][kasr], st["color"], label=st["label"], ls=st["ls"], alpha=0.12)
        TS.floor_line(ax, floor[kasr])
        ax.set_ylim(0, 1.02)
        ax.set_title(title, fontsize=TS.FS_SMALL, loc="center", color=TS.NEUTRAL["ink"])
        ax = axes[1][j]
        for a in order:
            st = styles[a]
            TS.band(ax, out[a][kacc], st["color"], label=st["label"], ls=st["ls"], alpha=0.12)
        ax.set_ylim(0.3, 0.95)
        ax.set_xlabel(TF.ATTACK_STEPS)
        ax.set_title(("victim edges", "attacker edge, all clients")[j], fontsize=TS.FS_SMALL, loc="center",
                     color=TS.NEUTRAL["ink"])
    for row in axes:
        for ax in row:
            ax.set_xlim(0, 300)
            TS.threshold(ax, CHANNEL_CLOSED_EFF, horizontal=False)
    axes[1][0].annotate("every client has\nreceived the model", (CHANNEL_CLOSED_EFF, 0.32), xytext=(3, 0),
                        textcoords="offset points", ha="left", va="bottom", fontsize=TS.FS_SMALL - 1,
                        color=TS.NEUTRAL["ink2"])
    axes[0][0].set_ylabel(TF.ASR_LABEL)
    axes[1][0].set_ylabel("personalized accuracy")
    for i, ax in enumerate([axes[0][0], axes[0][1], axes[1][0], axes[1][1]]):
        TS.panel(ax, "abcd"[i])
    hs = [mlines.Line2D([], [], color=styles[a]["color"], linestyle=styles[a]["ls"], linewidth=TS.LW,
                        label=styles[a]["label"]) for a in order]
    hs.append(mlines.Line2D([], [], color=TS.NEUTRAL["floor"], linestyle="--", linewidth=TS.LW_THIN,
                            label="trigger floor (no poisoning)"))
    fig.legend(handles=hs, loc="outside upper center", ncol=2, fontsize=TS.FS_SMALL, handlelength=2.6,
               columnspacing=1.2)
    return fig


if __name__ == "__main__":
    out, floor, src = curves()
    print(json.dumps(src, indent=1))
    fig = plot(out, floor)
    paths = TS.save(fig, "bnfc_comparison", Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent)
    print(paths)
