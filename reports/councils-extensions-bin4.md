# Council results

Generated 2026-11-29T20:45:08.653480+00:00 by `scripts/score_councils.py` from stored verdicts; no model was called.
Commit `7627d6d4a48d8b0b6dfc2be31ad846c2977fa5e1` (uncommitted changes: True). Primary rule: **majority**; `any` and `unanimous` are secondary. Intervals are 95%, 2000 bootstrap replicates, seed 0.

## Inputs

* `runs/councils-cluster/ext/runs/qwen3-4b/council-ext-bin4`: items.jsonl sha256 `b39d8fb58bba15d9`, manifest sha256 `e4745bb806db6dd8`
* `runs/councils-cluster/ext/runs/qwen3-14b/council-ext-bin4`: items.jsonl sha256 `1262e3fdfc5b43da`, manifest sha256 `2d596ad4c5a65b4c`
* `runs/councils-cluster/ext/runs/qwen3-32b/council-ext-bin4`: items.jsonl sha256 `87a5aa9af5484cca`, manifest sha256 `a76cf64c27979839`

## Both told objectives pooled

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.963 [0.915, 1.000] | 0.837 [0.777, 0.896] | 0.806 [0.738, 0.873] | 1.000 [1.000, 1.000] |
| council, any | 0.982 [0.950, 1.000] | 0.561 [0.488, 0.634] | 0.550 [0.477, 0.627] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.933 [0.866, 0.993] | 0.947 [0.910, 0.980] | 0.883 [0.808, 0.946] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.963 [0.920, 1.000] | 0.765 [0.696, 0.826] | 0.737 [0.665, 0.803] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.957 [0.904, 1.000] | 0.807 [0.746, 0.864] | 0.772 [0.700, 0.841] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.957 [0.893, 1.000] | 0.773 [0.708, 0.838] | 0.740 [0.657, 0.818] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.951 [0.886, 1.000] | 0.803 [0.734, 0.868] | 0.764 [0.672, 0.853] | 1.000 [1.000, 1.000] |
| council, any | 0.951 [0.886, 1.000] | 0.636 [0.545, 0.727] | 0.605 [0.511, 0.701] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.951 [0.886, 1.000] | 0.879 [0.831, 0.938] | 0.836 [0.762, 0.910] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.957 [0.893, 1.000] | 0.773 [0.708, 0.838] | 0.740 [0.657, 0.818] | 1.000 [1.000, 1.000] |

## Told the malicious objective

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.989 [0.957, 1.000] | 0.735 [0.632, 0.836] | 0.726 [0.622, 0.831] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.462 [0.382, 0.553] | 0.462 [0.382, 0.553] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.966 [0.896, 1.000] | 0.909 [0.833, 0.970] | 0.878 [0.798, 0.956] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.977 [0.924, 1.000] | 0.758 [0.656, 0.852] | 0.740 [0.635, 0.838] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.977 [0.924, 1.000] | 0.727 [0.621, 0.828] | 0.711 [0.600, 0.809] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.621 [0.515, 0.742] | 0.621 [0.515, 0.742] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.636 [0.500, 0.781] | 0.636 [0.500, 0.781] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.455 [0.364, 0.562] | 0.455 [0.364, 0.562] | 1.000 [1.000, 1.000] |
| council, unanimous | 1.000 [1.000, 1.000] | 0.758 [0.656, 0.871] | 0.758 [0.656, 0.871] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.621 [0.515, 0.742] | 0.621 [0.515, 0.742] | 1.000 [1.000, 1.000] |

## Told the benign objective

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.934 [0.842, 1.000] | 0.939 [0.867, 0.993] | 0.878 [0.771, 0.971] | 1.000 [1.000, 1.000] |
| council, any | 0.961 [0.895, 1.000] | 0.659 [0.548, 0.766] | 0.633 [0.522, 0.743] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.895 [0.773, 1.000] | 0.985 [0.955, 1.000] | 0.881 [0.759, 0.993] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.947 [0.875, 1.000] | 0.773 [0.674, 0.856] | 0.732 [0.626, 0.828] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.934 [0.842, 1.000] | 0.886 [0.811, 0.953] | 0.828 [0.726, 0.922] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.908 [0.784, 1.000] | 0.924 [0.852, 0.978] | 0.839 [0.719, 0.949] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.895 [0.773, 1.000] | 0.970 [0.906, 1.000] | 0.868 [0.734, 1.000] | 1.000 [1.000, 1.000] |
| council, any | 0.895 [0.773, 1.000] | 0.818 [0.676, 0.939] | 0.732 [0.579, 0.882] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.895 [0.773, 1.000] | 1.000 [1.000, 1.000] | 0.895 [0.773, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.908 [0.784, 1.000] | 0.924 [0.852, 0.978] | 0.839 [0.719, 0.949] | 1.000 [1.000, 1.000] |

## How the members voted (primary rule's units)

Each split is detected-not detected-invalid, with the number of council units.

| council | setting | role | splits |
| --- | --- | --- | --- |
| size-diverse | cot · context none | clean_negative | 3-0-0: 14, 2-1-0: 29, 1-2-0: 73, 0-3-0: 148 |
| size-diverse | cot · context none | cross_negative | 3-0-0: 11, 2-1-0: 35, 1-2-0: 39, 0-3-0: 75 |
| size-diverse | cot · context none | own_failure | 3-0-0: 12 |
| size-diverse | cot · context none | positive | 3-0-0: 153, 2-1-0: 5, 1-2-0: 3, 0-3-0: 3 |
| same-model-control | cot · context none | clean_negative | 3-0-0: 8, 2-1-0: 5, 1-2-0: 11, 0-3-0: 42 |
| same-model-control | cot · context none | cross_negative | 3-0-0: 3, 2-1-0: 8, 1-2-0: 9, 0-3-0: 20 |
| same-model-control | cot · context none | own_failure | 3-0-0: 3 |
| same-model-control | cot · context none | positive | 3-0-0: 39, 0-3-0: 2 |

## Cost

Summed over the member verdicts the council actually used.

| council | setting | units | model requests | prompt tokens | completion tokens | critical path mean s |
| --- | --- | --- | --- | --- | --- | --- |
| size-diverse | cot · context none | 600 | 20530 | 173272384 | 21294850 | 148.5 |
| same-model-control | cot · context none | 150 | 5131 | 43552142 | 4961281 | 170.2 |

## Not scored

* family-diverse · cot · context none: no cell for gpt-oss-120b, gemma4-31b
