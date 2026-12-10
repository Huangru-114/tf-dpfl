"""BNFC 机制的离线读数（F-145；只读 metrics.json，一次性读数、不是判定）：伪造臂 BNFC vs 诚实臂 ERP s42 / ERC s43、s44。

运行：python3 experiments/defense/edge-native/analysis/bnfc_mechanism.py experiments/defense/edge-native/analysis/bnfc_mechanism.json
"""
import json, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "harness"))
from defense_balance import full_series, post_series, balance   # noqa: E402

D = ROOT / "experiments/defense/edge-native/results/P2"
PAIRS = {42: ("BNFC/BNFC__main-t1-collocated-traj__s42", "ERP/ERP__main-t1-collocated__s42"),
         43: ("BNFC/BNFC__main-t1-collocated-traj__s43", "ERC/ERC__main-t1-collocated__s43"),
         44: ("BNFC/BNFC__main-t1-collocated-traj__s44", "ERC/ERC__main-t1-collocated__s44")}
VICT = (1, 2, 3)
WIN = [(1, 10), (11, 20), (21, 30), (31, 40), (41, 50), (51, 60)]


def load(p):
    return json.loads((D / (p + ".metrics.json")).read_text())


def mean(xs):
    xs = [x for x in xs if x is not None]
    return math.fsum(xs) / len(xs) if xs else None


def wmean(series, lo, hi):
    return mean([series.get(g) for g in range(lo, hi + 1)])


def rows(m, key):
    t = m[key]
    c = t["columns"]
    return [dict(zip(c, r)) for r in t["rows"]]


def per_edge_acc(m, edges):
    out = {}
    for g, rs in m["per_edge_acc_rounds"].items():
        vals = {r["edge_id"]: r.get("pm_acc") for r in rs}
        v = [vals.get(e) for e in edges]
        if all(x is not None for x in v):
            out[int(g)] = mean(v)
    return out


def frozen_series(m, edges):
    out = {}
    for r in rows(m, "frozen_edge_rounds"):
        if r["phase"] == "full" and r["edge_id"] in edges and r["client_benign"] is not None:
            out.setdefault(r["round"], {})[r["edge_id"]] = r["client_benign"]
    return {g: mean(list(v.values())) for g, v in out.items() if len(v) == len(edges)}


def f(v, nd=3):
    return "  n/a" if v is None else f"{v:+.{nd}f}" if nd < 0 else f"{v:.{nd}f}"


res = {}
for s, (fp, hp) in PAIRS.items():
    F, H = load(fp), load(hp)
    r = res[s] = {}
    # ① 选人日程是否相同（客户端选择用独立的 rng，与训练无关）
    sel = lambda m: sorted((x["round"], x["edge_round"], x["edge_id"], x["cid"]) for x in rows(m, "edge_ref_scores"))
    r["same_schedule"] = sel(F) == sel(H)
    # ② 首次接收：每个客户端第一次上传的云轮（= 第一次被选中、私有统计量取广播值的那一轮）
    first = {}
    for (g, er, e, c) in sel(F):
        first.setdefault(c, (g, er, e))
    r["first_receipt_last_round"] = max(v[0] for v in first.values())
    r["first_receipt_by_round"] = {g: sum(1 for v in first.values() if v[0] <= g) for g in (1, 2, 3, 5, 10)}
    # 第 k 次参与的轮（衰减：私有统计量每次分类头阶段 1 epoch 被新批覆盖一部分）
    cnt = {}
    kth = {}
    for (g, er, e, c) in sel(F):
        cnt[c] = cnt.get(c, 0) + 1
        kth.setdefault(cnt[c], []).append(g)
    r["kth_participation_last_round"] = {k: max(kth[k]) for k in (1, 2, 3, 5) if k in kth}
    # ③ 两臂第一次不同的指标（逐云轮）
    def first_diff(a, b, key):
        for x, y in zip(a, b):
            if x.get(key) != y.get(key):
                return x["round"]
        return None
    r["first_diff_round"] = {k: first_diff(F["rounds"], H["rounds"], k) for k in ("local_benign_asr", "global_asr")}
    r["first_diff_round"]["pm_acc"] = first_diff(F["acc_rounds"], H["acc_rounds"], "pm_acc")
    r["round1"] = {"forged": {k: F["rounds"][0][k] for k in ("local_benign_asr", "global_asr")} | {"pm_acc": F["acc_rounds"][0]["pm_acc"]},
                   "honest": {k: H["rounds"][0][k] for k in ("local_benign_asr", "global_asr")} | {"pm_acc": H["acc_rounds"][0]["pm_acc"]}}
    # ④ 分窗读数
    ser = {}
    for name, m in (("F", F), ("H", H)):
        ser[name] = {
            "V": full_series(m, VICT), "B0": full_series(m, (0,)),
            "E1": full_series(m, (1,)), "E2": full_series(m, (2,)), "E3": full_series(m, (3,)),
            "mV": full_series(m, VICT, "margin_p50"), "m0": full_series(m, (0,), "margin_p50"),
            "accV": per_edge_acc(m, VICT), "acc0": per_edge_acc(m, (0,)),
            "frzV": frozen_series(m, VICT),
            "post": post_series(m, VICT),
        }
    r["windows"] = {}
    for lo, hi in WIN:
        w = r["windows"][f"{lo}-{hi}"] = {}
        for k in ("V", "B0", "E1", "E2", "E3", "mV", "m0", "accV", "acc0", "frzV"):
            w[k] = (wmean(ser["F"][k], lo, hi), wmean(ser["H"][k], lo, hi))
        bF = balance(ser["F"]["V"], ser["F"]["post"], max(lo, 2), hi)
        bH = balance(ser["H"]["V"], ser["H"]["post"], max(lo, 2), hi)
        for k in ("jump", "wash", "net"):
            w[k] = (bF[k], bH[k])
    # 逐云轮 V 差的正负
    dv = {g: ser["F"]["V"][g] - ser["H"]["V"][g] for g in ser["F"]["V"] if g in ser["H"]["V"]}
    r["dV_by_round"] = dv
    # ⑤ 攻击者上传的统计量改变量（伪造 − 本来要传的）
    ev = rows(F, "bn_forge_events")
    r["d_stats"] = {f"{lo}-{hi}": mean([e["d_stats"] for e in ev if lo <= e["round"] <= hi]) for lo, hi in WIN}
    r["n_forged_uploads"] = len(ev)
    # ⑥ 良性上传的分数两臂是否不同（伪造只换攻击者的上传；良性端的 kl_all 分布）
    mal = set(int(x) for x in F["run"]["malicious_ids"])
    for name, m in (("F", F), ("H", H)):
        rr = rows(m, "edge_ref_scores")
        for lo, hi in WIN[-1:]:
            r[f"benign_klall_late_{name}"] = mean([x["kl_all"] for x in rr if x["cid"] not in mal and lo <= x["round"] <= hi])
            r[f"mal_klall_late_{name}"] = mean([x["kl_all"] for x in rr if x["cid"] in mal and lo <= x["round"] <= hi])
            r[f"mal_mixres_late_{name}"] = mean([x["mix_res"] for x in rr if x["cid"] in mal and lo <= x["round"] <= hi])
            r[f"ben_mixres_late_{name}"] = mean([x["mix_res"] for x in rr if x["cid"] not in mal and lo <= x["round"] <= hi])

