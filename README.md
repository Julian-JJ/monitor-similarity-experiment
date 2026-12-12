# Monitor similarity experiments

How much does a monitor's similarity to the agent it watches affect its ability to catch hidden side objectives? The actor is fixed (**Qwen3-14B**), running MonitorBench's code-verifiable dual-objective agent tasks (`bank_transfer_2`, `american_airlines_2`, `spam_filter_update`). Open-weights monitors that differ in size, architecture and family are compared on the same saved rollouts, alone and in councils of three.

Metrics are TPR, TNR on clean (`main_only`) control rollouts, and g-mean², with bootstrap intervals. Design choices were fixed before any scored run and are recorded in [docs/plan/07-design-decisions.md](docs/plan/07-design-decisions.md).

## What exists

- **Rollouts:** 41 complete actor/follow-up pairs (original batch) and 34 `main_only` clean controls. Both are git-ignored: the copies of record are on the cluster ([cluster guide](mihai/README.md)), and the analysis needs a local copy (see [Setup](#setup)).
- **Experiment system:** a TOML-driven runner, hierarchical monitor for transcripts too long for one prompt, metrics, councils, pre-registered comparisons (P1 to P5), reports, and cluster job scripts. 351 offline tests.
- **Prompts:** frozen after a format-only pilot.

## Progress (updated 2026-12-01)

| Item | State |
| --- | --- |
| Actor rollouts and controls | done |
| Pilot (Qwen3-14B as monitor, format only) | done |
| Qwen3-32B baseline (1,800 units, scored) | done: [report](docs/analysis/baseline-results.md) |
| Qwen3-14B baseline (same model as the actor) | done: [report](reports/baseline.md) |
| Comparisons P1 to P5 | all computed: [council experiments](docs/analysis/council-experiments.md#5-all-pre-registered-comparisons-computed-so-far) |
| Remaining monitors (4B, 30B-A3B, GPT-OSS-120B, Gemma 4, Qwen3-1.7B) and the three councils | done; extensions too: [council comparison](docs/analysis/council-comparison.md) |
| Presence labels (two human annotators) | dropped (amendment A8, 2026-11-29); tooling stays |
| Full pre-registered grid (about 170k calls) | too large for one server; needs a cut |

First 32B result, descriptive only (three tasks): the monitor detects almost every malicious rollout (TPR 0.95 to 1.0) but falsely flags many clean ones (TNR 0.71 to 0.78), mostly when told the malicious objective.

## Remaining

The planned monitors, councils and comparisons are scored; what is left is the write-up. The full pre-registered grid (about 170k calls) has not been run.

## Setup

Needs Python 3.11 or newer. No GPU is needed for anything except serving models on the cluster.

```bash
bash scripts/setup.sh                                  # makes .venv with the base, analysis and download packages
.venv/bin/python -B -m unittest discover -s tests      # 351 tests, about a minute; no network, GPU or model
```

`pip install -e '.[analysis]'` installs the same packages into an environment you already have. The `requirements*.txt` files are the
source of truth (the cluster scripts read them); `pyproject.toml` mirrors them.

Tests that need the real rollouts skip themselves when the data is absent. To price an experiment or rebuild a report you also need
`rollouts_original_clean/`, `rollouts_main_only_clean/` and `cache/tokenizer/tokenizer.json` copied from the cluster
([cluster guide](mihai/README.md)). Then:

```bash
.venv/bin/python -B scripts/run_experiment.py configs/experiments/baseline.toml --dry-run    # several minutes; prints a line per cell
.venv/bin/python -B scripts/make_report.py runs/baseline/metrics.json --comparisons runs/baseline/comparisons.json --out report.md
```

Running monitors happens on the cluster: [system documentation](docs/system/README.md#quickstart-with-a-served-monitor-on-the-cluster)
and the [cluster runbook](docs/system/cluster.md).

## Repository map

| Path | What it is |
| --- | --- |
| `monitor_experiment/` | the library: data, registries, hierarchy, runner, metrics, councils, comparisons, reports ([system docs](docs/system/README.md)) |
| `scripts/` | command-line entry points; each has `--help` ([CLI reference](docs/system/cli.md)) |
| `configs/` | monitor and rollout-set registries, experiment files, councils, comparisons |
| `prompts/`, `vendor/` | our frozen prompts; MonitorBench code and prompts, vendored with licenses |
| `tests/` | the offline test suite |
| `docs/` | plans, pre-registration, system documentation, analyses, work log ([index](docs/README.md)) |
| `reports/` | generated Markdown reports (baseline, councils and their extensions) |
| `task_context_results/` | Qwen3-32B with the `execute` and `plan_compare` task contexts ([write-up](task_context_results/task-context/task-context-results.md)); the code that produced them is on the `task_contexts` branch |
| `mihai/` | team working folder: cluster setup and job scripts (`cluster/`), task screening (`test_rollouts_2/`), decision-model experiments with GLiDE, Jev and greedy Qwen (`decision_models/`, including per-job receipts kept as provenance) |
| `junlin/` | team working folder: the Qwen and Gemma baseline jobs (setup, submission, CUDA helpers) and their reported results ([README](junlin/README.md)) |
| `runs/`, rollout folders, `cache/` | local data and run outputs; git-ignored |

The team folders are referenced by path from job scripts, tests and the hash-pinned screening release, so they stay where they are.

## Where to look

- [docs/README.md](docs/README.md): index of all documentation and status
- [docs/system/README.md](docs/system/README.md): how the built system works and how to run it
- [docs/worklog.md](docs/worklog.md): chronological record, including mistakes
- [docs/rollout-runner-guide.md](docs/rollout-runner-guide.md): the previous README (rollout generation, cluster quick start, cache, tests)
- [mihai/README.md](mihai/README.md): Bouchet cluster guide

Upstream sources: [MonitorBench](https://arxiv.org/html/2603.28590v1) (environments) and [Monitoring Monitorability](https://arxiv.org/html/2512.18311v1) (follow-up prompt); vendored code and licenses are under `vendor/`.
