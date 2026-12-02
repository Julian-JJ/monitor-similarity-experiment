#!/usr/bin/env bash
# Submit one council-extension monitor job: one monitor, one experiment, one H200. Run on a Bouchet login node from the scratch
# framework copy. Everything it writes (runs, logs, caches) goes to scratch, because the course's project volume is at its file limit.
# See docs/analysis/council-extensions.md.
#   bash mihai/cluster/submit_council_ext.sh MONITOR EXPERIMENT_NAME HOURS [DEPENDS_ON_JOB_ID]
# EXPERIMENT_NAME is a file under configs/experiments without ".toml". Names containing "pilot" run with SCORE=0 (no labels read).
# Prints the job id. Environment: ME (your project directory, read for environments and weights), EXT (scratch workspace), SHARED
# and TEAM (the teammates' directories whose serving environments are used read-only), FRAMEWORK (the code copy the job reads),
# DEPENDENCY (replaces the DEPENDS_ON_JOB_ID argument).
set -euo pipefail

ME="${ME:-/nfs/roberts/project/cpsc4880/cpsc4880_as4833}"
EXT="${EXT:-/nfs/roberts/scratch/cpsc4880/cpsc4880_as4833/council-ext}"
SHARED="${SHARED:-/nfs/roberts/project/cpsc4880/cpsc4880_mae73}"
TEAM="${TEAM:-/nfs/roberts/project/cpsc4880/cpsc4880_jjj49}"
FRAMEWORK="${FRAMEWORK:-$EXT/framework}"
monitor="${1:?monitor}" experiment="${2:?experiment name}" hours="${3:?hours}" after="${4:-}"

serving="$SHARED/envs/monitor-vllm/bin/python"                 # vLLM 0.11.0, as the Qwen and GPT-OSS baselines
case "$monitor" in
    qwen3-4b) model="$EXT/models/qwen3-4b"; port=28501 ;;
    qwen3-14b) model="$ME/models/qwen3-14b"; port=28502 ;;
    qwen3-32b) model="$ME/models/qwen3-32b"; port=28503 ;;
    gpt-oss-120b) model="/nfs/roberts/scratch/cpsc4880/cpsc4880_as4833/models/gpt-oss-120b"; port=28504 ;;
    gemma4-31b) model="$EXT/models/gemma4-31b"; port=28505
        serving="$TEAM/envs/monitor-vllm-gemma4/bin/python" ;;  # vLLM 0.33.0, as the Gemma baseline
    qwen3-30b-a3b) model="$EXT/models/qwen3-30b-a3b"; port=28506 ;;
    *) echo "unknown monitor $monitor" >&2; exit 1 ;;
esac
spec="configs/experiments/$experiment.toml"
[[ -f "$FRAMEWORK/$spec" ]] || { echo "no $FRAMEWORK/$spec" >&2; exit 1; }
score=1
[[ "$experiment" == *pilot* ]] && score=0
depend=()
dependency="${DEPENDENCY:-}"                  # a full Slurm dependency string, for example afterok:123,afterany:456
[[ -z "$dependency" && -n "$after" ]] && dependency="afterany:$after"
[[ -n "$dependency" ]] && depend=(--dependency="$dependency" --kill-on-invalid-dep=yes)
mkdir -p "$EXT/runs/$monitor" "$EXT/logs"
ME="$EXT" FRAMEWORK="$FRAMEWORK" RUNS_DIR="$EXT/runs/$monitor" ANALYSIS_PY="$ME/envs/monitor-analysis/bin/python" \
SERVING_PY="$serving" MONITOR="$monitor" EXPERIMENT="$spec" MODEL_DIR="$model" PORT="$((port + RANDOM % 40 * 10))" SCORE="$score" \
sbatch --parsable --account=cpsc4880 --partition=gpu_h200 --nodes=1 --ntasks=1 --gpus=h200:1 --cpus-per-task=6 --mem=96G --no-requeue \
    --time="$hours:00:00" --job-name="$monitor.${experiment#council-}" --output="$EXT/logs/%x-%j.out" "${depend[@]}" \
    "$FRAMEWORK/junlin/run_monitor.sbatch"
