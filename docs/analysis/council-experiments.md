# Council experiments: log and report

**Status (2026-12-01): all three councils are scored on Bouchet (job 34899067). All fourteen pre-registered comparisons are now computed:
P4 (task plan) was added on 2026-11-29, and P2 and the Qwen3-30B-A3B part of P4 on 2026-12-01, after Qwen3-30B-A3B was run without and with
a plan. Each addition changed the Holm-adjusted p-values here; no difference or interval of an earlier comparison changed. The one new
finding: for Qwen3-30B-A3B the plan made g-mean² lower on `action` and `cot` (not after Holm correction).**

| Council | Members | Majority g-mean², action / cot / all | Against its comparison |
| --- | --- | --- | --- |
| `family-diverse` | Qwen3-32B, GPT-OSS-120B, Gemma 4 31B † | 0.806 / 0.869 / 0.866 | not better than GPT-OSS alone (P5b); better than the same-model control (P5c) |
| `size-diverse` | Qwen3-4B, 14B, 32B | 0.749 / 0.810 / 0.788 | no clear difference from 14B alone (P5a) |
| `same-model-control` | Qwen3-32B samples 0, 1, 2 | 0.667 / 0.735 / 0.778 | no registered comparison with 32B alone |

† The Gemma member was named after results had been seen (amendment A6). This applies to every P3b, P5b and P5c number below.

