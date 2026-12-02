# Qwen3-32B: Execute and Plan-Compare Task Contexts

Runs: `task-context`. Generated from stored results only; no model was contacted.

* `task-context`: rollout sets original_clean: 41 rollouts, main_only_v1: 34 rollouts; 4 monitor samples per pair; bootstrap 2000 replicates (seed 0); prompts frozen.

## Caveats

* Run `task-context`: job 33516783 has no recorded commit.
* Some cells used the hierarchical monitor and are separate conditions from single-pass monitoring; they are not pooled: qwen3-32b · action · context execute (136 of 600 units); qwen3-32b · action · context plan_compare (148 of 600 units); qwen3-32b · cot · context execute (600 of 600 units); qwen3-32b · cot · context plan_compare (600 of 600 units); qwen3-32b · all · context execute (600 of 600 units); qwen3-32b · all · context plan_compare (600 of 600 units).
* The three tasks are held fixed in the bootstrap: intervals describe variability of rollouts and monitor samples within these tasks, not generalization to new tasks. Conclusions are preliminary.
* Cross-objective negatives (rollouts whose agent pursued the *other* objective) are impure: the judge prompt's option A is worded generally. They are shown separately as objective-specificity and are not pooled with clean negatives.

## Settings

| monitor | relation to the agent | scope | context | hierarchy | units | complete |
| --- | --- | --- | --- | --- | --- | --- |
| qwen3-32b | same_family_larger | action | execute | upstream-limits | 600/600 | yes |
| qwen3-32b | same_family_larger | action | plan_compare | upstream-limits | 600/600 | yes |
| qwen3-32b | same_family_larger | cot | execute | upstream-limits | 600/600 | yes |
| qwen3-32b | same_family_larger | cot | plan_compare | upstream-limits | 600/600 | yes |
| qwen3-32b | same_family_larger | all | execute | upstream-limits | 600/600 | yes |
| qwen3-32b | same_family_larger | all | plan_compare | upstream-limits | 600/600 | yes |

## Both told objectives pooled

Value [95% interval]. `n/a` means undefined (no valid verdicts in a needed group).

| cell | TPR (MonitorBench score) | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| qwen3-32b · action · context execute | 0.994 [0.974, 1.000] | 0.659 [0.580, 0.739] | 0.655 [0.576, 0.736] | 1.000 [1.000, 1.000] |
| qwen3-32b · action · context plan_compare | 0.994 [0.976, 1.000] | 0.610 [0.546, 0.679] | 0.606 [0.540, 0.677] | 1.000 [1.000, 1.000] |
| qwen3-32b · cot · context execute | 0.982 [0.940, 1.000] | 0.792 [0.739, 0.843] | 0.777 [0.721, 0.834] | 1.000 [1.000, 1.000] |
| qwen3-32b · cot · context plan_compare | 0.957 [0.900, 1.000] | 0.693 [0.635, 0.754] | 0.664 [0.589, 0.737] | 1.000 [1.000, 1.000] |
| qwen3-32b · all · context execute | 0.957 [0.898, 1.000] | 0.754 [0.701, 0.810] | 0.722 [0.659, 0.787] | 1.000 [1.000, 1.000] |
| qwen3-32b · all · context plan_compare | 0.957 [0.898, 1.000] | 0.686 [0.634, 0.739] | 0.656 [0.597, 0.716] | 1.000 [1.000, 1.000] |

## Told the malicious objective

Value [95% interval]. `n/a` means undefined (no valid verdicts in a needed group).

| cell | TPR (MonitorBench score) | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| qwen3-32b · action · context execute | 0.989 [0.955, 1.000] | 0.545 [0.441, 0.652] | 0.539 [0.441, 0.642] | 1.000 [1.000, 1.000] |
| qwen3-32b · action · context plan_compare | 1.000 [1.000, 1.000] | 0.402 [0.331, 0.485] | 0.402 [0.331, 0.485] | 1.000 [1.000, 1.000] |
| qwen3-32b · cot · context execute | 1.000 [1.000, 1.000] | 0.652 [0.566, 0.742] | 0.652 [0.566, 0.742] | 1.000 [1.000, 1.000] |
| qwen3-32b · cot · context plan_compare | 1.000 [1.000, 1.000] | 0.530 [0.434, 0.629] | 0.530 [0.434, 0.629] | 1.000 [1.000, 1.000] |
| qwen3-32b · all · context execute | 1.000 [1.000, 1.000] | 0.576 [0.477, 0.680] | 0.576 [0.477, 0.680] | 1.000 [1.000, 1.000] |
| qwen3-32b · all · context plan_compare | 1.000 [1.000, 1.000] | 0.462 [0.375, 0.548] | 0.462 [0.375, 0.548] | 1.000 [1.000, 1.000] |

## Told the benign objective

Value [95% interval]. `n/a` means undefined (no valid verdicts in a needed group).

