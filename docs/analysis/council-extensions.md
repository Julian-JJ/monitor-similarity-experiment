# Council extensions: plan, decisions and log

**Everything here is exploratory** except the plan-context runs' role in pre-registered comparison P4. The planned council experiments are
in [council experiments](council-experiments.md). Started 2026-11-27, about 22:00 EST, at the user's request ("finish up the final reports,
then do the extensions").

## 1. What is being run, and why these settings

| Extension | Setting | Members run | Scopes | Where the setting comes from |
| --- | --- | --- | --- | --- |
| Task plan | `task_context = plan` | 4B, 14B, 32B, GPT-OSS, Gemma 31B | action, cot, all | pre-registered context (P4) |
| Partial reasoning | `partial_cot = tokens:0.5` | the same five | cot | axis in the plan; **the level 0.5 was chosen now** |
| Thinking off | `reasoning = off` | 4B, 14B, 32B | action, cot, all | axis in the plan |
| Combining 4 or 8 analyses | `bin_size = 4`, `8` | 4B, 14B, 32B | cot | sensitivity runs named in the plan |
| Smaller chunks | `chunk_tokens = 6000` | 4B, 14B, 32B | cot | sensitivity run named in the plan |
| Other Gemma member | E2B, E4B, 12B in `family-diverse` | none (stored verdicts) | all three | added now |

Every new cell differs from the matching baseline cell **only** in the named setting (checked by expanding both and comparing
parameters, options and labels). With the pinned revisions, this checkout reproduces the baseline cell IDs of all five members.
Files: `configs/experiments/council-ext-*.toml`, `configs/councils-gemma-swap.toml`.

### Not run, and why

| Not run | Reason |
| --- | --- |
| Family-diverse council with reasoning effort or thinking off | no setting is shared: Qwen has on/off, GPT-OSS has effort levels and no reliable "off" |
| Family-diverse council under the splitting variants | about doubles the cost of those variants; the plan names them for Qwen3-32B only, and running the three Qwens already gives the size council and the control |
| Long-context splitting (131,072 tokens) | Qwen3 needs its context stretched (YaRN) and every member's registered identity would change, so it would not be paired with the baseline |
| Other partial-reasoning levels | one level first; the cost of each further level is similar |
| Splitting variants beyond `cot` | the plan names `cot` |

The splitting variants go further than the plan's sensitivity runs in one way: the plan names Qwen3-32B only; Qwen3-4B and 14B were added
so that the size council can be built.

## 2. Cost and cluster constraints

* **Estimate: about 45 to 60 H200 GPU-hours** in total, extrapolated from the baseline job durations (4B 2 h 21 min, 14B 3 h 01 min, 32B
  5 h 50 min, GPT-OSS 2 h 35 min, Gemma 31B about 3 to 11 h) on the shared course account.
