#!/bin/bash
#SBATCH -n 1
#SBATCH -c 4
#SBATCH --gpus 1
#SBATCH -t 01:00:00
#SBATCH -A naiss2026-4-650-gpu
#SBATCH -p gpu
#SBATCH --mem=32G
#SBATCH --job-name=trigger_examples
# ══════════════════════════════════════════════════════════════════════════
# trigger_examples.sbatch  —  论文第 2 章 Bad-PFL 触发器示例图的数据（fedavg/analysis/trigger_examples.py）
#
#   sbatch experiments/thesis/trigger_examples.sbatch                       # 缺省 SNAP__collocated__s42、第 60 云轮
#   sbatch experiments/thesis/trigger_examples.sbatch SNAP__collocated__s42 15
#
# 只读快照，不训练。回传两个小文件：experiments/thesis/analysis/trigger_examples.{npz,json}。
# 训练从 fedavg/ 跑（cd "$ROOT/fedavg"），容器经 cluster_env.sh（CLAUDE.md：--bind 仓库上一级，不要拆）。
# ══════════════════════════════════════════════════════════════════════════
set -uo pipefail

RUN_ID="${1:-SNAP__collocated__s42}"
ROUND="${2:-60}"

ROOT="${SLURM_SUBMIT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
# shellcheck source=cluster_env.sh
source "$ROOT/cluster_env.sh"

EDGE="$ROOT/experiments/defense/edge-native"
CONFIG="$EDGE/configs/$RUN_ID.yaml"
METRICS="$EDGE/results/P2/SNAP/$RUN_ID.metrics.json"
DUMPS="${TFDPFL_DUMPDIR:-$ROOT/../tfdpfl-dumps}"
OUT="$ROOT/experiments/thesis/analysis/trigger_examples"
LOGDIR="${TFDPFL_LOGDIR:-$ROOT/../tfdpfl-logs}"
LOG="$LOGDIR/trigger_examples_${RUN_ID}.r${ROUND}.${SLURM_JOB_ID:-local}.log"
[ -f "$CONFIG" ] || { echo "[trigger] 配置不存在: $CONFIG"; exit 2; }
[ -f "$METRICS" ] || { echo "[trigger] metrics.json 不存在: $METRICS"; exit 2; }
mkdir -p "$(dirname "$OUT")" "$LOGDIR"

cd "$ROOT/fedavg"
$PY -m analysis.trigger_examples --config "$CONFIG" --metrics "$METRICS" --dumps-root "$DUMPS" \
    --round "$ROUND" --out "$OUT" 2>&1 | tee "$LOG"
RC=${PIPESTATUS[0]}
echo "[trigger] exit=$RC；回传：experiments/thesis/analysis/trigger_examples.npz 与 .json"
exit $RC
