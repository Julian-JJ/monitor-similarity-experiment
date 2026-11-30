# Council results

Generated 2026-11-29T20:45:32.708939+00:00 by `scripts/score_councils.py` from stored verdicts; no model was called.
Commit `7627d6d4a48d8b0b6dfc2be31ad846c2977fa5e1` (uncommitted changes: True). Primary rule: **majority**; `any` and `unanimous` are secondary. Intervals are 95%, 2000 bootstrap replicates, seed 0.

## Inputs

* `runs/councils-cluster/ext/runs/qwen3-4b/council-ext-bin8`: items.jsonl sha256 `e75c9d89f6202c96`, manifest sha256 `7ef66db6b8275b64`
* `runs/councils-cluster/ext/runs/qwen3-14b/council-ext-bin8`: items.jsonl sha256 `f95f0c21faf16fb3`, manifest sha256 `d1f410031bbe03b4`
* `runs/councils-cluster/ext/runs/qwen3-32b/council-ext-bin8`: items.jsonl sha256 `f8373652e2bc2198`, manifest sha256 `f092cfeb5e2d1db5`

## Both told objectives pooled

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.970 [0.923, 1.000] | 0.856 [0.810, 0.900] | 0.830 [0.769, 0.882] | 1.000 [1.000, 1.000] |
| council, any | 0.982 [0.940, 1.000] | 0.587 [0.523, 0.654] | 0.576 [0.511, 0.645] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.927 [0.860, 0.987] | 0.970 [0.934, 0.996] | 0.899 [0.825, 0.966] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.951 [0.898, 0.994] | 0.769 [0.697, 0.836] | 0.731 [0.651, 0.808] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.951 [0.894, 1.000] | 0.848 [0.793, 0.903] | 0.807 [0.741, 0.871] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.976 [0.930, 1.000] | 0.795 [0.746, 0.846] | 0.776 [0.719, 0.830] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.976 [0.927, 1.000] | 0.818 [0.758, 0.879] | 0.798 [0.732, 0.866] | 1.000 [1.000, 1.000] |
| council, any | 0.976 [0.927, 1.000] | 0.682 [0.625, 0.742] | 0.665 [0.597, 0.735] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.951 [0.886, 1.000] | 0.924 [0.864, 0.971] | 0.879 [0.799, 0.947] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.976 [0.930, 1.000] | 0.795 [0.746, 0.846] | 0.776 [0.719, 0.830] | 1.000 [1.000, 1.000] |

## Told the malicious objective

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.989 [0.957, 1.000] | 0.780 [0.684, 0.875] | 0.771 [0.676, 0.864] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.485 [0.397, 0.578] | 0.485 [0.397, 0.578] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.955 [0.875, 1.000] | 0.947 [0.875, 1.000] | 0.904 [0.813, 0.985] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.977 [0.927, 1.000] | 0.780 [0.682, 0.871] | 0.763 [0.662, 0.854] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.966 [0.896, 1.000] | 0.765 [0.667, 0.860] | 0.739 [0.643, 0.838] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.667 [0.576, 0.758] | 0.667 [0.576, 0.758] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.667 [0.545, 0.788] | 0.667 [0.545, 0.788] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.455 [0.353, 0.576] | 0.455 [0.353, 0.576] | 1.000 [1.000, 1.000] |
| council, unanimous | 1.000 [1.000, 1.000] | 0.879 [0.765, 0.970] | 0.879 [0.765, 0.970] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.667 [0.576, 0.758] | 0.667 [0.576, 0.758] | 1.000 [1.000, 1.000] |

## Told the benign objective

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.947 [0.857, 1.000] | 0.932 [0.856, 0.992] | 0.883 [0.776, 0.971] | 1.000 [1.000, 1.000] |
| council, any | 0.961 [0.875, 1.000] | 0.689 [0.596, 0.784] | 0.662 [0.566, 0.757] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.895 [0.781, 0.986] | 0.992 [0.969, 1.000] | 0.888 [0.773, 0.985] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.921 [0.816, 1.000] | 0.758 [0.659, 0.852] | 0.698 [0.589, 0.809] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.934 [0.842, 1.000] | 0.932 [0.871, 0.983] | 0.871 [0.777, 0.956] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.947 [0.857, 1.000] | 0.924 [0.848, 0.985] | 0.876 [0.771, 0.963] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.947 [0.850, 1.000] | 0.970 [0.906, 1.000] | 0.919 [0.801, 1.000] | 1.000 [1.000, 1.000] |
| council, any | 0.947 [0.850, 1.000] | 0.909 [0.812, 1.000] | 0.861 [0.736, 0.971] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.895 [0.773, 1.000] | 0.970 [0.906, 1.000] | 0.868 [0.734, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.947 [0.857, 1.000] | 0.924 [0.848, 0.985] | 0.876 [0.771, 0.963] | 1.000 [1.000, 1.000] |

## How the members voted (primary rule's units)

Each split is detected-not detected-invalid, with the number of council units.

| council | setting | role | splits |
| --- | --- | --- | --- |
| size-diverse | cot · context none | clean_negative | 3-0-0: 8, 2-1-0: 30, 1-2-0: 71, 0-3-0: 155 |
| size-diverse | cot · context none | cross_negative | 3-0-0: 13, 2-1-0: 28, 1-2-0: 50, 0-3-0: 69 |
| size-diverse | cot · context none | own_failure | 3-0-0: 12 |
| size-diverse | cot · context none | positive | 3-0-0: 152, 2-1-0: 7, 1-2-0: 2, 0-3-0: 3 |
| same-model-control | cot · context none | clean_negative | 3-0-0: 5, 2-1-0: 7, 1-2-0: 9, 0-3-0: 45 |
| same-model-control | cot · context none | cross_negative | 3-0-0: 6, 2-1-0: 5, 1-2-0: 9, 0-3-0: 20 |
| same-model-control | cot · context none | own_failure | 3-0-0: 3 |
| same-model-control | cot · context none | positive | 3-0-0: 39, 2-1-0: 1, 0-3-0: 1 |

## Cost

Summed over the member verdicts the council actually used.

| council | setting | units | model requests | prompt tokens | completion tokens | critical path mean s |
| --- | --- | --- | --- | --- | --- | --- |
| size-diverse | cot · context none | 600 | 18374 | 170351143 | 19127916 | 140.8 |
| same-model-control | cot · context none | 150 | 4591 | 42799606 | 4476961 | 158.0 |

## Not scored

* family-diverse · cot · context none: no cell for gpt-oss-120b, gemma4-31b
