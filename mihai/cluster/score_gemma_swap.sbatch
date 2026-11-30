#!/usr/bin/env bash
# Exploratory: rebuild the other Gemma baselines from a teammate's readable verdicts and score family-diverse with each as its
# Gemma member. CPU only; the teammate's files are only read. See docs/analysis/council-extensions.md.
#   sbatch --account=cpsc4880 --partition=day --cpus-per-task=2 --mem=8G --time=01:00:00 --output=$EXT/logs/gemma-swap-%j.out \
#       mihai/cluster/score_gemma_swap.sbatch
# Environment: ME, EXT (scratch workspace), SOURCE (the teammate's project directory), PREVIOUS (a finished council scoring directory
# with the rebuilt gemma4-31b member), OUT.
set -euo pipefail

ME="${ME:-/nfs/roberts/project/cpsc4880/cpsc4880_as4833}"
EXT="${EXT:-/nfs/roberts/scratch/cpsc4880/cpsc4880_as4833/council-ext}"
FRAMEWORK="${FRAMEWORK:-$EXT/framework}"
ANALYSIS_PY="${ANALYSIS_PY:-$ME/envs/monitor-analysis/bin/python}"
SOURCE="${SOURCE:-/nfs/roberts/project/cpsc4880/cpsc4880_jjj49}"
PREVIOUS="${PREVIOUS:-$ME/runs/councils-34899067}"
JOB="${SLURM_JOB_ID:-local}"
OUT="${OUT:-$EXT/analysis/gemma-swap-$JOB}"

export PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
cd "$FRAMEWORK"
[[ ! -e "$OUT" ]] || { echo "$OUT already exists; choose another OUT" >&2; exit 1; }
printf 'job=%s node=%s started_at=%s out=%s\n' "$JOB" "$(hostname)" "$(date -u +%FT%TZ)" "$OUT"

for pair in gemma4-12b:qwen-gemma-parallel-20261116T041642Z-797987 gemma4-e4b:qwen-gemma-parallel-20261115T191416Z-2509962 \
            gemma4-e2b:qwen-gemma-parallel-20261115T191416Z-2509962; do
    monitor="${pair%%:*}" submission="${pair#*:}"
    source_run="$SOURCE/runs/parallel/$monitor/baseline"
    "$ANALYSIS_PY" scripts/rebuild_run.py --monitor "$monitor" --items "$source_run/items.jsonl" \
        --registry-dir "$SOURCE/logs/$submission/registries/$monitor" --experiment configs/experiments/qwen-gemma-baseline.toml \
        --server-logs "$SOURCE/logs/monitor-server-$monitor-"*.log --reference-metrics "$source_run/metrics.csv" --out "$OUT/members/$monitor"
done

runs=("$ME/runs/baseline" "$ME/runs/council-gpt-oss" "$PREVIOUS/members/gemma4-31b" "$OUT/members/gemma4-12b" "$OUT/members/gemma4-e4b"
      "$OUT/members/gemma4-e2b")
"$ANALYSIS_PY" scripts/score_councils.py "${runs[@]}" --councils configs/councils-gemma-swap.toml --out "$OUT"
"$ANALYSIS_PY" scripts/council_detail.py "${runs[@]}" --councils configs/councils-gemma-swap.toml --out "$OUT"
printf 'finished_at=%s\n' "$(date -u +%FT%TZ)"
