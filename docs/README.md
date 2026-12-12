# Documentation index

| Document | What it is |
| --- | --- |
| [Repository README](../README.md) · [Rollout runner guide](rollout-runner-guide.md) | project overview and progress; the previous README (rollout generation, cache, tests) |
| [Cluster guide](../mihai/README.md) | Bouchet locations, installed software, saved data, local copy |
| [Work log](worklog.md) | chronological record of what was done, including mistakes and declined actions |
| [Scope](plan/01-scope.md) · [Setup](plan/02-setup-and-architecture.md) · [Rollouts](plan/03-rollouts.md) · [Monitor evaluation](plan/04-monitor-evaluation.md) | the intended framework |
| **[System documentation](system/README.md)** | **how the built system works**: architecture, every module, file formats, metrics, commands, how to add things |
| [Cluster runbook](system/cluster.md) · [Collections](system/collections.md) | Phase B: the scripts for the control rollouts, serving monitors and the pilot, and what is and is not verified |
| [Experiment framework](plan/06-experiment-framework.md) | the plan behind it; Phase A is built (status table inside), Phases B and C are not |
| [Design decisions](plan/07-design-decisions.md) | choices fixed before any results: monitor pool, councils and voting rules, plans per task, the information-presence label protocol, confirmatory comparisons, compute stance, amendment log |
| [Hierarchical monitor](plan/05-hierarchical-monitor.md) | design of the monitor for transcripts too long for one prompt; status and open decisions |
| [Transcript token counts](analysis/transcript-token-counts.md) | measurements: which prompts fit a context window; dry-run plan and cost |
| [Baseline results](analysis/baseline-results.md) | Qwen3-32B baseline: what ran, metrics, per-task and per-told breakdown, confounds |
| [Baseline research notes](research/monitor-baseline-notes.md) | what MonitorBench's code and the two papers do; reliability of each source; what is not established |
| [Evaluator notes](evaluator-notes.md) | differences between the paper's task checks and the vendored code |
| [Rollout format](rollout-format.md) | the saved artifact schema |

## Status

The current status and progress table are in the [repository README](../README.md#progress-updated-2026-12-01); this index no longer
keeps its own copy. Results: [baseline](analysis/baseline-results.md), [council experiments](analysis/council-experiments.md),
[council extensions](analysis/council-extensions.md), [council comparison](analysis/council-comparison.md).

## Historical: changed in the repository on 2026-10-19

New files are listed in the work log ([part 1](worklog.md#files-created-part-1), [part 2](worklog.md#files-created-part-2)); the system documentation is under [`system/`](system/README.md). Edits to existing files:

| File | Change | Why |
| --- | --- | --- |
| `README.md` | status text, a "Monitor planning and local analysis" section, link to this index | the old text said hierarchical aggregation was only planned |
| `docs/plan/01-scope.md` | status line; reading guide gains item 5 and links | match the new documents |
| `docs/plan/02-setup-and-architecture.md` | `run_monitors.py` replaced by `run_experiment.py` and its companions (built) | the table implied only three entry points, one of them never built under that name |
| `docs/plan/04-monitor-evaluation.md` | measured need for a hierarchical condition; baseline uses upstream's A–D prompt; implementation status; the proposed `run_monitors.py --config configs/monitors.toml` marked superseded | `configs/monitors.toml` is now the monitor registry |
| `docs/rollout-format.md` | renderer now exists; says what it reads | the text said "future" renderers |
| `docs/plan/04-monitor-evaluation.md` | pointer to the experiment-framework plan (added later the same day) | the implementation sequence there is superseded |
| `vendor/README.md` | points to the new `monitorbench_monitor/` subset | new vendored files |
| `mihai/README.md` | local copy, tracked results, the monitor section rewritten to describe the built runner | the old text said no monitor code existed |
| `docs/plan/05-hierarchical-monitor.md`, `06-experiment-framework.md`, `07-design-decisions.md` | status lines, test counts, Phase A status table, measured dry-run costs, presence-annotation effort | they described the library alone, or a plan not yet built |
| `README.md` | the monitor section now lists the built commands and the real test count | |
| `monitor_experiment/__init__.py` | docstring mentions the monitor library | accuracy |