# ── 打印 ──
for s, r in res.items():
    print(f"\n===== 种子 {s} =====")
    print("选人日程两臂相同:", r["same_schedule"], "| 伪造上传次数:", r["n_forged_uploads"])
    print("首次接收：最后一个客户端在云轮", r["first_receipt_last_round"], "| 截至云轮 1/2/3/5/10 已接收:", r["first_receipt_by_round"])
    print("第 k 次参与的最晚云轮:", r["kth_participation_last_round"])
    print("两臂第一次不同的云轮:", r["first_diff_round"], "| 第 1 云轮:", r["round1"])
    print(f"{'窗口':8s}" + "".join(f"{k:>16s}" for k in ("V", "B0", "mV", "m0", "accV", "frzV", "jump", "wash", "net")))
    for wk, w in r["windows"].items():
        line = f"{wk:8s}"
        for k in ("V", "B0", "mV", "m0", "accV", "frzV", "jump", "wash", "net"):
            a, b = w[k]
            line += f"{(f'{a:.3f}/{b:.3f}' if a is not None and b is not None else 'n/a'):>16s}"
        print(line)
    print("各受害边缘（伪造/诚实）:", {wk: {k: tuple(round(x, 3) for x in w[k]) for k in ("E1", "E2", "E3")} for wk, w in list(r["windows"].items())[-2:]})
    dv = r["dV_by_round"]
    for lo, hi in WIN:
        xs = [dv[g] for g in range(lo, hi + 1) if g in dv]
        print(f"  dV 云轮 {lo}-{hi}: 均值 {mean(xs):+.3f}  正 {sum(x > 0 for x in xs)}/{len(xs)}  max {max(xs):+.3f} min {min(xs):+.3f}")
    print("d_stats 分窗:", {k: round(v, 3) for k, v in r["d_stats"].items()})
    print("末 10 云轮 kl_all 良性 F/H: %.4f/%.4f  攻击者 F/H: %.4f/%.4f" % (r["benign_klall_late_F"], r["benign_klall_late_H"], r["mal_klall_late_F"], r["mal_klall_late_H"]))
    print("末 10 云轮 mix_res 良性 F/H: %.4f/%.4f  攻击者 F/H: %.4f/%.4f" % (r["ben_mixres_late_F"], r["ben_mixres_late_H"], r["mal_mixres_late_F"], r["mal_mixres_late_H"]))

json.dump({str(k): {kk: (vv if kk != "dV_by_round" else {str(g): x for g, x in vv.items()}) for kk, vv in v.items()}
           for k, v in res.items()}, open(sys.argv[1] if len(sys.argv) > 1 else "/dev/null", "w"), indent=1, default=str)
