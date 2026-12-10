"""harness/durability.py — 持久性（durability）：停手后良性端攻击成功率保持在阈值以上的有效轮数（2026-12-01）。

第 3 章（`subsec:metrics`）的定义：攻击者停止后，良性客户端攻击成功率仍高于 τ（0.5）的时间。
口径：零点 = 最后一个投毒云轮的末尾；取停手后第一个**低于** τ 的全量评估点，时间 = （该云轮 − 最后投毒云轮）× 每云轮有效轮数。
只用云轮末的全量评估点（云周期内攻击成功率会振荡，所以分层设定下读数依赖周期的相位；论文 5.1.4 已注明）。

    python3 harness/durability.py            # 打印 G8（分层）与 G8F（不分层）六个 run
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "experiments" / "attack" / "hfl-mechanism" / "results" / "P2"
KEY = "local_benign_asr"


def durability(rounds, last_poison_round, eff_per_round, threshold=0.5, key=KEY):
    """rounds = metrics.json 的 rounds[]。返回有效轮数；停手后一直没低于阈值返回 None。"""
    after = [(r["round"], r[key]) for r in rounds if r.get("round", 0) > last_poison_round and r.get(key) is not None]
    for k, v in after:
        if v < threshold:
            return (k - last_poison_round) * eff_per_round
    return None


def read(group, last_poison_round, eff_per_round):
    out = {}
    for f in sorted((RESULTS / group).glob("*.metrics.json")):
        d = json.loads(f.read_text())
        out[f.name.split("__")[-1].split(".")[0]] = durability(d["rounds"], last_poison_round, eff_per_round)
    return out


if __name__ == "__main__":
    print("G8  (分层，最后投毒云轮 30，×5):", read("G8", 30, 5))
    print("G8F (不分层，最后投毒轮 150，×1):", read("G8F", 150, 1))