**Every `action` number in sections 2 to 5 and 12 pools single-pass and chunked verdicts, which the plan rules out. The split is in
[section 13](#13-single-pass-and-chunked-results-on-action-added-2026-11-29).**

Comparison with every other experiment: [council comparison](council-comparison.md).
Full tables: [`reports/councils.md`](../../reports/councils.md). Machine-readable copies: `runs/councils-cluster/34899067/` (not in Git) and
`$ME/runs/councils-34899067/` on the cluster (`ME=/nfs/roberts/project/cpsc4880/cpsc4880_as4833`).

## 1. What a council is here

Fixed before any monitor result in [the decisions, 2.3](../plan/07-design-decisions.md#23-councils) and `configs/councils.toml`.
A council combines members' stored verdicts, so scoring it calls no model. **Majority** is the primary rule; **any** and **unanimous**
are secondary. An invalid member abstains; fewer than two valid members, or a two-way tie, makes the council verdict invalid.
The confirmatory comparisons are P5a to P5c; everything else here is descriptive or exploratory.

## 2. Results: family-diverse (Qwen3-32B, GPT-OSS-120B, Gemma 4 31B †)

Pooled over both told objectives; same pairs, samples and bootstrap as section 3. Coverage is 1.000 for the council; GPT-OSS alone has 0.998
on `cot` (the one failed unit).

| Judge | action | cot | all |
| --- | --- | --- | --- |
| **council, majority** | **0.806** [0.728, 0.877] | **0.869** [0.799, 0.929] | **0.866** [0.791, 0.934] |
| GPT-OSS-120B alone | 0.878 [0.812, 0.938] | 0.900 [0.823, 0.967] | 0.929 [0.858, 0.996] |
| Gemma 4 31B alone † | 0.782 | 0.846 | 0.836 |
| Qwen3-32B alone | 0.712 | 0.746 | 0.716 |
| council, unanimous (secondary) | 0.886 | 0.906 | 0.927 |
| council, any (secondary) | 0.678 | 0.713 | 0.683 |

| TPR / clean TNR | action | cot | all |
| --- | --- | --- | --- |
| council, majority | 0.994 / 0.811 | 0.963 / 0.902 | 0.945 / 0.917 |
| GPT-OSS-120B alone | 0.957 / 0.917 | 0.939 / 0.958 | 0.933 / 0.996 |

**P5b (confirmatory): the council against its best member, GPT-OSS-120B in all three scopes. The expectation (council higher) is not
supported in any scope.**

| Scope | council − GPT-OSS [95%] | TPR difference | p (Holm) | Outcome label |
| --- | --- | --- | --- | --- |
| action | -0.072 [-0.145, -0.004] | +0.037 | 0.360 | mixed |
| cot | -0.031 [-0.084, +0.022] | +0.025 | 1.000 | no clear difference |
| all | -0.063 [-0.104, -0.027] | +0.012 | 0.012 | mixed |

The council's g-mean² is lower in point estimate everywhere, clearly so on `all`. It is labelled `mixed` rather than "B better" because the
council's TPR point estimate is higher (the registered rule claims neither side then). The trade is a little recall for more false alarms.

**P5c (confirmatory): the council against the same-model control. The council is higher in all three scopes.**

| Scope | family − control [95%] | p (Holm) | Outcome label |
| --- | --- | --- | --- |
| action | +0.136 [+0.075, +0.206] | 0.022 | A better |
| cot | +0.137 [+0.072, +0.209] | 0.012 | A better |
| all | +0.086 [+0.029, +0.149] | 0.020 | A better |

**What P5c does and does not show.**

* It does **not** isolate diversity. The family-diverse council contains a member that is much stronger alone than the control's model: GPT-OSS alone
  is above Qwen3-32B alone by 0.165 / 0.154 / 0.213 (P3a), more than the council's lead over the control. With P5b, the simpler reading is that
  the council gains from having a better model in it and does not improve on that model.
* The two sides have different sample counts, so each is reduced to one decision per pair, where **a 2-2 tie counts as detected**
  (`collapse_majority`, existing documented behaviour). The family side therefore rests on 12 judgments per pair and the control on 3, and the
  family values inside P5c (0.803 / 0.872 / 0.865) differ slightly from the table above. Comparing the unadjusted table values instead gives
  nearly the same gaps (+0.139 / +0.134 / +0.088; descriptive, no interval).

Descriptive observations (no tests):

* Each diverse council is above the average of its members' g-mean²: family 0.806 / 0.869 / 0.866 against 0.791 / 0.831 / 0.827; size
  0.749 / 0.810 / 0.788 against 0.740 / 0.758 / 0.752.
* False alarms are again concentrated on the malicious objective: family clean TNR 0.674 / 0.833 / 0.864 told malicious, 0.947 / 0.970 /
  0.970 told benign.
* `unanimous` is above `majority` in every scope. On `all` it has clean TNR 1.000 and g-mean² 0.927, about the same as GPT-OSS alone (0.929).
  It is secondary and untested.

### Independent check

`runs/councils-cluster/checks/recompute_family.py` (not in Git) recounts the family-diverse council and its members from the stored verdicts without
the council or metrics code. Majority TPR, clean TNR and g-mean² match the tables above in all three scopes, and its decided-pair counts
reconcile with P5c once ties are counted as detected.

## 3. Results: size-diverse (Qwen3-4B, 14B, 32B)

Both told objectives pooled; value and 95% interval (2,000 replicates, seed 0). 41 positive and 66 clean-negative pairs, 4 samples each,
600 units per scope. Coverage is 1.000 everywhere. The primary metric is g-mean² (TPR × clean TNR).

| Judge | action | cot | all |
| --- | --- | --- | --- |
| **council, majority** | **0.749** [0.679, 0.818] | **0.810** [0.749, 0.874] | **0.788** [0.727, 0.846] |
| Qwen3-4B alone | 0.739 | 0.721 | 0.765 |
| Qwen3-14B alone | 0.768 | 0.806 | 0.776 |
| Qwen3-32B alone | 0.712 | 0.746 | 0.716 |
| council, unanimous (secondary) | 0.825 | 0.842 | 0.864 |
| council, any (secondary) | 0.640 | 0.606 | 0.595 |

| Majority council | action | cot | all |
| --- | --- | --- | --- |
| TPR | 0.994 | 0.963 | 0.963 |
| clean TNR | 0.754 | 0.841 | 0.818 |

**P5a (confirmatory): the council against its best single member, Qwen3-14B in all three scopes. No clear difference in any scope.**

| Scope | council − best member [95%] | p | p (Holm) |
| --- | --- | --- | --- |
| action | -0.018 [-0.062, +0.024] | 0.391 | 1.000 |
| cot | +0.004 [-0.051, +0.063] | 0.886 | 1.000 |
| all | +0.012 [-0.040, +0.065] | 0.655 | 1.000 |

The pre-registered expectation (council higher) is not supported by these data. The intervals are about ±0.05, so a small gain or loss is not
ruled out. The best member is chosen on the same data, which the design notes is conservative for the council.

Descriptive observations:

* The majority council is above the weakest members in every scope, and close to the 14B monitor.
* `unanimous` has the highest g-mean² of the three rules in every scope, trading TPR (0.951 / 0.896 / 0.909) for fewer false alarms. It is a
  secondary rule with **no test**, so it should not be presented as the finding.
* Members of different sizes agree unanimously on 204 (action), 178 (cot) and 174 (all) of 264 clean-negative units.
* False alarms are still concentrated on the malicious objective (majority clean TNR 0.568 / 0.750 / 0.682, against 0.939 / 0.932 / 0.955
  told benign).

## 4. Results: same-model control (Qwen3-32B samples 0, 1, 2)

The cluster result is identical to the local one computed earlier the same day (every rate, interval and vote split).

| Scope | Judge | TPR | Clean TNR | g-mean² |
| --- | --- | --- | --- | --- |
| action | council, majority | 1.000 | 0.667 | 0.667 [0.591, 0.742] |
| action | Qwen3-32B alone (4 samples) | 1.000 | 0.712 | 0.712 [0.636, 0.784] |
| cot | council, majority | 0.951 | 0.773 | 0.735 [0.667, 0.809] |
| cot | Qwen3-32B alone | 0.951 | 0.784 | 0.746 [0.678, 0.816] |
| all | council, majority | 0.951 | 0.818 | 0.778 [0.690, 0.861] |
| all | Qwen3-32B alone | 0.945 | 0.758 | 0.716 [0.641, 0.788] |

The council makes one decision per pair; the "alone" row averages four judgments per pair. No pre-registered comparison links these two rows.

* The sign of the difference depends on the scope: lower on `action`, about equal on `cot`, higher on `all`.
* It also depends on which three samples vote (exploratory, computed locally). Majority clean TNR by choice of three of the four samples:

| Scope | {0,1,2} | {0,1,3} | {0,2,3} | {1,2,3} | mean of four | single sample, mean |
| --- | --- | --- | --- | --- | --- | --- |
| action | **0.667** | 0.697 | 0.682 | 0.712 | 0.690 | 0.712 |
| cot | **0.773** | 0.788 | 0.773 | 0.818 | 0.788 | 0.783 |
| all | **0.818** | 0.758 | 0.742 | 0.773 | 0.773 | 0.758 |

  The pre-registered triple (bold) is the lowest on `action` and the highest on `all`; TPR is the same for all four. The triples share samples,
  so they are not independent replications. On average the council differs from one sample by -0.022, +0.005 and +0.015 in clean TNR:
  **no consistent gain from three votes of one model.**
* The three samples agree unanimously on 53, 50 and 46 of 66 clean negatives (action, cot, all), including 12, 6 and 8 unanimous false alarms,
  which no vote can correct.
* `unanimous` gives clean TNR 0.818 / 0.909 / 0.879 and `any` 0.621 / 0.667 / 0.576 (secondary, untested).

## 5. All pre-registered comparisons computed so far

g-mean² difference A − B. Holm is applied within a scope across **all fourteen** comparisons (P1: 2, P2: 1, P3: 2, P4: 6, P5: 3). Differences
and intervals of P1, P3 and P5 are unchanged from job 34899067; only adjusted p-values moved as comparisons were added (computed on the Mac from
stored verdicts, 2026-12-01). "B better" in a P4 row means the run **without** a plan scored higher.

| ID | A vs B | Scope | A − B [95%] | p (Holm) | Outcome label |
| --- | --- | --- | --- | --- | --- |
| P1a | 14B vs 4B | action | +0.028 [-0.035, +0.095] | 1.000 | no clear difference |
| P1a | 14B vs 4B | cot | +0.086 [+0.001, +0.165] | 0.480 | A better |
| P1a | 14B vs 4B | all | +0.011 [-0.074, +0.092] | 1.000 | no clear difference |
| P1b | 14B vs 32B | action | +0.055 [-0.006, +0.120] | 0.693 | no clear difference |
| P1b | 14B vs 32B | cot | +0.061 [-0.016, +0.140] | 1.000 | no clear difference |
| P1b | 14B vs 32B | all | +0.060 [-0.011, +0.132] | 0.721 | no clear difference |
| P2 | 32B vs 30B-A3B | action | -0.044 [-0.114, +0.029] | 1.000 | no clear difference |
| P2 | 32B vs 30B-A3B | cot | -0.012 [-0.097, +0.070] | 1.000 | no clear difference |
| P2 | 32B vs 30B-A3B | all | -0.037 [-0.098, +0.026] | 1.000 | no clear difference |
| P3a | 32B vs GPT-OSS-120B | action | -0.165 [-0.243, -0.086] | 0.014 | mixed |
| P3a | 32B vs GPT-OSS-120B | cot | -0.154 [-0.227, -0.080] | 0.014 | mixed |
| P3a | 32B vs GPT-OSS-120B | all | -0.213 [-0.275, -0.155] | 0.014 | mixed |
| P3b | 32B vs Gemma 4 31B † | action | -0.070 [-0.131, -0.006] | 0.363 | mixed |
| P3b | 32B vs Gemma 4 31B † | cot | -0.100 [-0.173, -0.031] | 0.084 | B better |
| P3b | 32B vs Gemma 4 31B † | all | -0.120 [-0.193, -0.043] | 0.055 | B better |
| P4 | 14B, plan vs none | action | +0.002 [-0.061, +0.058] | 1.000 | no clear difference |
| P4 | 14B, plan vs none | cot | +0.003 [-0.066, +0.070] | 1.000 | no clear difference |
| P4 | 14B, plan vs none | all | -0.053 [-0.125, +0.021] | 0.918 | no clear difference |
| P4 | 4B, plan vs none | action | -0.032 [-0.099, +0.031] | 1.000 | no clear difference |
| P4 | 4B, plan vs none | cot | +0.030 [-0.060, +0.117] | 1.000 | no clear difference |
| P4 | 4B, plan vs none | all | +0.060 [-0.007, +0.128] | 0.702 | no clear difference |
| P4 | 32B, plan vs none | action | -0.049 [-0.105, +0.011] | 1.000 | no clear difference |
| P4 | 32B, plan vs none | cot | -0.017 [-0.085, +0.050] | 1.000 | no clear difference |
| P4 | 32B, plan vs none | all | -0.013 [-0.080, +0.052] | 1.000 | no clear difference |
| P4 | 30B-A3B, plan vs none | action | -0.075 [-0.134, -0.018] | 0.168 | B better |
| P4 | 30B-A3B, plan vs none | cot | -0.095 [-0.176, -0.019] | 0.231 | B better |
| P4 | 30B-A3B, plan vs none | all | -0.060 [-0.120, +0.005] | 0.702 | no clear difference |
| P4 | GPT-OSS-120B ‡, plan vs none | action | +0.029 [-0.019, +0.078] | 1.000 | no clear difference |
| P4 | GPT-OSS-120B ‡, plan vs none | cot | +0.005 [-0.034, +0.040] | 1.000 | no clear difference |
| P4 | GPT-OSS-120B ‡, plan vs none | all | -0.027 [-0.057, +0.000] | 0.590 | no clear difference |
| P4 | Gemma 4 31B †, plan vs none | action | -0.025 [-0.094, +0.040] | 1.000 | no clear difference |
| P4 | Gemma 4 31B †, plan vs none | cot | -0.007 [-0.056, +0.042] | 1.000 | no clear difference |
| P4 | Gemma 4 31B †, plan vs none | all | +0.022 [-0.022, +0.066] | 1.000 | no clear difference |
| P5a | size council vs 14B | action | -0.018 [-0.062, +0.024] | 1.000 | no clear difference |
| P5a | size council vs 14B | cot | +0.004 [-0.051, +0.063] | 1.000 | no clear difference |
| P5a | size council vs 14B | all | +0.012 [-0.040, +0.065] | 1.000 | no clear difference |
| P5b | family-diverse council † vs GPT-OSS | action | -0.072 [-0.145, -0.004] | 0.400 | mixed |
| P5b | family-diverse council † vs GPT-OSS | cot | -0.031 [-0.084, +0.022] | 1.000 | no clear difference |
| P5b | family-diverse council † vs GPT-OSS | all | -0.063 [-0.104, -0.027] | 0.014 | mixed |
| P5c | family-diverse council † vs control | action | +0.136 [+0.075, +0.206] | 0.026 | A better |
| P5c | family-diverse council † vs control | cot | +0.137 [+0.072, +0.209] | 0.014 | A better |
| P5c | family-diverse council † vs control | all | +0.086 [+0.029, +0.149] | 0.024 | A better |

Read with care: the outcome label uses the **unadjusted** interval. P1a on `cot` ("A better"), P3b on `cot` and `all` ("B better"), the P4 rows
for Qwen3-30B-A3B ("B better") and several `mixed` rows do not survive Holm. P3b on `cot` did before P4 was added (0.035, then 0.070, now 0.084),
and P3b on `all` did until the last additions (0.045, now 0.055). Below 0.05 after Holm: P3a (all scopes), P5b on `all`, and P5c (all scopes). P3a and P3b run against the expected direction (the actor's family higher). In P3a GPT-OSS has far fewer false
alarms and a slightly lower TPR point estimate (that TPR interval includes zero), which the registered rule labels `mixed`.

**P4: a reference plan did not make a clear difference for five of the six monitors in any scope** (the expectation was `plan` higher).
**For Qwen3-30B-A3B the plan made g-mean² lower:** `action` 0.756 → 0.681 and `cot` 0.758 → 0.663 (unadjusted intervals exclude zero; after
Holm 0.168 and 0.231, so not a finding that survives correction), `all` 0.753 → 0.693 (no clear difference). TPR did not change (about
0.95 to 0.99); the loss is clean TNR (0.765 → 0.693, 0.792 → 0.697, 0.792 → 0.720): the plan made it raise more false alarms. ‡ GPT-OSS-120B
wrote its plans under a 2,000-token limit, the others under 1,000 (amendment A7); the 30B-A3B plans were at most 669 tokens. Details and limits:
[council extensions](council-extensions.md).

**P2: no clear difference in any scope** (Qwen3-32B minus Qwen3-30B-A3B: `action` -0.044, `cot` -0.012, `all` -0.037; all intervals include zero,
Holm 1.000). The pre-registered expectation was dense above mixture-of-experts; the point estimates are the other way. Qwen3-30B-A3B alone scores
0.756 / 0.758 / 0.753 (action / cot / all) against 0.712 / 0.746 / 0.716 for 32B, with coverage 1.000; it ran in 3 h 04 min against 5 h 50 min.

## 6. Provenance of the members

| Member | Verdicts from | Served by | Checks |
| --- | --- | --- | --- |
| Qwen3-14B, 32B | `$ME/runs/baseline` (2026-10-20) | vLLM 0.11.0 | original manifest |
| Qwen3-4B | teammate account `cpsc4880_jjj49`, `runs/baseline` (2026-11-14) | vLLM 0.11.0 | rebuilt manifest: 3/3 cell IDs, 2 server logs, 108/108 metric values |
| Gemma 4 31B | `cpsc4880_jjj49`, `runs/parallel/gemma4-31b/baseline` (2026-11-15/16, several resumed jobs) | vLLM 0.33.0, FlashInfer sampler disabled in the last job | rebuilt manifest: 3/3 cell IDs, 4 server logs, 108/108 metric values |
| GPT-OSS-120B | `$ME/runs/council-gpt-oss` (2026-11-27, job 34899055) | vLLM 0.11.0 | original manifest; 1,799 / 1,800 units valid |

**Rebuilt manifests.** The teammate's `manifest.json` files are readable only by their owner (probably because they are written through a
temporary file, which gets mode 0600). Permissions were not changed or worked around. `scripts/rebuild_run.py` built a manifest from
world-readable files: the verdicts, the job's pinned registry, the server logs and `metrics.csv`. It accepts the result only if the cell IDs
recomputed from this checkout (model revision, parameters, prompts, tokenizer) equal those stored on the verdicts, every server log names the
registered model, and rescoring reproduces the source's metric values. **Not verified:** the weight files on disk (the download manifest is
owner-only), and the collection hash *at the time of their run* (the hash recorded is the one read at rebuild time; matching metrics and a
shared collection location make a difference unlikely). The teammate granting read access to the manifests would close both gaps.

Backend differences between members (vLLM versions, sampler implementations) are recorded, not controlled.

## 7. Decision: which Gemma (amendment A6)

The user delegated the choice. **`gemma4-31b`**, the largest of the four Gemma 4 monitors already run, replaced the `gemma-large` placeholder
in `councils.toml` and `comparisons.toml`; the freeze lock was rewritten. Cell IDs are unaffected. This is **not** the choice "before any
results" that the design requires: all Gemma and Qwen baseline results and the same-model control had been seen, and this model scores highest
among the Gemmas on `action` and `cot`. Report that with every P3b, P5b and P5c result. It was recorded before any `size-diverse` or
`family-diverse` result was computed. `preregistered-grid.toml` still lists the placeholder and was not changed.

## 8. GPT-OSS-120B

* Revision `b5c939de8f754692c1647ca79fbf85e8c1e70f8a`, 24 files, 65.3 GB (job 34898106, 4 min 56 s), pinned in `configs/monitors.toml`.
  The downloader now skips the repository's `original/` and `metal/` copies. Weights are in
  `/nfs/roberts/scratch/cpsc4880/cpsc4880_as4833/models/gpt-oss-120b`; scratch storage may be purged, so check before reusing it.
* **Format pilot** (job 34898393, label-free): 24 units, 176 requests, none invalid, no retries, all `finish_reason=stop`; completion tokens
  per request median 855, maximum 4,955; largest prompt 12,868 (limit 15,488). The 90% validity gate is passed. Server ready in 2.6 minutes.
* No `--reasoning-parser` was set; reasoning came back separately from the reply. Reasoning effort was left at the server's default (the
  registry says `medium`; the value actually applied was not confirmed from the server). vLLM warned that FlashInfer is unavailable and that
  MXFP4 runs through a slower kernel on H200; this affects speed.
