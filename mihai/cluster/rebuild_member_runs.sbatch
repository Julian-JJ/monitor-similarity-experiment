#!/usr/bin/env bash
# Rebuild the Qwen3-4B and Gemma 4 31B member runs from a teammate's readable verdicts (their manifests are owner-only), then
# score the councils. CPU only; the teammate's files are only read. See docs/analysis/council-experiments.md.
#   sbatch --account=cpsc4880 --partition=day --cpus-per-task=2 --mem=8G --time=01:00:00 --output=$ME/logs/councils-%j.out \
#       mihai/cluster/rebuild_member_runs.sbatch
# Environment: SOURCE (the teammate's project directory), SUBMISSION_4B and SUBMISSION_GEMMA (the pinned-registry directories of the
# jobs that produced the verdicts), EXTRA_RUNS (further member run directories, space separated), OUT.
set -euo pipefail

ME="${ME:-/nfs/roberts/project/cpsc4880/cpsc4880_as4833}"
FRAMEWORK="${FRAMEWORK:-$ME/monitor-framework-councils}"
ANALYSIS_PY="${ANALYSIS_PY:-$ME/envs/monitor-analysis/bin/python}"
SOURCE="${SOURCE:-/nfs/roberts/project/cpsc4880/cpsc4880_jjj49}"
SUBMISSION_4B="${SUBMISSION_4B:-$SOURCE/logs/qwen-gemma-20261115T003651Z-2301448/registries/qwen3-4b}"
SUBMISSION_GEMMA="${SUBMISSION_GEMMA:-$SOURCE/logs/qwen-gemma-parallel-20261116T041642Z-797987/registries/gemma4-31b}"
EXTRA_RUNS="${EXTRA_RUNS:-}"
JOB="${SLURM_JOB_ID:-local}"
OUT="${OUT:-$ME/runs/councils-$JOB}"

export PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
cd "$FRAMEWORK"
[[ ! -e "$OUT" ]] || { echo "$OUT already exists; choose another OUT" >&2; exit 1; }
printf 'job=%s node=%s started_at=%s out=%s\n' "$JOB" "$(hostname)" "$(date -u +%FT%TZ)" "$OUT"
"$ANALYSIS_PY" scripts/freeze.py status

rebuild() {   # monitor, source run directory, pinned registry
    "$ANALYSIS_PY" scripts/rebuild_run.py --monitor "$1" --items "$2/items.jsonl" --registry-dir "$3" \
        --experiment configs/experiments/qwen-gemma-baseline.toml --server-logs "$SOURCE/logs/monitor-server-$1-"*.log \
        --reference-metrics "$2/metrics.csv" --out "$OUT/members/$1"
}
rebuild qwen3-4b "$SOURCE/runs/baseline" "$SUBMISSION_4B"
rebuild gemma4-31b "$SOURCE/runs/parallel/gemma4-31b/baseline" "$SUBMISSION_GEMMA"

runs=("$ME/runs/baseline" "$OUT/members/qwen3-4b" "$OUT/members/gemma4-31b")
# shellcheck disable=SC2206   # EXTRA_RUNS is deliberately word-split
runs+=($EXTRA_RUNS)
sha256sum "$ME/runs/baseline/items.jsonl" "$ME/runs/baseline/manifest.json"
"$ANALYSIS_PY" scripts/score_councils.py "${runs[@]}" --out "$OUT"
"$ANALYSIS_PY" scripts/compare_cells.py "${runs[@]}" --out "$OUT/comparisons.json"
printf 'finished_at=%s\n' "$(date -u +%FT%TZ)"
