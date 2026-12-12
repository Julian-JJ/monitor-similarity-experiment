# Qwen and Gemma baseline jobs

This folder holds the cluster jobs for the size and family baselines: Qwen3-1.7B and 4B, and Gemma 4 E2B, E4B, 12B and 31B. Each is
judged with the same settings as the Qwen3-32B and 14B baselines. The full runbook is
[docs/system/qwen-gemma-jobs.md](../docs/system/qwen-gemma-jobs.md).

| File | What it does |
| --- | --- |
| `submit_qwen_gemma_baselines.sh` | submits the baselines on Bouchet (`--dry-run`, `--parallel`, `--diagnostic`, ...); never runs inference on the login node |
| `run.sh` | short entry point for the submitter: `run.sh qwen`, `run.sh gemma`, `run.sh debug` |
| `retry.sh` | resubmits unfinished models in parallel and keeps healthy results |
| `setup.sh`, `setup.sbatch`, `setup_cluster_env.py` | prepare the cluster environments and save settings (no weights, no jobs) |
| `download_monitor.sbatch`, `run_monitor.sbatch` | download one monitor's weights on a CPU node; serve one monitor and run an experiment file against it |
| `cuda_toolkit.sh`, `serve_with_cuda.sh`, `repair_gemma.sbatch` | CUDA toolkit loading and the Gemma serving fixes |
| `seed_monitor_run.py` | imports finalized units from the shared baseline into one model's run |
| `compile_results.py`, `export_results.sh` | render the reported tables; read-only audit of the cluster artifacts |
| `results.md`, `results/reported-baseline.json` | the reported results (copied from `reports/baseline.md` at `476f186`) |
| `review.md` | validity review of those results |

These jobs are separate from `mihai/cluster/`, whose scripts keep their own behavior. Tests in `tests/` refer to files here by path,
so do not move them without updating the tests.
