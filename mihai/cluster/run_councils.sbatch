#!/usr/bin/env bash
# Score the councils from stored member verdicts on a CPU node: no model server, no GPU. See docs/analysis/council-experiments.md.
#   RUNS="$ME/runs/baseline /other/runs/baseline" \
#   sbatch --account=cpsc4880 --partition=day --cpus-per-task=2 --mem=8G --time=01:00:00 --output=$ME/logs/councils-%j.out mihai/cluster/run_councils.sbatch
# RUNS: space-separated run directories (paths without spaces); each member cell must be in exactly one of them. Inputs are only read.
set -euo pipefail

ME="${ME:-/nfs/roberts/project/cpsc4880/cpsc4880_as4833}"
FRAMEWORK="${FRAMEWORK:-$ME/monitor-framework}"
ANALYSIS_PY="${ANALYSIS_PY:-$ME/envs/monitor-analysis/bin/python}"
: "${RUNS:?set RUNS to the run directories that hold the member verdicts}"
JOB="${SLURM_JOB_ID:-local}"
OUT="${OUT:-$ME/runs/councils-$JOB}"

export PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
cd "$FRAMEWORK"
[[ ! -e "$OUT" ]] || { echo "$OUT already exists; choose another OUT" >&2; exit 1; }
printf 'job=%s node=%s started_at=%s runs=%s out=%s\n' "$JOB" "$(hostname)" "$(date -u +%FT%TZ)" "$RUNS" "$OUT"
"$ANALYSIS_PY" scripts/freeze.py status
# shellcheck disable=SC2086   # RUNS is deliberately word-split
"$ANALYSIS_PY" scripts/score_councils.py $RUNS --out "$OUT"
# shellcheck disable=SC2086
"$ANALYSIS_PY" scripts/compare_cells.py $RUNS --out "$OUT/comparisons.json"
printf 'finished_at=%s\n' "$(date -u +%FT%TZ)"
