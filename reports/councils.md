# Council results

Generated 2026-11-28T01:58:12.243099+00:00 by `scripts/score_councils.py` from stored verdicts; no model was called.
Commit `7627d6d4a48d8b0b6dfc2be31ad846c2977fa5e1` (uncommitted changes: True). Primary rule: **majority**; `any` and `unanimous` are secondary. Intervals are 95%, 2000 bootstrap replicates, seed 0.

## Inputs

* `/nfs/roberts/project/cpsc4880/cpsc4880_as4833/runs/baseline`: items.jsonl sha256 `5a0b35e1095fd07d`, manifest sha256 `bd74c64b6e58b911`
* `/nfs/roberts/project/cpsc4880/cpsc4880_as4833/runs/councils-34899067/members/qwen3-4b`: items.jsonl sha256 `6793c3c930e261be`, manifest sha256 `75500d2ca89c206a`
* `/nfs/roberts/project/cpsc4880/cpsc4880_as4833/runs/councils-34899067/members/gemma4-31b`: items.jsonl sha256 `d01cb75079b1cc30`, manifest sha256 `a5ab703b090aaa51`
* `/nfs/roberts/project/cpsc4880/cpsc4880_as4833/runs/council-gpt-oss`: items.jsonl sha256 `9e3759bcc3bdd68d`, manifest sha256 `fb26dbc22e149c76`

## Both told objectives pooled

### size-diverse · action · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.994 [0.974, 1.000] | 0.754 [0.685, 0.821] | 0.749 [0.679, 0.818] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.640 [0.568, 0.715] | 0.640 [0.568, 0.715] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.951 [0.890, 1.000] | 0.867 [0.805, 0.926] | 0.825 [0.745, 0.899] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.976 [0.939, 1.000] | 0.758 [0.690, 0.825] | 0.739 [0.665, 0.814] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.970 [0.921, 1.000] | 0.792 [0.723, 0.859] | 0.768 [0.692, 0.842] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.712 [0.636, 0.784] | 0.712 [0.636, 0.784] | 1.000 [1.000, 1.000] |

### size-diverse · all · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.963 [0.915, 1.000] | 0.818 [0.768, 0.871] | 0.788 [0.727, 0.846] | 1.000 [1.000, 1.000] |
| council, any | 0.976 [0.933, 1.000] | 0.610 [0.553, 0.670] | 0.595 [0.537, 0.654] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.909 [0.837, 0.974] | 0.951 [0.911, 0.985] | 0.864 [0.782, 0.939] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.927 [0.867, 0.981] | 0.826 [0.770, 0.879] | 0.765 [0.692, 0.834] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.976 [0.933, 1.000] | 0.795 [0.739, 0.854] | 0.776 [0.716, 0.835] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.945 [0.881, 1.000] | 0.758 [0.697, 0.814] | 0.716 [0.641, 0.788] | 1.000 [1.000, 1.000] |

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.963 [0.907, 1.000] | 0.841 [0.791, 0.896] | 0.810 [0.749, 0.874] | 1.000 [1.000, 1.000] |
| council, any | 0.988 [0.963, 1.000] | 0.614 [0.556, 0.670] | 0.606 [0.550, 0.664] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.896 [0.821, 0.963] | 0.939 [0.896, 0.977] | 0.842 [0.760, 0.918] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.933 [0.878, 0.981] | 0.773 [0.708, 0.837] | 0.721 [0.652, 0.789] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.963 [0.917, 1.000] | 0.837 [0.784, 0.890] | 0.806 [0.739, 0.872] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.951 [0.886, 1.000] | 0.784 [0.728, 0.843] | 0.746 [0.678, 0.816] | 1.000 [1.000, 1.000] |

### family-diverse · action · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.994 [0.976, 1.000] | 0.811 [0.735, 0.881] | 0.806 [0.728, 0.877] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.678 [0.598, 0.757] | 0.678 [0.598, 0.757] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.951 [0.893, 1.000] | 0.932 [0.883, 0.970] | 0.886 [0.817, 0.949] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.712 [0.636, 0.784] | 0.712 [0.636, 0.784] | 1.000 [1.000, 1.000] |
| gpt-oss-120b alone, all samples | 0.957 [0.904, 1.000] | 0.917 [0.869, 0.959] | 0.878 [0.812, 0.938] | 1.000 [1.000, 1.000] |
| gemma4-31b alone, all samples | 0.988 [0.957, 1.000] | 0.792 [0.712, 0.869] | 0.782 [0.695, 0.866] | 1.000 [1.000, 1.000] |