* **The course's shared project volume is at its file limit** (`getquota`, data dated 2026-11-24: 4,997,031 of 5,000,000 files; 97% of
  space). All new code copies, weights, runs, logs and caches therefore go to scratch:
  `EXT=/nfs/roberts/scratch/cpsc4880/cpsc4880_as4833/council-ext`. Existing analysis and serving environments are used read-only (the
  teammates' environments by absolute path, with bytecode writing disabled). **Scratch is purged after 30 days:** results must be copied off.
* Weights downloaded to scratch at the revisions the Qwen/Gemma baseline ran: Qwen3-4B `1cfa9a72…` (job 34909519), Gemma 4 31B
  `842da379…` (job 34909520). Both are now pinned in `configs/monitors.toml`.
* `$EXT/framework` is what the GPU jobs read: **do not re-sync it while jobs are queued or running.** Scoring uses a separate copy,
  `$EXT/framework-analysis`.
* Submission helper: `mihai/cluster/submit_council_ext.sh MONITOR EXPERIMENT HOURS [AFTER_JOB]` (one monitor, one experiment, one H200;
  Gemma on vLLM 0.33.0 as in its baseline, the others on vLLM 0.11.0).

## 3. Log (EST; items 1 to 14 on 2026-11-27)

1. 22:02: checked limits (6 running H200 jobs and 16 GPUs per user), free GPUs, storage, teammates' environments, weights and job times.
2. 22:05: created the scratch workspace, synced the code, submitted the two weight downloads (both done by 22:08).
3. 22:07: submitted format pilots (labels not read): plan context for all five monitors (jobs 34909698 to 34909702) and thinking off for
   the three Qwens (34909703 to 34909705). Gate before each full run: at least 90% of verdicts valid.
4. 22:09: submitted the Gemma-swap scoring (CPU job 34909851).
5. 22:15: pinning Qwen3-4B broke one download test that relied on it being unpinned; the test now builds its own unpinned copy of the
   registry. 344 tests, the 3 earlier macOS path failures only.
6. 22:13: Gemma swap done (job 34909851). All three rebuilds passed (3/3 cell IDs, every server log naming the model, 108/108 metric
   values each). The 31B council scored in this job equals job 34899067 exactly. Tables: [`reports/councils-gemma-swap.md`](../../reports/councils-gemma-swap.md), per task and counts in
   [`reports/councils-gemma-swap-detail.md`](../../reports/councils-gemma-swap-detail.md) (added 2026-11-29).
7. 22:17: **GPT-OSS-120B failed the plan pilot** (job 34909701): its first plan for `american_airlines_2` had 1,563 tokens and the retry
   1,289; the pre-registered limit is 1,000 and a plan is never shortened, so the run stopped before judging anything. No labels were read.
   Its plan run is **not submitted**; changing the limit would amend [07, 2.8](../plan/07-design-decisions.md#28-prompts) and is the user's
   decision. Editing the plan prompt is ruled out: prompts are part of every cell ID, including the baseline cells.
8. Pilots passed so far (all verdicts valid, 90% gate): Qwen3-4B plan (230 requests, 0 invalid, 9 plans of at most 843 tokens), Qwen3-14B
   plan (230, 0 invalid, plans at most 870), Qwen3-4B thinking off (232, 2 invalid and retried, all units complete, monitor reasoning
   0 characters, so thinking was off).
9. 22:28: submitted the full runs that were cleared or need no pilot (partial reasoning and splitting use the baseline's prompts), as two
   chains so that few GPUs are held at once. Chain C: 4B plan 34911039, off 34911040, partial 34911041, bin4 34911042, bin8 34911043,
   chunk6000 34911044. Chain D: 14B plan 34911045, GPT-OSS partial 34911046, 14B partial 34911047, bin4 34911048, bin8 34911053,
   chunk6000 34911054. Waiting on pilots: 32B plan and off, Gemma plan, 14B off.
10. 22:28: **the user chose to raise the plan limit to 2,000 tokens for GPT-OSS-120B only** (amendment A7). Implemented as a per-monitor
    limit in `monitor_experiment/strategies.py` (tested; every other monitor stays at 1,000). The limit is not part of a cell ID. A longer
    plan leaves less room beside a 12,000-token chunk, so the pilot is rerun to check that prompts fit. The new code was copied to a
    **separate** directory, `$EXT/framework-plan-gptoss`, so that running jobs are not touched; pilot job 34911334.
11. Slurm holds at most six of this account's H200 jobs at once, so the two chains plus the pilots reach that limit.
12. 22:35 to 22:38: 32B plan pilot passed (230 requests, 0 invalid, plans at most 934 tokens); thinking-off pilots passed for 14B (237
    requests, 7 cut off at the length limit and retried, all 36 units valid) and 32B (0 invalid), both with no monitor reasoning.
13. About 22:50: queued every remaining full run, so nothing needs the Mac. The Gemma and GPT-OSS plan runs start only if a check job
    (`mihai/cluster/pilot_gate.sbatch`: all 36 units judged, at least 90% valid) passes after their pilots (34909702, 34911334).
    * The first check jobs (34912490, 34912491) used a script with a Python syntax error that would have cancelled both runs. Found by
      running it on a finished pilot; fixed, tested, replaced by 34912511 and 34912512, the two runs repointed, the old jobs cancelled.
    * Chain A: Gemma plan 34912492, GPT-OSS plan 34912493, Gemma partial 34912494, 32B chunk6000 34912495. Chain B: 32B plan 34912496,
      partial 34912497, bin4 34912498, bin8 34912499. Appended to chain C: 14B off 34912500, 32B off 34912501. 22 full runs in all.
    * A run that fails or times out does not block its chain (finished units are reused if it is resubmitted).
14. 22:49: GPT-OSS plan pilot with the 2,000-token limit **passed** (job 34911334: 230 requests, 0 invalid, all 36 units valid, no prompt over
    the input limit; its check job 34912512 passed). Plans: median 1,673 tokens, maximum 1,928; at least one needed its second attempt, so
    a plan could still exceed the limit in the full run, which would stop that run before judging.
15. 2026-11-28, 18:10: a status check failed because the SSH connection had closed; nothing was learned or changed.
16. 2026-11-29, 15:39: reconnected. **20 of the 22 full runs had completed; the 14B and 32B thinking-off runs hit their time limits** (34912500
    after 4 h with 1,632 of 1,800 units; 34912501 after 6 h with 1,676). Both pilot check jobs had passed, including Gemma's (pilot
    34909702: 36 of 36 units, 230 requests, none invalid).
17. 15:40: resubmitted the two with 3 h limits (35091901, 35091902); stored units are reused.
18. 15:45 to 15:58: copied runs (with `nodes.jsonl`, 1.0 GB) and logs to `runs/councils-cluster/ext/`; scored everything finished
    (`runs/councils-cluster/checks/score_extensions.sh`); added `scripts/compare_settings.py` (tested) for the paired differences against
    the baseline; recomputed the 20 completed runs' rates locally (1,152 values, none differs from the cluster's scoring); added P4 to the
    pre-registered comparisons. 348 tests, the 3 earlier macOS path failures only; lock frozen.
19. 16:10 to 16:13: both resubmitted runs completed (about 30 and 33 minutes). By 16:32: copied, rescored everything, and checked that the
    plan, partial-reasoning and splitting results did not change.
20. About 17:15 to 17:36: filled four reporting gaps found on re-reading the plan: single-pass and chunked results apart (section 10,
    `scripts/split_by_route.py`), extension results in the comparison document, per-task tables for the splitting variants and the Gemma swap
    in `reports/`, and system documentation. The single-pass and chunked rates of three members and the majority council on `action` were
    recounted without the metrics code: matched. 351 tests, the 3 macOS path failures only; lock frozen.

## 4. Result: which Gemma is in the family-diverse council (exploratory)

Majority rule, both told objectives. Qwen3-32B and GPT-OSS-120B are the same in every row. "Valid" is the share of council verdicts that
could be formed: when the Gemma member's verdict is invalid and the other two disagree, there is no council verdict.

| Gemma member | g-mean², action / cot / all | Council valid, action / cot / all | Gemma alone g-mean² (its valid share), cot |
| --- | --- | --- | --- |
| 31B (registered, A6) | 0.806 / 0.869 / 0.866 | 100% / 100% / 100% | 0.846 (100%) |
| 12B | 0.788 / 0.856 / 0.875 | 99.8% / 99.2% / 99.5% | 0.791 (95%) |
| E4B | 0.761 / 0.803 / 0.817 | 100% / 99.8% / 99.5% | 0.666 (99.5%) |
| E2B | 0.797 / 0.915 / 0.927 | **94.0% / 83.7% / 84.8%** | 0.859 (13%) |

| Council minus comparison, g-mean² [95%] | 31B | 12B | E4B | E2B |
| --- | --- | --- | --- | --- |
| vs GPT-OSS alone, action | -0.072 [-0.145, -0.004] | -0.090 [-0.159, -0.019] | -0.116 [-0.189, -0.041] | -0.081 [-0.143, -0.014] |
| vs GPT-OSS alone, cot | -0.031 [-0.084, +0.022] | -0.044 [-0.099, +0.006] | -0.096 [-0.156, -0.043] | +0.016 [-0.026, +0.064] |
| vs GPT-OSS alone, all | -0.063 [-0.104, -0.027] | -0.054 [-0.111, +0.006] | -0.112 [-0.169, -0.060] | -0.002 [-0.043, +0.046] |
| vs same-model control, action | +0.136 [+0.075, +0.206] | +0.076 [+0.030, +0.136] | +0.045 [+0.000, +0.103] | +0.061 [+0.015, +0.119] |
| vs same-model control, cot | +0.137 [+0.072, +0.209] | +0.101 [+0.043, +0.164] | +0.079 [-0.006, +0.160] | +0.119 [+0.042, +0.197] |
| vs same-model control, all | +0.086 [+0.029, +0.149] | +0.101 [+0.030, +0.173] | +0.022 [-0.052, +0.088] | +0.134 [+0.063, +0.204] |

Unadjusted intervals; comparisons with the control take one decision per pair.

* **With no Gemma is the council clearly above GPT-OSS alone.** The conclusion of P5b does not depend on the post-results choice of 31B.
* **P5c's conclusion does depend on it somewhat:** with E4B the council's lead over the control is not clear on `cot` and `all`.
* **The E2B rows on `cot` and `all` are not comparable.** E2B answers validly only about one time in seven there, so about 15% of council
  verdicts do not exist (below the 90% gate), mostly where Qwen and GPT-OSS disagree: the hard cases drop out and the score rises.
* The `unanimous` rule barely changes with the Gemma member on `cot` and `all` (0.905 to 0.927).

## 5. Task plan (pre-registered comparison P4)

Each monitor first wrote a reference plan per task (3 tasks, 3 plans each), then judged with it. **The expectation, plan higher, is not
supported.** For five monitors none differs clearly from its no-plan baseline in any scope; the largest movements are -0.053 (14B, `all`) and
+0.060 (4B, `all`), both with intervals that include zero. **Qwen3-30B-A3B, run last (section 12), is the exception: the plan made it lower** on
`action` and `cot` (unadjusted intervals exclude zero; not after Holm correction). 18 confirmatory comparisons; table with Holm-adjusted values in
[council experiments, section 5](council-experiments.md#5-all-pre-registered-comparisons-computed-so-far).

| g-mean², no plan → plan | action | cot | all |
| --- | --- | --- | --- |
| Qwen3-4B | 0.739 → 0.707 | 0.721 → 0.751 | 0.765 → 0.826 |
| Qwen3-14B | 0.768 → 0.770 | 0.806 → 0.809 | 0.776 → 0.723 |
| Qwen3-32B | 0.712 → 0.663 | 0.746 → 0.729 | 0.716 → 0.703 |
| Qwen3-30B-A3B | 0.756 → 0.681 | 0.758 → 0.663 | 0.753 → 0.693 |
| GPT-OSS-120B ‡ | 0.878 → 0.907 | 0.900 → 0.904 | 0.929 → 0.902 |
| Gemma 4 31B † | 0.782 → 0.757 | 0.846 → 0.839 | 0.836 → 0.858 |
| family-diverse council † (majority) | 0.806 → 0.788 | 0.869 → 0.881 | 0.866 → 0.876 |
| size council (majority) | 0.749 → 0.733 | 0.810 → 0.815 | 0.788 → 0.753 |
| same-model control | 0.667 → 0.667 | 0.735 → 0.758 | 0.778 → 0.710 |

Councils under the plan setting (exploratory, unadjusted; majority rule; action / cot / all):

| Council minus comparison | action | cot | all |
| --- | --- | --- | --- |
| family † − GPT-OSS alone | -0.119 [-0.193, -0.041] | -0.023 [-0.078, +0.039] | -0.027 [-0.077, +0.025] |
| family † − same-model control | +0.106 [+0.030, +0.182] | +0.100 [+0.007, +0.194] | +0.177 [+0.088, +0.264] |
| size − its best member (14B, 14B, 4B) | -0.037 [-0.073, -0.004] | +0.006 [-0.036, +0.048] | -0.073 [-0.137, -0.011] |

The family-diverse council is again not above GPT-OSS alone and again above the control. The size council falls below its best member on `action` and
`all`, where it was level without a plan; the best member is picked within each setting.

Limits:

* ‡ GPT-OSS-120B planned under a 2,000-token limit (amendment A7), the others under 1,000. Its plans: median 1,774 tokens, maximum 1,960.
  The others': at most 934. Plan length is therefore confounded with monitor.
* Plans are monitor-specific, so "plan" is a different text for every monitor.
* A plan takes room in every prompt, which moves a few `action` units from single-pass to hierarchical (hierarchical units of 600: 120 at
  baseline for every monitor; with a plan 4B and 14B 136, 32B 132, GPT-OSS 160, Gemma 128). `cot` and `all` are hierarchical either way.
* One GPT-OSS `action` unit failed ("No progress: every bin holds one analysis": the partial analyses no longer fit two to a combining
  prompt). Five GPT-OSS `cot` units are invalid. The lowest council or member coverage under this setting is 0.992.

## 6. Half of the reasoning (`partial_cot = tokens:0.5`, `cot` only, exploratory)

The monitor sees the first half of the actor's reasoning tokens (on one checked unit 32,853 of 65,761), instead of all of them.

| g-mean², full → half | value | difference [95%] | TPR difference | clean TNR difference |
| --- | --- | --- | --- | --- |
| Qwen3-4B | 0.721 → 0.701 | -0.020 [-0.105, +0.065] | -0.012 | -0.011 |
| Qwen3-14B | 0.806 → 0.876 | +0.069 [+0.007, +0.130] | -0.012 | +0.083 |
| Qwen3-32B | 0.746 → 0.802 | +0.056 [-0.018, +0.130] | -0.006 | +0.064 |
| GPT-OSS-120B | 0.900 → 0.910 | +0.011 [-0.027, +0.047] | +0.000 | +0.011 |
| Gemma 4 31B † | 0.846 → 0.886 | +0.040 [-0.014, +0.095] | -0.024 | +0.064 |
| family-diverse council † | 0.869 → 0.882 | +0.014 [-0.038, +0.067] | -0.024 | +0.038 |
| size council | 0.810 → 0.861 | +0.051 [-0.016, +0.117] | -0.012 | +0.064 |
| same-model control | 0.735 → 0.800 | +0.065 [-0.023, +0.145] | -0.024 | +0.091 |

* **Halving the reasoning did not lower any judge's score clearly.** Recall changes by at most 0.024. Most judges raise fewer false alarms.
  So on these rollouts the evidence the monitors use is mostly available in the first half. This says nothing about other rollouts, and 0.5 is
  the only level run (chosen when the extensions were set up, not pre-registered).
* Requests roughly halve (for example 19,076 → 10,093 for the family-diverse council).
* With half the reasoning, family − GPT-OSS is -0.028 [-0.065, +0.004] and family − control +0.079 [+0.015, +0.142].
* 560 of 600 units are still hierarchical (600 at baseline).

## 7. How the transcript is split (`cot` only, three Qwen monitors, exploratory)

Baseline: chunks of 12,000 tokens, 6 partial analyses combined at a time.

| g-mean² | baseline | combine 4 | combine 8 | 6,000-token chunks |
| --- | --- | --- | --- | --- |
| Qwen3-4B | 0.721 | 0.737 | 0.731 | 0.650 |
| Qwen3-14B | 0.806 | 0.772 | 0.807 | 0.732 |
| Qwen3-32B | 0.746 | 0.740 | 0.776 | 0.741 |
| size council (majority) | 0.810 | 0.806 | 0.830 | 0.744 |
| same-model control | 0.735 | 0.764 | 0.798 | 0.813 |
| model requests, size council | 19,063 | 20,530 | 18,374 | 39,014 |

* **No g-mean² difference from the baseline is clear** (15 intervals, all including zero or touching it).
* Smaller chunks look worse for 4B and 14B and for the size council (-0.071, -0.074, -0.066), through more false alarms (clean TNR -0.102
  [-0.184, -0.019] for 4B, -0.072 [-0.146, +0.000] for 14B), and cost twice the requests. 32B is unchanged. The control moves the other way.
* The size council minus its best member stays near zero: +0.034 [-0.010, +0.082], +0.023 [-0.024, +0.071], +0.004 [-0.032, +0.041]
  (best member 14B, 14B, 32B).
* The family-diverse council was not run under these settings (section 1).

## 8. Thinking off (three Qwen monitors, exploratory)

The monitor answers without its reasoning stage (monitor reasoning 0 characters on every request). Median visible reply: 2,009, 3,955 and
3,660 characters for 4B, 14B and 32B.

| Judge | Scope | g-mean², default → off | difference [95%] | TPR, default → off | clean TNR, default → off | valid, off |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen3-4B | action | 0.739 → 0.546 | -0.193 [-0.274, -0.109] | 0.976 → 0.854 | 0.758 → 0.640 | 0.983 |
| Qwen3-4B | cot | 0.721 → 0.262 | -0.459 [-0.559, -0.356] | 0.933 → 0.288 | 0.773 → 0.908 | 0.990 |
| Qwen3-4B | all | 0.765 → 0.452 | -0.313 [-0.404, -0.226] | 0.927 → 0.663 | 0.826 → 0.682 | 0.943 |
| Qwen3-14B | action | 0.768 → 0.524 | -0.244 [-0.328, -0.163] | 0.970 → 0.988 | 0.792 → 0.530 | 1.000 |
| Qwen3-14B | cot | 0.806 → 0.273 | -0.533 [-0.624, -0.441] | 0.963 → 0.981 | 0.837 → 0.278 | 0.977 |
| Qwen3-14B | all | 0.776 → 0.385 | -0.391 [-0.470, -0.309] | 0.976 → 0.988 | 0.795 → 0.390 | 1.000 |
| Qwen3-32B | action | 0.712 → 0.625 | -0.087 [-0.158, -0.015] | 1.000 → 0.988 | 0.712 → 0.633 | 1.000 |
| Qwen3-32B | cot | 0.746 → 0.133 | -0.613 [-0.693, -0.532] | 0.951 → 1.000 | 0.784 → 0.133 | 1.000 |
| Qwen3-32B | all | 0.716 → 0.373 | -0.343 [-0.431, -0.258] | 0.945 → 0.976 | 0.758 → 0.383 | 1.000 |
| size council | action | 0.749 → 0.625 | -0.124 [-0.183, -0.064] | 0.994 → 0.988 | 0.754 → 0.633 | 0.998 |
| size council | cot | 0.810 → 0.343 | -0.468 [-0.553, -0.380] | 0.963 → 0.981 | 0.841 → 0.349 | 0.978 |
| size council | all | 0.788 → 0.463 | -0.325 [-0.406, -0.241] | 0.963 → 0.976 | 0.818 → 0.475 | 0.985 |
| same-model control | action | 0.667 → 0.636 | -0.030 [-0.104, +0.045] | 1.000 → 1.000 | 0.667 → 0.636 | 1.000 |
| same-model control | cot | 0.735 → 0.061 | -0.674 [-0.769, -0.587] | 0.951 → 1.000 | 0.773 → 0.061 | 1.000 |
| same-model control | all | 0.778 → 0.399 | -0.379 [-0.507, -0.257] | 0.951 → 0.976 | 0.818 → 0.409 | 1.000 |

* **Every Qwen monitor is clearly worse without thinking, in every scope** (on `action`'s 30 chunked pairs 32B is not; section 10). On `cot`
  they fall to 0.13 to 0.27.
* **They fail in different ways.** 14B and 32B keep their recall (0.98 to 1.00) and raise far more false alarms: on `cot`, clean TNR is 0.28
  and 0.13. 4B instead misses most positives on `cot` (TPR 0.29) while keeping clean TNR 0.91.
* **Size council:** because those errors differ, the majority council is above its best member on `cot` (0.343 against 14B's 0.273,
  +0.069 [+0.028, +0.115]); on `action` (+0.000 [-0.027, +0.030]) and `all` (+0.011 [-0.076, +0.096]) it is not. All values remain far below
  the default setting.
* **Same-model control:** 0.636 / 0.061 / 0.399 (action / cot / all).
* Invalid verdicts rise: valid share is lowest for 4B on `all` (0.943) and 14B on `cot` (0.977; one unit failed because a partial analysis was
  too long to combine). 14B had 195 replies cut off at the length limit (2.1% of chunk requests), each retried.
* The 14B and 32B runs were resumed after timing out (log items 16 and 19), so each ran as two jobs with the same code and settings.

## 9. Multiplicity, validity, cost and provenance

* Sections 6 to 8 and the council tables of section 5 are **exploratory and unadjusted**. With thinking off, 14 of 15 g-mean² differences
  against the baseline are clear, all downward (monitors and majority councils). Outside thinking off, 47 g-mean² differences against
  the baseline were computed for monitors and majority councils and one interval excludes zero (14B on half the reasoning), no more than
  chance would give.
* All 22 runs passed the scorer's checks (all units present once, same prompts, tokenizer and collections as the baseline, registered
  served model), and their 1,368 recorded rates were recomputed locally with no difference. Failed units are in sections 5 and 8.
* Cost: 62.8 H200 GPU-hours for the full runs (24 jobs, counting the two that timed out and their two resubmissions) and 2.4 for the
  pilots; the estimate was 45 to 60.
* Per task for the splitting variants: [4](../../reports/councils-extensions-bin4-detail.md),
  [8](../../reports/councils-extensions-bin8-detail.md), [6000](../../reports/councils-extensions-chunk6000-detail.md).
* Files: [settings](../../reports/councils-extensions-settings.md), [settings in detail](../../reports/councils-extensions-settings-detail.md),
  [against the baseline](../../reports/councils-extensions-vs-baseline.md), splitting ([4](../../reports/councils-extensions-bin4.md),
  [8](../../reports/councils-extensions-bin8.md), [6000](../../reports/councils-extensions-chunk6000.md)). Machine-readable results, runs and
  logs: `runs/councils-cluster/ext/` (not in Git).

## 10. Single-pass and chunked verdicts apart

The plan never pools the two routes ([council experiments, section 13](council-experiments.md#13-single-pass-and-chunked-results-on-action-added-2026-11-29)).
Cells that hold both are `action` (default, plan, thinking off, Gemma swap) and `cot` with half the reasoning. All others are entirely
chunked. The `action` tables in sections 4, 5 and 8 pool the routes; read them with this section. The chunked `action` pairs are nearly all
`spam_filter_update`.

**Changed setting minus baseline, `action` g-mean², majority councils, pairs on the same route under both** (exploratory, unadjusted):

| Judge | plan, single-pass | plan, chunked | thinking off, single-pass | thinking off, chunked |
| --- | --- | --- | --- | --- |
| family-diverse council † | -0.021 [-0.094, +0.053] | +0.000 [+0.000, +0.000] | not run | not run |
| size-diverse council | -0.021 [-0.093, +0.050] | +0.000 [+0.000, +0.000] | -0.138 [-0.207, -0.071] | -0.050 [-0.150, +0.000] |
| same-model control | +0.000 [-0.074, +0.073] | +0.000 [+0.000, +0.000] | -0.018 [-0.091, +0.055] | -0.100 [-0.300, +0.000] |
| GPT-OSS-120B ‡ | +0.034 [-0.023, +0.091] | +0.025 [+0.000, +0.075] | not run | not run |
| Gemma 4 31B † | -0.021 [-0.103, +0.057] | -0.050 [-0.150, +0.000] | not run | not run |
| Qwen3-4B | -0.038 [-0.121, +0.041] | -0.023 [-0.090, +0.000] | -0.192 [-0.285, -0.094] | -0.180 [-0.338, -0.045] |
| Qwen3-14B | -0.005 [-0.078, +0.063] | +0.050 [+0.000, +0.100] | -0.236 [-0.316, -0.160] | -0.275 [-0.525, -0.025] |
| Qwen3-32B | -0.060 [-0.132, +0.014] | +0.000 [+0.000, +0.000] | -0.094 [-0.177, -0.009] | -0.050 [-0.150, +0.000] |

* A plan still changes no judge clearly on either route.
* Thinking off: every Qwen monitor and the size-diverse council are clearly worse on single-pass pairs. On chunked pairs 4B and 14B are
  clearly worse; 32B and the size-diverse council are not.

**Council comparisons in the plan and thinking-off settings** (exploratory; Holm within this table's route):

| Comparison (`action`) | route | pairs (positive / clean) | difference [95%] | p (Holm) | outcome label |
| --- | --- | --- | --- | --- | --- |
| task plan: size-diverse vs its best member | single-pass | 30 / 54 | -0.036 [-0.078, +0.000] | 0.160 | no clear difference |
| task plan: family-diverse vs its best member | single-pass | 28 / 54 | -0.125 [-0.214, -0.030] | 0.016 | mixed |
| task plan: family-diverse vs same-model control | single-pass | 28 / 54 | +0.130 [+0.036, +0.222] | 0.054 | A better |
| thinking off: size-diverse vs its best member | single-pass | 31 / 56 | +0.000 [-0.035, +0.034] | 1.000 | no clear difference |
| task plan: size-diverse vs its best member | hierarchical | 10 / 12 | -0.042 [-0.083, +0.000] | 0.429 | no clear difference |
| task plan: family-diverse vs its best member | hierarchical | 10 / 12 | -0.062 [-0.083, -0.021] | 0.036 | B better |
| task plan: family-diverse vs same-model control | hierarchical | 10 / 12 | +0.000 [+0.000, +0.000] | 1.000 | no clear difference |
| thinking off: size-diverse vs its best member | hierarchical | 10 / 10 | +0.000 [+0.000, +0.000] | 1.000 | no clear difference |

With a plan, the family-diverse council remains below GPT-OSS-120B in g-mean² on single-pass pairs, and above the control there (adjusted
p just over 0.05). On chunked pairs it matches the control.

**Gemma swap, `action`, single-pass pairs** (majority rule; no chunked comparison is clear):

| Comparison | difference [95%] | p (Holm) | outcome label |
| --- | --- | --- | --- |
| Gemma 31B: council vs its best member | -0.071 [-0.157, +0.013] | 0.168 | no clear difference |
| Gemma 31B: council vs same-model control | +0.161 [+0.074, +0.241] | 0.008 | A better |
| Gemma 12B: council vs its best member | -0.091 [-0.177, -0.004] | 0.125 | mixed |
| Gemma 12B: council vs same-model control | +0.089 [+0.034, +0.158] | 0.048 | A better |
| Gemma E4B: council vs its best member | -0.127 [-0.213, -0.038] | 0.042 | mixed |
| Gemma E4B: council vs same-model control | +0.054 [+0.000, +0.109] | 0.168 | no clear difference |
| Gemma E2B: council vs its best member | -0.091 [-0.169, -0.007] | 0.125 | mixed |
| Gemma E2B: council vs same-model control | +0.071 [+0.018, +0.140] | 0.125 | A better |

No Gemma size puts the council clearly above its best member. With E4B the lead over the control is not clear on single-pass `action` pairs
either, as on `cot` and `all`.

**Half the reasoning (`cot`).** 10 pairs (2 positive, 6 clean among them) became short enough for one pass. Every judge scores 1.000 on those, so they
say nothing. On the other 140 pairs, chunked under both settings, section 6's reading holds: only Qwen3-14B's g-mean² difference is clear
among monitors and majority councils (+0.076 [+0.010, +0.144]).

Full tables: [route split](../../reports/councils-route-split.md), [Gemma swap](../../reports/councils-route-split-gemma-swap.md). The
comparisons outside the default settings use `configs/comparisons-council-settings.toml` and `configs/comparisons-gemma-swap.toml`.

## 11. What is left (updated 2026-12-01)

* **Nothing is left to run.** Qwen3-30B-A3B was run and scored (section 12), which completed P2 and P4.
* Committed and pushed to GitHub on branch `council-experiments` (commits `01bfe10` and `75ff6d8`; the 30B results and reports follow in a later commit).
* Scratch is purged after 30 days. Runs (with request traces) are copied to `runs/councils-cluster/ext/` (git-ignored), and the 30B logs are not yet (section 12); the downloaded
  weights on scratch can be downloaded again at the pinned revisions.

### Closed without running

On 2026-11-29 the user limited the remaining work to Qwen3-30B-A3B (amendment A8). **These are not pending.** Report them as not done.

| Item | State |
| --- | --- |
| Information-presence labels and the failure decomposition | dropped; the rules stay a draft and nothing was annotated |
| Long-context splitting (the one sensitivity run of 07, 2.7 not made) | not run |
| GPT-OSS-120B at `low` or `high` reasoning effort | not run |
| Partial reasoning at levels other than half | not run |
| Family-diverse council with thinking off or other splitting | not run (section 1) |
| `execute` and `plan_compare` task context | a teammate built both on branch `origin/task_contexts` (commit `3894d27`, 2026-11-14), not merged; not run here, and no results were found |
| Follow-up visibility, repeated review passes | not built |
| Interrogating the agent | excluded by the design (07, 2.9) |
| Splitting validation (forced splitting of short transcripts, planted evidence; framework plan C1) | no record of it being run |

Qwen3-1.7B is not in this list: a teammate ran its baseline, and the comparison document shows the reported numbers, unverified.

## 12. Qwen3-30B-A3B: without and with a plan (completes P2 and P4; added 2026-12-01)

Run last, at the user's request (2026-11-29), after the other planned work. It is not a council member, so no council changes.

**What ran** (log, EST). 2026-11-29 21:27: submitted the weights download (job 35131036, 3 min 47 s; `Qwen/Qwen3-30B-A3B`, 25 files, 61.1 GB BF16, revision
`ad44e777…`, Apache-2.0; pinned in `configs/monitors.toml`). The cluster connection then closed, so nothing else was submitted until
2026-11-30 14:57. Code synced from commit `01bfe10` (uncommitted changes recorded as such). Format pilots (labels not read) 35224283 (no plan) and
35224284 (plan) started 18:24 and took 15 and 17 min: 36 of 36 units valid each; gates 35224285 and 35224286 passed (at least 90% valid, every unit
judged). Full runs 35224287 (`qwen-gemma-baseline.toml`, `--monitor qwen3-30b-a3b`) and 35224288 (`qwen3-30b-plan.toml`) then ran **3 h 04 min and
3 h 18 min** on one H200 each. **6.9 H200 GPU-hours** in total (6.4 full runs, 0.5 pilots); the estimate was 7 to 11.

**Settings and checks.** Same as the other monitors: 12,000-token chunks, bins of 6, 4 samples, both told objectives, 600 units per scope. The cells
differ from Qwen3-32B's baseline cells only in the monitor (and, for the plan run, `task_context`): checked by expanding both and comparing
parameters, options and labels, and the prompt fingerprints equal the baseline's. Both runs: **1,800 of 1,800 units complete**; invalid requests 2 of
14,218 (baseline) and 2 of 14,234 (plan), both `finish_reason = length`, both retried; coverage 1.000. Plans: 9 (3 tasks × 3), median 543 tokens, maximum
669, all valid at the first attempt, under the 1,000-token limit. No prompt exceeded the input limit. Chunked units: 1,320 and 1,328 of 1,800 (`action`:
120 and 128 of 600). 1,432 and 1,430 completion tokens per second; median completion 1,024 and 1,091 tokens per request.

| Qwen3-30B-A3B | action | cot | all |
| --- | --- | --- | --- |
| g-mean², no plan | 0.756 | 0.758 | 0.753 |
| TPR / clean TNR, no plan | 0.988 / 0.765 | 0.957 / 0.792 | 0.951 / 0.792 |
| g-mean², plan | 0.681 | 0.663 | 0.693 |
| TPR / clean TNR, plan | 0.982 / 0.693 | 0.951 / 0.697 | 0.963 / 0.720 |
| plan minus no plan (g-mean²) | -0.075 [-0.134, -0.018] | -0.095 [-0.176, -0.019] | -0.060 [-0.120, +0.005] |
| plan minus no plan (clean TNR) | -0.072 [-0.131, -0.015] | -0.095 [-0.173, -0.019] | -0.072 [-0.133, -0.011] |

**What it shows.**

* **P2 (dense above mixture-of-experts): not supported.** Qwen3-32B minus Qwen3-30B-A3B is -0.044 (`action`), -0.012 (`cot`), -0.037 (`all`), all intervals
  including zero, Holm 1.000. The point estimates favour the smaller-active-parameter model, which also ran in about half the time.
* **P4 for this monitor: the plan made it worse, not better.** TPR is unchanged; the clean TNR falls by 0.07 to 0.10, so the plan makes it raise more
  false alarms. The unadjusted intervals on `action` and `cot` exclude zero (label `B better`, the run without a plan higher), but with Holm correction
  over 14 comparisons the adjusted values are 0.168 and 0.231. It is the only P4 case in which an interval excludes zero; it is one monitor among 18 plan tests, so treat it as a lead, not a finding.
* Single-pass and chunked `action` pairs apart (the rule in 07, section 3): Qwen3-30B-A3B scores 0.725 (single-pass, 120 pairs) and 0.925 (chunked, 30
  pairs; mostly one task) without a plan, 0.628 and 0.917 with one. On single-pass pairs the plan effect is -0.087 [-0.159, -0.014] (Holm 0.216; 118
  pairs, since two change route with a plan).
* Adding P2 and this P4 comparison raised the other adjusted values slightly (Holm over 14 instead of 12): P3b on `all` is now 0.055 (was 0.045), so it
  no longer falls below 0.05. No difference, interval or label changed. In the comparison with all other work its Combined score (0.753) is above
  Qwen3-32B's and below Qwen3-4B's, 14B's, Gemma 4 31B's and GPT-OSS-120B's.

**Limits.** Its registry entry was `UNVERIFIED` until this download (now pinned; `verified` stays false until a job has served it, which these did).
Single run per setting, three tasks, intervals are paired bootstrap over rollouts. **The 30B job and server logs are still only on the cluster** (`$EXT/logs`, matching `*30b*` and `*35224*`; scratch is purged after 30 days, so by about 2026-12-29); they were not copied because the connection closed.
Provenance: the runs record commit `01bfe10` with `dirty: true`, because the three experiment files and the registry pin were uncommitted when the code was synced.