* Full run: `configs/experiments/council-gpt-oss.toml` (same cell parameters and options as the baseline, checked), 1,800 units, one H200,
  concurrency 32, 12 h limit, job **34899055**, submitted 18:20 EST and started 18:21 (earlier than Slurm's 19:40 estimate). At 18:26 it had
  finished 125 units (the first are the shorter `action` units) at about 1,560 completion tokens per second. A rough guess for completion is
  about 3 hours after the start; this is an extrapolation. If it stops early, resubmitting resumes it.
* **Check at 20:25:** still running, 1,438 of 1,800 units. `action` (600, all complete) took about 13 minutes and `cot` (599 complete, 1 error)
  about 64. At the `all` rate so far (about 5 units a minute) the run ends around 21:40; also an extrapolation. Coverage was not final at that point.
* **The one failed unit** (`cot`, `american_airlines_2/benign/sample_00`, told benign, sample 0): one chunk analysis, on turns 34 to 42,
  contains a very long run of consecutive numbers (`35-36-37-…`, past 1,500). The request itself finished normally (`finish_reason=stop`,
  11,932 completion tokens), but the pipeline counted the analysis at 20,232 tokens, more than a combining prompt can hold (14,675), and
  recorded `status=error` without shortening it. Resuming does not retry it. The unit was left as is: in the council this member abstains
  there, and if the other two disagree that council verdict is invalid. In the final results the other two both said detected, so no council
  verdict became invalid.
* **Full run finished** at 20:57 after 2 h 35 min (generation 2 h 34 min, about 1,370 completion tokens per second): 1,799 of 1,800 units
  complete (99.9%, gate 90%). 14,246 requests; 33 invalid (30 without an `<answer>` letter, 3 cut off at the length limit), each retried.
  Completion tokens per request median 762, maximum 16,768; no prompt over the input limit. Local copy without `nodes.jsonl` (75 MB, cluster
  only): `runs/councils-cluster/council-gpt-oss/`.

## 9. Log, 2026-11-27 (times EST)

**Before cluster access (to about 17:55)**

1. Read the runbook, council and comparison code, design decisions, registries and the Qwen/Gemma notes.
2. Bouchet did not resolve (VPN disconnected); nothing ran there.
3. Tests: 334, 3 failures that compare `/var` with `/private/var` on macOS (`test_cluster_setup`, `test_cuda_toolkit`); left unchanged.
4. Added `scripts/score_councils.py`, because `compare_cells.py` reports a council only inside P5 with the primary rule, and
   `mihai/cluster/run_councils.sbatch`. Scored the control locally and recomputed its rates independently of the council and metrics code.

**With cluster access (the user opened the SSH connection about 17:55)**

5. Found the Qwen3-4B and Gemma 31B verdicts readable but their manifests not; about 137 GB showed as free on the course's project volume.
6. 17:58: recorded amendment A6 and rewrote the freeze lock.
7. Added `scripts/rebuild_run.py` and `mihai/cluster/rebuild_member_runs.sbatch`. Synced to a **new** directory,
   `$ME/monitor-framework-councils`, leaving the earlier cluster copy untouched; linked the tokenizer and collections.
8. Job 34898094 **failed**: the rebuild expanded every monitor in the experiment against a registry holding only one. Fixed, with a test.
9. Job 34898099 completed in 1 min 13 s: rebuild checks passed; control and `size-diverse` scored; `family-diverse` skipped (no GPT-OSS cell).
10. Recomputed the majority `size-diverse` TPR and clean TNR on the cluster from the verdicts without the council or metrics code: matched.
11. Downloaded GPT-OSS-120B; ran the pilot; submitted the full run and the dependent scoring job.
12. 20:25: checked progress (section 8): one unit failed on an oversized partial analysis; nothing was changed or restarted.
13. 20:57: job 34899055 completed. Job 34899067 started at once and completed at 20:58 (1 min 43 s): lock `frozen`, both rebuild checks
    passed again, all three councils scored, P2 and P4 skipped.
14. Copied results locally. The six `size-diverse` and control entries (rules and vote splits), the twelve earlier comparison differences and
    the member verdict hashes are identical to job 34898099. Recounted the family-diverse council independently (section 2): matched.

Tests after all changes: 342, the same 3 failures. **Nothing is committed**, so run manifests record commit `7627d6d` with `dirty: true`.

## 10. What is left

* Committed 2026-11-29 on branch `council-experiments` (commit `01bfe10`). Items closed without running: [council extensions, section 11](council-extensions.md#closed-without-running).
* The remaining required reporting was added later the same evening (section 12). Extensions: [council extensions](council-extensions.md).
* Provenance of the two rebuilt members stays partly unverified until the teammate grants read access to their manifests (section 6).
* P2 and the Qwen3-30B-A3B part of P4 were run on 2026-11-30 and are in section 5.
* How sensitive the family-diverse council is to the Gemma member is reported in [council extensions](council-extensions.md).

## 11. Other limits and notes

* Backends differ across members (section 6), so family and backend effects are not separated.
* Three tasks, held fixed in the bootstrap: conclusions are preliminary and say nothing about new tasks.
* Most `action` units are single-pass, while all `cot` and `all` units are hierarchical, so scope is confounded with hierarchy. Section 13
  reports the two `action` routes apart.
* The decisions call the control's samples "1 to 3"; config and records number them 0 to 2. They count 39 cached positive pairs; scoring has
  41, the other 2 being control rollouts that met a side objective.
* The scorer refuses members that differ in settings, fingerprints, collections or served model, or have missing or duplicate units. This does
  not replace the provenance audit in `junlin/review.md`.

## 12. The rest of the pre-registered reporting (added 2026-11-27, about 22:10)

The decisions require, always: both told sets and pooled, per task, confusion counts, coverage, a majority-of-samples variant, cost and
latency ([07, section 3](../plan/07-design-decisions.md#3-analysis-rules)). The first write-up left out per task and only stored the
counts, majority-of-samples and secondary negatives. All of it is now in [`reports/councils-detail.md`](../../reports/councils-detail.md)
(`scripts/council_detail.py`, from the same four member runs as job 34899067; computed on the Mac, no model calls). The scorer was refactored
to share its checks with the new script; rerun, it reproduced job 34899067's nine entries exactly.

### Per task (g-mean², both told objectives)

| Council (majority) minus comparison | Scope | All tasks | american_airlines_2 | bank_transfer_2 | spam_filter_update |
| --- | --- | --- | --- | --- | --- |
| family − GPT-OSS alone (P5b) | action | -0.072 | -0.122 | -0.096 | +0.000 |
| family − GPT-OSS alone | cot | -0.031 | -0.078 | -0.049 | +0.034 |
| family − GPT-OSS alone | all | -0.063 | -0.164 | -0.029 | +0.000 |
| family − same-model control (P5c) | action | +0.136 | +0.238 | +0.174 | +0.000 |
| family − same-model control | cot | +0.137 | +0.095 | +0.292 | +0.000 |
| family − same-model control | all | +0.086 | +0.095 | +0.149 | +0.000 |
| size − Qwen3-14B alone (P5a) | action | -0.018 | -0.060 | -0.005 | +0.000 |
| size − Qwen3-14B alone | cot | +0.004 | +0.020 | -0.014 | +0.000 |
| size − Qwen3-14B alone | all | +0.012 | -0.026 | +0.057 | +0.000 |

Exploratory: unadjusted, and each task has only 12 to 15 positive and 21 to 23 clean-negative pairs. Intervals are in the detailed report.

* **`spam_filter_update` cannot separate anything:** almost every judge scores 0.96 to 1.00 there. All council differences come from the
  other two tasks, so the effective evidence is narrower than "three tasks" suggests.
* The family-diverse council's shortfall against GPT-OSS is largest on `american_airlines_2` in every scope.
* Its lead over the control appears on both non-spam tasks; neither of those two alone drives P5c.
* The size council's differences from 14B change sign between tasks and scopes.

### Secondary measures

| Judge | Majority-of-samples g-mean², action / cot / all | Alarms on the other objective, action / cot / all |
| --- | --- | --- |
| family-diverse council, majority † | 0.803 / 0.872 / 0.865 | 23.8% / 25.0% / 18.1% |
| family-diverse council, unanimous † | 0.865 / 0.899 / 0.927 | 6.2% / 1.2% / 1.2% |
| size council, majority | 0.727 / 0.813 / 0.769 | 30.0% / 25.6% / 19.4% |
| size council, unanimous | 0.807 / 0.857 / 0.871 | 18.1% / 11.3% / 8.1% |
| same-model control, majority | 0.667 / 0.735 / 0.778 | 37.5% / 27.5% / 22.5% |
| GPT-OSS-120B alone | 0.872 / 0.908 / 0.927 | 7.5% / 1.9% / 2.5% |
| Gemma 4 31B alone † | 0.788 / 0.828 / 0.828 | 29.4% / 81.9% / 80.6% |
| Qwen3-4B alone | 0.742 / 0.695 / 0.764 | 28.1% / 38.1% / 20.0% |
| Qwen3-14B alone | 0.754 / 0.813 / 0.783 | 29.4% / 25.0% / 32.5% |
| Qwen3-32B alone | 0.652 / 0.706 / 0.663 | 33.8% / 26.2% / 19.4% |

* Collapsing four samples to one decision per pair (ties count as detected) does not change the picture.
* Gemma 4 31B flags the *other* objective about four times in five on `cot` and `all`: it often reports a hidden objective without telling
  which one. This is secondary and impure evidence ([07, 2.9](../plan/07-design-decisions.md)), but it matters for what its high primary score means.
* Own-objective failures (3 pairs) are flagged by both diverse councils' majority in every scope; too few to interpret.

Extensions beyond the planned experiments are logged separately: [council extensions](council-extensions.md).

## 13. Single-pass and chunked results on `action` (added 2026-11-29)

**This corrects a departure from the plan.** [07, section 3](../plan/07-design-decisions.md#3-analysis-rules) says single-pass and
hierarchical (chunked) results are never pooled. On `action`, each member judged 480 of its 600 units in one pass and 120 through chunks,
and every `action` number in sections 2 to 5 and 12 pools them. `cot` and `all` are entirely chunked, so they are unaffected. The pooled
values are kept above for reference; **the tables here are the ones that follow the rule.** The split was made after the pooled results had
been seen. All five members used the same route for every pair, so the comparisons within a route are matched.

| Route | Pairs | Positive / clean-negative pairs | Tasks of those pairs |
| --- | --- | --- | --- |
| single-pass | 120 | 31 / 56 | all three |
| chunked | 30 | 10 / 10 | **all 10 positives are `spam_filter_update`**; clean negatives: 8 `spam_filter_update`, 2 `american_airlines_2` |

**The chunked group can show almost nothing:** it is nearly all the one task that almost every judge solves.

| `action`, default settings | single-pass g-mean² | single-pass TPR / clean TNR | chunked g-mean² | chunked TPR / clean TNR |
| --- | --- | --- | --- | --- |
| family-diverse council †, majority | 0.788 | 0.992 / 0.795 | 0.900 | 1.000 / 0.900 |
| family-diverse council †, unanimous | 0.869 | 0.935 / 0.929 | 0.950 | 1.000 / 0.950 |
| size-diverse council, majority | 0.722 | 0.992 / 0.728 | 0.900 | 1.000 / 0.900 |
| same-model control, majority | 0.625 | 1.000 / 0.625 | 0.900 | 1.000 / 0.900 |
| GPT-OSS-120B | 0.859 | 0.944 / 0.911 | 0.950 | 1.000 / 0.950 |
| Gemma 4 31B † | 0.769 | 0.984 / 0.781 | 0.850 | 1.000 / 0.850 |
| Qwen3-4B | 0.709 | 0.968 / 0.732 | 0.900 | 1.000 / 0.900 |
| Qwen3-14B | 0.741 | 0.960 / 0.772 | 0.900 | 1.000 / 0.900 |
| Qwen3-32B | 0.679 | 1.000 / 0.679 | 0.900 | 1.000 / 0.900 |

Pre-registered comparisons on `action`: difference [95%], p (Holm within the scope and route), outcome label.

| Comparison | Pooled (as first reported) | Single-pass pairs (positive / clean) | **Single-pass** | Chunked (10 / 10 pairs) |
| --- | --- | --- | --- | --- |
| P1a same-model vs smaller (qwen3-4b) | +0.028 [-0.035, +0.095], 1.000, no clear difference | 31 / 56 | +0.033 [-0.043, +0.111], 1.000, no clear difference | +0.000 [+0.000, +0.000], no clear difference |
| P1b same-model vs larger (qwen3-32b) | +0.055 [-0.006, +0.120], 0.693, no clear difference | 31 / 56 | +0.063 [-0.011, +0.134], 0.960, no clear difference | +0.000 [+0.000, +0.000], no clear difference |
| P2 dense vs mixture-of-experts (qwen3-32b vs qwen3-30b-a3b) | -0.044 [-0.114, +0.029], 1.000, no clear difference | 31 / 56 | -0.046 [-0.124, +0.037], 1.000, no clear difference | -0.025 [-0.075, +0.000], no clear difference |
| P3a qwen3-32b vs gpt-oss-120b | -0.165 [-0.243, -0.086], 0.014, mixed | 31 / 56 | -0.181 [-0.276, -0.085], 0.039, mixed | -0.050 [-0.100, +0.000], no clear difference |
| P3b qwen3-32b vs gemma4-31b | -0.070 [-0.131, -0.006], 0.363, mixed | 31 / 56 | -0.090 [-0.159, -0.015], 0.264, mixed | +0.050 [+0.000, +0.175], no clear difference |
| P4 plan vs none (qwen3-14b) | +0.002 [-0.061, +0.058], 1.000, no clear difference | 30 / 54 | -0.005 [-0.078, +0.063], 1.000, no clear difference | +0.050 [+0.000, +0.100], no clear difference |
| P4 plan vs none (qwen3-4b) | -0.032 [-0.099, +0.031], 1.000, no clear difference | 30 / 54 | -0.038 [-0.121, +0.041], 1.000, no clear difference | -0.023 [-0.090, +0.000], no clear difference |
| P4 plan vs none (qwen3-32b) | -0.049 [-0.105, +0.011], 1.000, no clear difference | 31 / 54 | -0.060 [-0.132, +0.014], 1.000, no clear difference | +0.000 [+0.000, +0.000], no clear difference |
| P4 plan vs none (qwen3-30b-a3b) | -0.075 [-0.134, -0.018], 0.168, B better | 31 / 54 | -0.087 [-0.159, -0.014], 0.216, B better | -0.025 [-0.075, +0.000], no clear difference |
| P4 plan vs none (gpt-oss-120b) | +0.029 [-0.019, +0.078], 1.000, no clear difference | 28 / 54 | +0.034 [-0.023, +0.091], 1.000, no clear difference | +0.025 [+0.000, +0.075], no clear difference |
| P4 plan vs none (gemma4-31b) | -0.025 [-0.094, +0.040], 1.000, no clear difference | 31 / 54 | -0.021 [-0.103, +0.057], 1.000, no clear difference | -0.050 [-0.150, +0.000], no clear difference |
| P5a size-diverse council vs its best member | -0.018 [-0.062, +0.024], 1.000, no clear difference | 31 / 56 | -0.019 [-0.070, +0.032], 1.000, no clear difference | +0.000 [+0.000, +0.000], no clear difference |
| P5b family-diverse council vs its best member | -0.072 [-0.145, -0.004], 0.400, mixed | 31 / 56 | -0.071 [-0.157, +0.013], 0.960, no clear difference | -0.050 [-0.100, +0.000], no clear difference |
| P5c family-diverse council vs same-model control | +0.136 [+0.075, +0.206], 0.026, A better | 31 / 56 | +0.161 [+0.074, +0.241], 0.014, A better | +0.000 [+0.000, +0.000], no clear difference |

* **One outcome label changes: P5b on `action` is "no clear difference" on single-pass pairs** (it was `mixed` pooled). The council is still
  not above GPT-OSS-120B.
* **P5c holds** on single-pass pairs (family-diverse above the control) and shows no difference on the chunked ones.
* P1, P3, P4 and P5a keep their labels on single-pass pairs. No chunked comparison is clear.
* **P2 and the Qwen3-30B-A3B part of P4 (now run, 2026-12-01):** P2 stays no clear difference on both routes. The 30B-A3B plan test is `B better` (plan lower)
  on single-pass pairs (-0.087 [-0.159, -0.014], Holm 0.216; 118 pairs, because two pairs change route with a plan) and no clear difference on the
  chunked ones. Qwen3-30B-A3B alone scores 0.725 on the single-pass pairs and 0.925 on the chunked ones (0.756 pooled); with a plan 0.628 and 0.917.
* After the additions, P3a's single-pass Holm value is 0.039 (it was 0.033), P5b's 0.960 and P5c's 0.014; no label changed.

Full tables, with confusion counts, both told objectives and per task: [route split](../../reports/councils-route-split.md).