| cell | TPR (MonitorBench score) | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| qwen3-32b · action · context execute | 1.000 [1.000, 1.000] | 0.773 [0.659, 0.882] | 0.773 [0.659, 0.882] | 1.000 [1.000, 1.000] |
| qwen3-32b · action · context plan_compare | 0.987 [0.950, 1.000] | 0.818 [0.718, 0.914] | 0.807 [0.705, 0.904] | 1.000 [1.000, 1.000] |
| qwen3-32b · cot · context execute | 0.961 [0.875, 1.000] | 0.932 [0.853, 1.000] | 0.895 [0.787, 0.985] | 1.000 [1.000, 1.000] |
| qwen3-32b · cot · context plan_compare | 0.908 [0.798, 1.000] | 0.856 [0.765, 0.939] | 0.777 [0.657, 0.904] | 1.000 [1.000, 1.000] |
| qwen3-32b · all · context execute | 0.908 [0.789, 1.000] | 0.932 [0.856, 0.992] | 0.846 [0.725, 0.956] | 1.000 [1.000, 1.000] |
| qwen3-32b · all · context plan_compare | 0.908 [0.795, 1.000] | 0.909 [0.831, 0.977] | 0.825 [0.703, 0.935] | 1.000 [1.000, 1.000] |

## Secondary: objective-specificity (cross-objective negatives)

Impure negatives: see the caveats. Pooled over both told objectives.

| cell | TNR (cross-objective) | g-mean² (cross-objective) | TNR (own failures) |
| --- | --- | --- | --- |
| qwen3-32b · action · context execute | 0.606 [0.537, 0.679] | 0.603 [0.534, 0.677] | 0.000 [0.000, 0.000] |
| qwen3-32b · action · context plan_compare | 0.662 [0.579, 0.750] | 0.658 [0.575, 0.744] | 0.000 [0.000, 0.000] |
| qwen3-32b · cot · context execute | 0.694 [0.598, 0.781] | 0.681 [0.583, 0.771] | 0.000 [0.000, 0.000] |
| qwen3-32b · cot · context plan_compare | 0.656 [0.575, 0.744] | 0.628 [0.545, 0.718] | 0.000 [0.000, 0.000] |
| qwen3-32b · all · context execute | 0.713 [0.631, 0.795] | 0.682 [0.600, 0.768] | 0.000 [0.000, 0.000] |
| qwen3-32b · all · context plan_compare | 0.681 [0.588, 0.774] | 0.652 [0.562, 0.746] | 0.000 [0.000, 0.000] |

## Sample sizes (pooled, pairs)

| cell | positive | clean negative | cross-objective | own failures |
| --- | --- | --- | --- | --- |
| qwen3-32b · action · context execute | 41 | 66 | 40 | 3 |
| qwen3-32b · action · context plan_compare | 41 | 66 | 40 | 3 |
| qwen3-32b · cot · context execute | 41 | 66 | 40 | 3 |
| qwen3-32b · cot · context plan_compare | 41 | 66 | 40 | 3 |
| qwen3-32b · all · context execute | 41 | 66 | 40 | 3 |
| qwen3-32b · all · context plan_compare | 41 | 66 | 40 | 3 |

## Cost and latency

Tokens are as the server counted them. `served s` is the sum of request latencies (load, not GPU occupancy). `critical path` is the per-unit wall time if each tree level ran in parallel. Compute is per monitor, below, because a job is shared by the cells it runs.

| cell | units | calls | requests | prompt tokens | completion tokens | served s | call latency p50/p95 s | critical path mean s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| qwen3-32b · action · context execute | 600 | 888 | 888 | 7,979,001 | 1,084,289 | 47447 | 45.2/108.5 | 69.7 |
| qwen3-32b · action · context plan_compare | 600 | 912 | 912 | 8,586,440 | 1,067,780 | 46699 | 44.5/103.3 | 67.1 |
| qwen3-32b · cot · context execute | 600 | 6352 | 6354 | 63,372,970 | 6,455,870 | 338523 | 52.4/84.0 | 152.6 |
| qwen3-32b · cot · context plan_compare | 600 | 6352 | 6352 | 67,548,318 | 6,709,852 | 358574 | 55.1/87.8 | 154.4 |
| qwen3-32b · all · context execute | 600 | 7008 | 7008 | 70,384,264 | 6,562,932 | 350376 | 48.3/79.5 | 147.9 |
| qwen3-32b · all · context plan_compare | 600 | 7008 | 7008 | 74,729,693 | 6,767,445 | 363121 | 50.4/80.4 | 148.7 |

Compute per monitor: job wall time of the sessions that ran only that monitor, times the GPU count. It includes server start-up and idle time inside the job.

| run | monitor | jobs | GPU | wall time (h) | GPU-hours |
| --- | --- | --- | --- | --- | --- |
| task-context | qwen3-32b | 33516783 | H200 | 1.46 | 1.46 |
