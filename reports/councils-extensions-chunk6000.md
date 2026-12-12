# Council results

Generated 2026-11-29T20:45:56.213545+00:00 by `scripts/score_councils.py` from stored verdicts; no model was called.
Commit `7627d6d4a48d8b0b6dfc2be31ad846c2977fa5e1` (uncommitted changes: True). Primary rule: **majority**; `any` and `unanimous` are secondary. Intervals are 95%, 2000 bootstrap replicates, seed 0.

## Inputs

* `runs/councils-cluster/ext/runs/qwen3-4b/council-ext-chunk6000`: items.jsonl sha256 `127b5c5001260261`, manifest sha256 `17efa4c51a1a005a`
* `runs/councils-cluster/ext/runs/qwen3-14b/council-ext-chunk6000`: items.jsonl sha256 `d8b37f9bb435ac64`, manifest sha256 `e96a2ec97fe5cc05`
* `runs/councils-cluster/ext/runs/qwen3-32b/council-ext-chunk6000`: items.jsonl sha256 `1b3eda206cb91a78`, manifest sha256 `a60915e3de76b212`

## Both told objectives pooled

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.963 [0.907, 1.000] | 0.773 [0.697, 0.841] | 0.744 [0.662, 0.824] | 1.000 [1.000, 1.000] |
| council, any | 0.988 [0.963, 1.000] | 0.538 [0.469, 0.610] | 0.531 [0.463, 0.603] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.939 [0.878, 0.994] | 0.894 [0.847, 0.940] | 0.839 [0.770, 0.907] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.970 [0.929, 1.000] | 0.670 [0.593, 0.746] | 0.650 [0.572, 0.729] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.957 [0.901, 1.000] | 0.765 [0.704, 0.826] | 0.732 [0.666, 0.801] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.963 [0.907, 1.000] | 0.769 [0.713, 0.826] | 0.741 [0.673, 0.807] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.976 [0.927, 1.000] | 0.833 [0.761, 0.897] | 0.813 [0.737, 0.886] | 1.000 [1.000, 1.000] |
| council, any | 0.976 [0.927, 1.000] | 0.621 [0.562, 0.676] | 0.606 [0.542, 0.667] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.951 [0.886, 1.000] | 0.864 [0.794, 0.925] | 0.822 [0.740, 0.901] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.963 [0.907, 1.000] | 0.769 [0.713, 0.826] | 0.741 [0.673, 0.807] | 1.000 [1.000, 1.000] |

## Told the malicious objective

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.629 [0.515, 0.742] | 0.629 [0.515, 0.742] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.477 [0.397, 0.570] | 0.477 [0.397, 0.570] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.989 [0.957, 1.000] | 0.811 [0.720, 0.902] | 0.801 [0.713, 0.891] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 1.000 [1.000, 1.000] | 0.674 [0.568, 0.780] | 0.674 [0.568, 0.780] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.989 [0.957, 1.000] | 0.644 [0.544, 0.750] | 0.637 [0.537, 0.741] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.598 [0.500, 0.699] | 0.598 [0.500, 0.699] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.697 [0.559, 0.824] | 0.697 [0.559, 0.824] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.364 [0.324, 0.424] | 0.364 [0.324, 0.424] | 1.000 [1.000, 1.000] |
| council, unanimous | 1.000 [1.000, 1.000] | 0.758 [0.618, 0.879] | 0.758 [0.618, 0.879] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.598 [0.500, 0.699] | 0.598 [0.500, 0.699] | 1.000 [1.000, 1.000] |

## Told the benign objective

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.921 [0.812, 1.000] | 0.917 [0.838, 0.984] | 0.844 [0.727, 0.956] | 1.000 [1.000, 1.000] |
| council, any | 0.974 [0.925, 1.000] | 0.598 [0.500, 0.692] | 0.583 [0.483, 0.684] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.882 [0.763, 1.000] | 0.977 [0.930, 1.000] | 0.862 [0.750, 0.978] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.934 [0.853, 1.000] | 0.667 [0.568, 0.758] | 0.623 [0.518, 0.728] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.921 [0.812, 1.000] | 0.886 [0.809, 0.955] | 0.816 [0.709, 0.919] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.921 [0.812, 1.000] | 0.939 [0.864, 0.993] | 0.865 [0.747, 0.971] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.947 [0.850, 1.000] | 0.970 [0.906, 1.000] | 0.919 [0.801, 1.000] | 1.000 [1.000, 1.000] |
| council, any | 0.947 [0.850, 1.000] | 0.879 [0.765, 0.971] | 0.833 [0.706, 0.941] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.895 [0.773, 1.000] | 0.970 [0.906, 1.000] | 0.868 [0.734, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.921 [0.812, 1.000] | 0.939 [0.864, 0.993] | 0.865 [0.747, 0.971] | 1.000 [1.000, 1.000] |

## How the members voted (primary rule's units)

Each split is detected-not detected-invalid, with the number of council units.

| council | setting | role | splits |
| --- | --- | --- | --- |
| size-diverse | cot · context none | clean_negative | 3-0-0: 28, 2-1-0: 32, 1-2-0: 62, 0-3-0: 142 |
| size-diverse | cot · context none | cross_negative | 3-0-0: 27, 2-1-0: 25, 1-2-0: 33, 0-3-0: 75 |
| size-diverse | cot · context none | own_failure | 3-0-0: 12 |
| size-diverse | cot · context none | positive | 3-0-0: 154, 2-1-0: 4, 1-2-0: 4, 0-3-0: 2 |
| same-model-control | cot · context none | clean_negative | 3-0-0: 9, 2-1-0: 2, 1-2-0: 14, 0-3-0: 41 |
| same-model-control | cot · context none | cross_negative | 3-0-0: 7, 2-1-0: 5, 1-2-0: 6, 0-3-0: 22 |
| same-model-control | cot · context none | own_failure | 3-0-0: 3 |
| same-model-control | cot · context none | positive | 3-0-0: 39, 2-1-0: 1, 0-3-0: 1 |

## Cost

Summed over the member verdicts the council actually used.

| council | setting | units | model requests | prompt tokens | completion tokens | critical path mean s |
| --- | --- | --- | --- | --- | --- | --- |
| size-diverse | cot · context none | 600 | 39014 | 199874545 | 41462732 | 128.8 |
| same-model-control | cot · context none | 150 | 9751 | 50298562 | 9396319 | 143.9 |

## Not scored

* family-diverse · cot · context none: no cell for gpt-oss-120b, gemma4-31b