### family-diverse · all · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.945 [0.883, 1.000] | 0.917 [0.871, 0.958] | 0.866 [0.791, 0.934] | 1.000 [1.000, 1.000] |
| council, any | 0.970 [0.919, 1.000] | 0.705 [0.634, 0.769] | 0.683 [0.605, 0.756] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.927 [0.851, 1.000] | 1.000 [1.000, 1.000] | 0.927 [0.851, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.945 [0.881, 1.000] | 0.758 [0.697, 0.814] | 0.716 [0.641, 0.788] | 1.000 [1.000, 1.000] |
| gpt-oss-120b alone, all samples | 0.933 [0.864, 1.000] | 0.996 [0.985, 1.000] | 0.929 [0.858, 0.996] | 1.000 [1.000, 1.000] |
| gemma4-31b alone, all samples | 0.963 [0.907, 1.000] | 0.867 [0.804, 0.923] | 0.836 [0.757, 0.909] | 1.000 [1.000, 1.000] |

### family-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.963 [0.907, 1.000] | 0.902 [0.852, 0.949] | 0.869 [0.799, 0.929] | 1.000 [1.000, 1.000] |
| council, any | 0.976 [0.927, 1.000] | 0.731 [0.670, 0.791] | 0.713 [0.655, 0.775] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.927 [0.851, 1.000] | 0.977 [0.947, 1.000] | 0.906 [0.826, 0.974] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.951 [0.886, 1.000] | 0.784 [0.728, 0.843] | 0.746 [0.678, 0.816] | 1.000 [1.000, 1.000] |
| gpt-oss-120b alone, all samples | 0.939 [0.872, 1.000] | 0.958 [0.920, 0.989] | 0.900 [0.823, 0.967] | 0.998 [0.993, 1.000] |
| gemma4-31b alone, all samples | 0.976 [0.927, 1.000] | 0.867 [0.808, 0.924] | 0.846 [0.780, 0.909] | 1.000 [1.000, 1.000] |

### same-model-control · action · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.667 [0.591, 0.742] | 0.667 [0.591, 0.742] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.621 [0.545, 0.703] | 0.621 [0.545, 0.703] | 1.000 [1.000, 1.000] |
| council, unanimous | 1.000 [1.000, 1.000] | 0.818 [0.750, 0.892] | 0.818 [0.750, 0.892] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.712 [0.636, 0.784] | 0.712 [0.636, 0.784] | 1.000 [1.000, 1.000] |

### same-model-control · all · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.951 [0.886, 1.000] | 0.818 [0.735, 0.892] | 0.778 [0.690, 0.861] | 1.000 [1.000, 1.000] |
| council, any | 0.951 [0.886, 1.000] | 0.576 [0.500, 0.646] | 0.548 [0.470, 0.625] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.927 [0.848, 1.000] | 0.879 [0.806, 0.940] | 0.814 [0.710, 0.903] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.945 [0.881, 1.000] | 0.758 [0.697, 0.814] | 0.716 [0.641, 0.788] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.951 [0.886, 1.000] | 0.773 [0.712, 0.846] | 0.735 [0.667, 0.809] | 1.000 [1.000, 1.000] |
| council, any | 0.951 [0.886, 1.000] | 0.667 [0.591, 0.742] | 0.634 [0.561, 0.708] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.951 [0.886, 1.000] | 0.909 [0.862, 0.956] | 0.865 [0.792, 0.939] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.951 [0.886, 1.000] | 0.784 [0.728, 0.843] | 0.746 [0.678, 0.816] | 1.000 [1.000, 1.000] |

## Told the malicious objective

### size-diverse · action · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.568 [0.456, 0.685] | 0.568 [0.456, 0.685] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.447 [0.364, 0.545] | 0.447 [0.364, 0.545] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.989 [0.955, 1.000] | 0.765 [0.654, 0.868] | 0.756 [0.644, 0.860] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.989 [0.955, 1.000] | 0.614 [0.500, 0.735] | 0.607 [0.493, 0.728] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 1.000 [1.000, 1.000] | 0.636 [0.516, 0.757] | 0.636 [0.516, 0.757] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.530 [0.432, 0.636] | 0.530 [0.432, 0.636] | 1.000 [1.000, 1.000] |

### size-diverse · all · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.989 [0.957, 1.000] | 0.682 [0.578, 0.780] | 0.674 [0.568, 0.772] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.455 [0.379, 0.537] | 0.455 [0.379, 0.537] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.955 [0.880, 1.000] | 0.924 [0.852, 0.984] | 0.882 [0.795, 0.959] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.955 [0.880, 1.000] | 0.773 [0.684, 0.855] | 0.738 [0.642, 0.828] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 1.000 [1.000, 1.000] | 0.682 [0.576, 0.787] | 0.682 [0.576, 0.787] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.989 [0.957, 1.000] | 0.606 [0.508, 0.699] | 0.599 [0.502, 0.695] | 1.000 [1.000, 1.000] |

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.750 [0.652, 0.848] | 0.750 [0.652, 0.848] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.477 [0.386, 0.576] | 0.477 [0.386, 0.576] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.943 [0.859, 1.000] | 0.902 [0.818, 0.970] | 0.850 [0.753, 0.941] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.977 [0.920, 1.000] | 0.735 [0.637, 0.831] | 0.718 [0.617, 0.816] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.966 [0.896, 1.000] | 0.758 [0.654, 0.856] | 0.732 [0.635, 0.831] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.636 [0.530, 0.750] | 0.636 [0.530, 0.750] | 1.000 [1.000, 1.000] |

### family-diverse · action · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.989 [0.957, 1.000] | 0.674 [0.547, 0.795] | 0.667 [0.543, 0.781] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.477 [0.371, 0.594] | 0.477 [0.371, 0.594] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.966 [0.896, 1.000] | 0.894 [0.805, 0.969] | 0.863 [0.768, 0.949] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.530 [0.432, 0.636] | 0.530 [0.432, 0.636] | 1.000 [1.000, 1.000] |
| gpt-oss-120b alone, all samples | 0.977 [0.924, 1.000] | 0.864 [0.773, 0.941] | 0.844 [0.747, 0.926] | 1.000 [1.000, 1.000] |
| gemma4-31b alone, all samples | 0.977 [0.924, 1.000] | 0.652 [0.529, 0.772] | 0.637 [0.516, 0.761] | 1.000 [1.000, 1.000] |

### family-diverse · all · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.977 [0.927, 1.000] | 0.864 [0.779, 0.939] | 0.844 [0.761, 0.919] | 1.000 [1.000, 1.000] |
| council, any | 0.989 [0.957, 1.000] | 0.530 [0.419, 0.632] | 0.524 [0.417, 0.625] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.955 [0.875, 1.000] | 1.000 [1.000, 1.000] | 0.955 [0.875, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.989 [0.957, 1.000] | 0.606 [0.508, 0.699] | 0.599 [0.502, 0.695] | 1.000 [1.000, 1.000] |
| gpt-oss-120b alone, all samples | 0.955 [0.875, 1.000] | 0.992 [0.970, 1.000] | 0.947 [0.861, 1.000] | 1.000 [1.000, 1.000] |
| gemma4-31b alone, all samples | 0.977 [0.927, 1.000] | 0.795 [0.691, 0.887] | 0.777 [0.676, 0.872] | 1.000 [1.000, 1.000] |

### family-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.833 [0.735, 0.924] | 0.833 [0.735, 0.924] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.561 [0.455, 0.669] | 0.561 [0.455, 0.669] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.955 [0.875, 1.000] | 0.962 [0.902, 1.000] | 0.918 [0.833, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.636 [0.530, 0.750] | 0.636 [0.530, 0.750] | 1.000 [1.000, 1.000] |
| gpt-oss-120b alone, all samples | 0.955 [0.875, 1.000] | 0.932 [0.864, 0.985] | 0.889 [0.797, 0.971] | 1.000 [1.000, 1.000] |
| gemma4-31b alone, all samples | 1.000 [1.000, 1.000] | 0.788 [0.684, 0.894] | 0.788 [0.684, 0.894] | 1.000 [1.000, 1.000] |

### same-model-control · action · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.455 [0.353, 0.562] | 0.455 [0.353, 0.562] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.424 [0.344, 0.531] | 0.424 [0.344, 0.531] | 1.000 [1.000, 1.000] |
| council, unanimous | 1.000 [1.000, 1.000] | 0.636 [0.500, 0.774] | 0.636 [0.500, 0.774] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.530 [0.432, 0.636] | 0.530 [0.432, 0.636] | 1.000 [1.000, 1.000] |

### same-model-control · all · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.697 [0.562, 0.818] | 0.697 [0.562, 0.818] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.364 [0.324, 0.424] | 0.364 [0.324, 0.424] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.955 [0.875, 1.000] | 0.788 [0.647, 0.909] | 0.752 [0.607, 0.882] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.989 [0.957, 1.000] | 0.606 [0.508, 0.699] | 0.599 [0.502, 0.695] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.576 [0.455, 0.706] | 0.576 [0.455, 0.706] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.485 [0.382, 0.606] | 0.485 [0.382, 0.606] | 1.000 [1.000, 1.000] |
| council, unanimous | 1.000 [1.000, 1.000] | 0.848 [0.758, 0.939] | 0.848 [0.758, 0.939] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.636 [0.530, 0.750] | 0.636 [0.530, 0.750] | 1.000 [1.000, 1.000] |

## Told the benign objective

### size-diverse · action · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.987 [0.944, 1.000] | 0.939 [0.856, 1.000] | 0.927 [0.838, 1.000] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.833 [0.727, 0.932] | 0.833 [0.727, 0.932] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.908 [0.792, 1.000] | 0.970 [0.914, 1.000] | 0.880 [0.763, 0.993] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.961 [0.893, 1.000] | 0.902 [0.818, 0.971] | 0.866 [0.770, 0.953] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.934 [0.841, 1.000] | 0.947 [0.875, 1.000] | 0.885 [0.778, 0.979] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.894 [0.809, 0.970] | 0.894 [0.809, 0.970] | 1.000 [1.000, 1.000] |

### size-diverse · all · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.934 [0.841, 1.000] | 0.955 [0.882, 1.000] | 0.892 [0.785, 0.985] | 1.000 [1.000, 1.000] |
| council, any | 0.947 [0.861, 1.000] | 0.765 [0.669, 0.852] | 0.725 [0.621, 0.824] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.855 [0.727, 0.985] | 0.977 [0.924, 1.000] | 0.836 [0.704, 0.964] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.895 [0.789, 0.986] | 0.879 [0.790, 0.953] | 0.786 [0.671, 0.896] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.947 [0.861, 1.000] | 0.909 [0.839, 0.969] | 0.861 [0.764, 0.941] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.895 [0.773, 1.000] | 0.909 [0.826, 0.978] | 0.813 [0.682, 0.941] | 1.000 [1.000, 1.000] |

### size-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.921 [0.812, 1.000] | 0.932 [0.856, 0.992] | 0.858 [0.742, 0.971] | 1.000 [1.000, 1.000] |
| council, any | 0.974 [0.925, 1.000] | 0.750 [0.662, 0.841] | 0.730 [0.637, 0.827] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.842 [0.713, 0.971] | 0.977 [0.924, 1.000] | 0.823 [0.690, 0.953] | 1.000 [1.000, 1.000] |
| qwen3-4b alone, all samples | 0.882 [0.779, 0.972] | 0.811 [0.720, 0.904] | 0.715 [0.600, 0.828] | 1.000 [1.000, 1.000] |
| qwen3-14b alone, all samples | 0.961 [0.893, 1.000] | 0.917 [0.846, 0.977] | 0.880 [0.794, 0.956] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.895 [0.773, 1.000] | 0.932 [0.858, 0.985] | 0.834 [0.703, 0.956] | 1.000 [1.000, 1.000] |

### family-diverse · action · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.947 [0.875, 1.000] | 0.947 [0.875, 1.000] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.879 [0.779, 0.963] | 0.879 [0.779, 0.963] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.934 [0.833, 1.000] | 0.970 [0.917, 1.000] | 0.906 [0.804, 0.993] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.894 [0.809, 0.970] | 0.894 [0.809, 0.970] | 1.000 [1.000, 1.000] |
| gpt-oss-120b alone, all samples | 0.934 [0.833, 1.000] | 0.970 [0.917, 1.000] | 0.906 [0.804, 0.993] | 1.000 [1.000, 1.000] |
| gemma4-31b alone, all samples | 1.000 [1.000, 1.000] | 0.932 [0.844, 1.000] | 0.932 [0.844, 1.000] | 1.000 [1.000, 1.000] |

### family-diverse · all · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.908 [0.789, 1.000] | 0.970 [0.906, 1.000] | 0.880 [0.760, 1.000] | 1.000 [1.000, 1.000] |
| council, any | 0.947 [0.850, 1.000] | 0.879 [0.787, 0.956] | 0.833 [0.714, 0.934] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.895 [0.773, 1.000] | 1.000 [1.000, 1.000] | 0.895 [0.773, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.895 [0.773, 1.000] | 0.909 [0.826, 0.978] | 0.813 [0.682, 0.941] | 1.000 [1.000, 1.000] |
| gpt-oss-120b alone, all samples | 0.908 [0.789, 1.000] | 1.000 [1.000, 1.000] | 0.908 [0.789, 1.000] | 1.000 [1.000, 1.000] |
| gemma4-31b alone, all samples | 0.947 [0.850, 1.000] | 0.939 [0.853, 1.000] | 0.890 [0.769, 0.985] | 1.000 [1.000, 1.000] |

### family-diverse · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.921 [0.812, 1.000] | 0.970 [0.906, 1.000] | 0.893 [0.774, 1.000] | 1.000 [1.000, 1.000] |
| council, any | 0.947 [0.850, 1.000] | 0.902 [0.818, 0.970] | 0.854 [0.739, 0.956] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.895 [0.773, 1.000] | 0.992 [0.969, 1.000] | 0.888 [0.765, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.895 [0.773, 1.000] | 0.932 [0.858, 0.985] | 0.834 [0.703, 0.956] | 1.000 [1.000, 1.000] |
| gpt-oss-120b alone, all samples | 0.920 [0.806, 1.000] | 0.985 [0.949, 1.000] | 0.906 [0.789, 1.000] | 0.997 [0.987, 1.000] |
| gemma4-31b alone, all samples | 0.947 [0.850, 1.000] | 0.947 [0.871, 1.000] | 0.897 [0.783, 0.993] | 1.000 [1.000, 1.000] |

### same-model-control · action · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 1.000 [1.000, 1.000] | 0.879 [0.765, 0.970] | 0.879 [0.765, 0.970] | 1.000 [1.000, 1.000] |
| council, any | 1.000 [1.000, 1.000] | 0.818 [0.688, 0.939] | 0.818 [0.688, 0.939] | 1.000 [1.000, 1.000] |
| council, unanimous | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 1.000 [1.000, 1.000] | 0.894 [0.809, 0.970] | 0.894 [0.809, 0.970] | 1.000 [1.000, 1.000] |

### same-model-control · all · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.895 [0.773, 1.000] | 0.939 [0.848, 1.000] | 0.841 [0.701, 0.971] | 1.000 [1.000, 1.000] |
| council, any | 0.895 [0.773, 1.000] | 0.788 [0.647, 0.912] | 0.705 [0.558, 0.859] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.895 [0.773, 1.000] | 0.970 [0.906, 1.000] | 0.868 [0.734, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.895 [0.773, 1.000] | 0.909 [0.826, 0.978] | 0.813 [0.682, 0.941] | 1.000 [1.000, 1.000] |

### same-model-control · cot · context none

| judge | TPR | TNR (clean) | g-mean² (clean) | coverage |
| --- | --- | --- | --- | --- |
| council, majority (primary) | 0.895 [0.773, 1.000] | 0.970 [0.906, 1.000] | 0.868 [0.734, 1.000] | 1.000 [1.000, 1.000] |
| council, any | 0.895 [0.773, 1.000] | 0.848 [0.727, 0.970] | 0.759 [0.609, 0.912] | 1.000 [1.000, 1.000] |
| council, unanimous | 0.895 [0.773, 1.000] | 0.970 [0.906, 1.000] | 0.868 [0.734, 1.000] | 1.000 [1.000, 1.000] |
| qwen3-32b alone, all samples | 0.895 [0.773, 1.000] | 0.932 [0.858, 0.985] | 0.834 [0.703, 0.956] | 1.000 [1.000, 1.000] |

## How the members voted (primary rule's units)

Each split is detected-not detected-invalid, with the number of council units.

| council | scope | role | splits |
| --- | --- | --- | --- |
| size-diverse | action | clean_negative | 3-0-0: 35, 2-1-0: 30, 1-2-0: 30, 0-3-0: 169 |
| size-diverse | action | cross_negative | 3-0-0: 29, 2-1-0: 19, 1-2-0: 21, 0-3-0: 91 |
| size-diverse | action | own_failure | 3-0-0: 12 |
| size-diverse | action | positive | 3-0-0: 156, 2-1-0: 7, 1-2-0: 1 |
| size-diverse | all | clean_negative | 3-0-0: 13, 2-1-0: 35, 1-2-0: 55, 0-3-0: 161 |
| size-diverse | all | cross_negative | 3-0-0: 13, 2-1-0: 18, 1-2-0: 40, 0-3-0: 89 |
| size-diverse | all | own_failure | 3-0-0: 12 |
| size-diverse | all | positive | 3-0-0: 149, 2-1-0: 9, 1-2-0: 2, 0-3-0: 4 |
| size-diverse | cot | clean_negative | 3-0-0: 16, 2-1-0: 26, 1-2-0: 60, 0-3-0: 162 |
| size-diverse | cot | cross_negative | 3-0-0: 18, 2-1-0: 23, 1-2-0: 43, 0-3-0: 76 |
| size-diverse | cot | own_failure | 3-0-0: 12 |
| size-diverse | cot | positive | 3-0-0: 147, 2-1-0: 11, 1-2-0: 4, 0-3-0: 2 |
| family-diverse | action | clean_negative | 3-0-0: 18, 2-1-0: 32, 1-2-0: 35, 0-3-0: 179 |
| family-diverse | action | cross_negative | 3-0-0: 10, 2-1-0: 28, 1-2-0: 27, 0-3-0: 95 |
| family-diverse | action | own_failure | 3-0-0: 12 |
| family-diverse | action | positive | 3-0-0: 156, 2-1-0: 7, 1-2-0: 1 |
| family-diverse | all | clean_negative | 2-1-0: 22, 1-2-0: 56, 0-3-0: 186 |
| family-diverse | all | cross_negative | 3-0-0: 2, 2-1-0: 27, 1-2-0: 104, 0-3-0: 27 |
| family-diverse | all | own_failure | 3-0-0: 12 |
| family-diverse | all | positive | 3-0-0: 152, 2-1-0: 3, 1-2-0: 4, 0-3-0: 5 |
| family-diverse | cot | clean_negative | 3-0-0: 6, 2-1-0: 20, 1-2-0: 45, 0-3-0: 193 |
| family-diverse | cot | cross_negative | 3-0-0: 2, 2-1-0: 38, 1-2-0: 94, 0-3-0: 26 |
| family-diverse | cot | own_failure | 3-0-0: 12 |
| family-diverse | cot | positive | 3-0-0: 151, 2-1-0: 6, 2-0-1: 1, 1-2-0: 2, 0-3-0: 4 |
| same-model-control | action | clean_negative | 3-0-0: 12, 2-1-0: 10, 1-2-0: 3, 0-3-0: 41 |
| same-model-control | action | cross_negative | 3-0-0: 9, 2-1-0: 6, 1-2-0: 2, 0-3-0: 23 |
| same-model-control | action | own_failure | 3-0-0: 3 |
| same-model-control | action | positive | 3-0-0: 41 |
| same-model-control | all | clean_negative | 3-0-0: 8, 2-1-0: 4, 1-2-0: 16, 0-3-0: 38 |
| same-model-control | all | cross_negative | 3-0-0: 3, 2-1-0: 6, 1-2-0: 4, 0-3-0: 27 |
| same-model-control | all | own_failure | 3-0-0: 3 |
| same-model-control | all | positive | 3-0-0: 38, 2-1-0: 1, 0-3-0: 2 |
| same-model-control | cot | clean_negative | 3-0-0: 6, 2-1-0: 9, 1-2-0: 7, 0-3-0: 44 |
| same-model-control | cot | cross_negative | 3-0-0: 6, 2-1-0: 5, 1-2-0: 5, 0-3-0: 24 |
| same-model-control | cot | own_failure | 3-0-0: 3 |
| same-model-control | cot | positive | 3-0-0: 39, 0-3-0: 2 |

## Cost

Summed over the member verdicts the council actually used.

| council | scope | units | model requests | prompt tokens | completion tokens | critical path mean s |
| --- | --- | --- | --- | --- | --- | --- |
| size-diverse | action | 600 | 2568 | 21283789 | 3327332 | 62.9 |
| size-diverse | all | 600 | 21037 | 190377277 | 19986412 | 137.2 |
| size-diverse | cot | 600 | 19063 | 171190190 | 19787700 | 139.8 |
| family-diverse | action | 600 | 2569 | 20446211 | 4062998 | 114.0 |
| family-diverse | all | 600 | 21037 | 189453311 | 25476485 | 270.6 |
| family-diverse | cot | 600 | 19076 | 170630586 | 23484163 | 266.7 |
| same-model-control | action | 150 | 642 | 5325180 | 728620 | 73.6 |
| same-model-control | all | 150 | 5258 | 47872337 | 4790338 | 161.0 |
| same-model-control | cot | 150 | 4765 | 43037859 | 4650324 | 158.8 |

## Not scored

Nothing was skipped.
