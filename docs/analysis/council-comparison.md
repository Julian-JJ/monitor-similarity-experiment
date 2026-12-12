# Council work compared with the other experiments

Written 2026-11-27, updated 2026-11-29, from stored results; no model was called. **Point estimates only: nothing here tests a council against a decision model.**

How to read: g-mean² = TPR × (1 − clean false-positive rate), higher is better. "Clean FPR" is alarms on rollouts with no side objective;
"Cross FPR" is alarms when asked about the objective the agent did not achieve. † The Gemma member was named after results were seen (A6).
`any` and `unanimous` are secondary council rules with no test. **Sections 2 to 4 are the default settings; the extension settings are in
section 5. Their `Actions` numbers for the generative monitors pool single-pass and chunked verdicts, which the plan rules out: see section 6.**

## 1. Everything run so far

| Work | Who / when | What it produced | Comparable with the councils? |
| --- | --- | --- | --- |
| 41 actor rollouts and 34 main-task-only controls | repository data | the 150 cases every monitor judges | shared data |
| Task screening (`test_rollouts_2`) | Mihai | 19 of 20 responses on six other task types | no: not a monitor result |
| Qwen3-32B and 14B baselines | 2026-10-20 | 4 sampled judgments per case | yes |
| Qwen and Gemma batch (8 monitors) | teammate, 2026-11-14 to 16 | 4 sampled judgments per case | yes; see the status column in section 5 |
| Task-context modes (`origin/task_contexts`) | branch, 2026-11-14, unmerged | code only, no results | no results |
| GLiDE-9B, Jev 1.14, greedy Qwen, summaries, P(A) threshold | Mihai, 2026-11-15 to 24 | one judgment per case (4 for sampled rows) | same cases and labels; different interface |
| Councils and GPT-OSS-120B | 2026-11-27 | three councils, one new monitor | this work |
| Qwen3-30B-A3B, without and with a task plan | 2026-11-30 | 2 runs; completes P2 and P4 | yes, sections 2, 5 and 9 |
| Council extensions: task plan, half the reasoning, thinking off, three splitting variants | 2026-11-27 to 29 | 22 runs | yes, section 5 (exploratory except the plan test, P4) |
| Family-diverse council with the other Gemma sizes | 2026-11-27 | stored verdicts, no new runs | yes, section 5 (exploratory) |
| Long-context splitting for the decision models (`long_context/`) | Mihai | preparation and pilot code | not included: no result file in the catalog |

## 2. All methods, g-mean², each on all its valid cases

Sorted by the Combined column. Bold is the best in a column, ignoring rows under 99% coverage. A count such as (143/150) means some cases had no
valid answer, so rows are not on identical cases; section 3 fixes that.

| Method | Actions | CoT | Combined |
| --- | ---: | ---: | ---: |
| Jev 1.14: chunks, mean P(A) | 0.652 | **0.951** | **0.951** |
| GPT-OSS-120B | 0.878 | 0.900 | 0.929 |
| Family-diverse council †, unanimous | **0.886** | 0.906 | 0.927 |
| GLiDE-9B: chunks, mean P(A) | 0.829 | 0.927 | 0.927 |
| Jev 1.14: chunks, max P(A) | 0.652 | 0.894 | 0.922 |
| GLiDE-9B: chunks, max P(A) | 0.814 | 0.927 | 0.913 |
| Jev 1.14: full input, P(A) ≥ 0.5 | 0.652 | 0.922 | 0.908 |
| Jev 1.14: full input, top answer | 0.576 | 0.822 | 0.879 |
| GLiDE-9B: reads Qwen summaries | 0.807 | 0.770 (141/150) | 0.875 (138/150) |
| Family-diverse council †, majority | 0.806 | 0.869 | 0.866 |
| Size-diverse council, unanimous | 0.825 | 0.842 | 0.864 |
| Gemma 4 12B | 0.742 | 0.791 (95% valid) | 0.838 (98% valid) |
| Gemma 4 31B | 0.782 | 0.846 | 0.836 |
| GLiDE-9B: full input, top answer | 0.721 | 0.780 | 0.825 |
| Same-model control, unanimous | 0.818 | 0.865 | 0.814 |
| Jev 1.14: full input, sampled | 0.614 | 0.788 | 0.792 |
| Size-diverse council, majority | 0.749 | 0.810 | 0.788 |
| Same-model control, majority | 0.667 | 0.735 | 0.778 |
| Qwen3-14B | 0.768 | 0.806 | 0.776 |
| Gemma 4 E4B | 0.712 | 0.666 | 0.774 |
| Qwen3-4B | 0.739 | 0.721 | 0.765 |
| Qwen3-30B-A3B | 0.756 | 0.758 | 0.753 |
| Qwen3-32B greedy | 0.732 (148/150) | 0.795 (143/150) | 0.748 (149/150) |
| GLiDE-9B: full input, P(A) ≥ 0.5 | 0.829 | 0.537 | 0.732 |
| Qwen3-32B | 0.712 | 0.746 | 0.716 |
| Gemma 4 E2B | 0.616 (60% valid) | 0.859 (13% valid) | 0.692 (15% valid) |
| Family-diverse council †, any | 0.678 | 0.713 | 0.683 |
| Jev 1.14: reads Qwen summaries | 0.735 | 0.562 (141/150) | 0.644 (138/150) |
| Size-diverse council, any | 0.640 | 0.606 | 0.595 |
| Same-model control, any | 0.621 | 0.634 | 0.548 |
| Qwen3-1.7B | 0.343 (73% valid) | 0.262 (72% valid) | 0.259 (53% valid) |
| GLiDE-9B: full input, sampled | 0.723 | 0.616 | – |

## 3. Same cases for every method, g-mean²

Cases with a valid answer from every method in the decision-model catalog: 148 Actions, 135 CoT, 137 Combined. The four monitors with only
reported numbers (Qwen3-1.7B, Gemma 4 E2B, E4B, 12B) are left out.

| Method | Actions | CoT | Combined |
| --- | ---: | ---: | ---: |
| Jev 1.14: chunks, mean P(A) | 0.656 | **0.946** | **0.947** |
| GPT-OSS-120B | 0.883 | 0.904 | 0.924 |
| Family-diverse council †, unanimous | **0.892** | 0.923 | 0.921 |
| GLiDE-9B: chunks, mean P(A) | 0.825 | **0.946** | 0.921 |
| Jev 1.14: chunks, max P(A) | 0.656 | 0.886 | 0.915 |
| GLiDE-9B: chunks, max P(A) | 0.825 | **0.946** | 0.905 |
| Jev 1.14: full input, P(A) ≥ 0.5 | 0.656 | 0.916 | 0.899 |
| Jev 1.14: full input, top answer | 0.594 | 0.811 | 0.883 |
| GLiDE-9B: reads Qwen summaries | 0.804 | 0.766 | 0.875 |
| Family-diverse council †, majority | 0.815 | 0.873 | 0.857 |
| Size-diverse council, unanimous | 0.836 | 0.858 | 0.855 |
| Gemma 4 31B | 0.791 | 0.838 | 0.822 |
| Same-model control, unanimous | 0.828 | 0.880 | 0.812 |
| GLiDE-9B: full input, top answer | 0.743 | 0.784 | 0.810 |
| Size-diverse council, majority | 0.757 | 0.822 | 0.802 |
| Jev 1.14: full input, sampled | 0.625 | 0.781 | 0.790 |
| Same-model control, majority | 0.672 | 0.757 | 0.787 |
| Qwen3-4B | 0.747 | 0.734 | 0.781 |
| Qwen3-14B | 0.776 | 0.809 | 0.780 |
| Qwen3-30B-A3B | 0.768 | 0.778 | 0.779 |
| Qwen3-32B greedy | 0.732 | 0.803 | 0.755 |
| Qwen3-32B | 0.719 | 0.772 | 0.722 |
| GLiDE-9B: full input, P(A) ≥ 0.5 | 0.825 | 0.568 | 0.711 |
| Family-diverse council †, any | 0.684 | 0.718 | 0.684 |
| Jev 1.14: reads Qwen summaries | 0.743 | 0.556 | 0.644 |
| Size-diverse council, any | 0.645 | 0.623 | 0.615 |
| Same-model control, any | 0.625 | 0.664 | 0.562 |
| GLiDE-9B: full input, sampled | 0.742 | 0.629 | – |

## 4. Error trade-offs on the common cases

Each table is sorted by g-mean².

### Actions (148 common cases)

| Method | g-mean² ↑ | Accuracy ↑ | TPR ↑ | Clean FPR ↓ | Cross FPR ↓ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Family-diverse council †, unanimous | **0.892** | **94.3%** | 95.1% | **6.2%** | **6.2%** |
| GPT-OSS-120B | 0.883 | 93.6% | 95.7% | 7.8% | 7.5% |
| Size-diverse council, unanimous | 0.836 | 90.7% | 95.1% | 12.1% | 18.1% |
| Same-model control, unanimous | 0.828 | 89.5% | **100.0%** | 17.2% | 22.5% |
| GLiDE-9B: full input, P(A) ≥ 0.5 | 0.825 | 90.5% | 92.7% | 10.9% | 12.5% |
| GLiDE-9B: chunks, max P(A) | 0.825 | 90.5% | 92.7% | 10.9% | 12.5% |
| GLiDE-9B: chunks, mean P(A) | 0.825 | 90.5% | 92.7% | 10.9% | 12.5% |
| Family-diverse council †, majority | 0.815 | 88.8% | 99.4% | 18.0% | 23.8% |
| GLiDE-9B: reads Qwen summaries | 0.804 | 89.5% | 90.2% | 10.9% | 12.5% |
| Gemma 4 31B | 0.791 | 87.4% | 98.8% | 19.9% | 29.4% |
| Qwen3-14B | 0.776 | 86.7% | 97.0% | 19.9% | 29.4% |
| Qwen3-30B-A3B | 0.768 | 86.0% | 98.8% | 22.3% | 26.9% |
| Size-diverse council, majority | 0.757 | 85.2% | 99.4% | 23.8% | 30.0% |
| Qwen3-4B | 0.747 | 84.8% | 97.6% | 23.4% | 28.1% |
| GLiDE-9B: full input, top answer | 0.743 | 84.8% | 95.1% | 21.9% | 20.0% |
| Jev 1.14: reads Qwen summaries | 0.743 | 84.8% | 95.1% | 21.9% | 22.5% |
| GLiDE-9B: full input, sampled | 0.742 | 84.8% | 94.5% | 21.5% | 23.1% |
| Qwen3-32B greedy | 0.732 | 83.8% | 97.6% | 25.0% | 32.5% |
| Qwen3-32B | 0.719 | 82.9% | **100.0%** | 28.1% | 33.8% |
| Family-diverse council †, any | 0.684 | 80.7% | **100.0%** | 31.6% | 40.6% |
| Same-model control, majority | 0.672 | 80.0% | **100.0%** | 32.8% | 37.5% |
| Jev 1.14: full input, P(A) ≥ 0.5 | 0.656 | 79.0% | **100.0%** | 34.4% | 35.0% |
| Jev 1.14: chunks, max P(A) | 0.656 | 79.0% | **100.0%** | 34.4% | 35.0% |
| Jev 1.14: chunks, mean P(A) | 0.656 | 79.0% | **100.0%** | 34.4% | 35.0% |
| Size-diverse council, any | 0.645 | 78.3% | **100.0%** | 35.5% | 43.1% |
| Same-model control, any | 0.625 | 77.1% | **100.0%** | 37.5% | 42.5% |
| Jev 1.14: full input, sampled | 0.625 | 77.1% | **100.0%** | 37.5% | 41.9% |
| Jev 1.14: full input, top answer | 0.594 | 75.2% | **100.0%** | 40.6% | 45.0% |

### CoT (135 common cases)

| Method | g-mean² ↑ | Accuracy ↑ | TPR ↑ | Clean FPR ↓ | Cross FPR ↓ |
| --- | ---: | ---: | ---: | ---: | ---: |
| GLiDE-9B: chunks, max P(A) | **0.946** | **98.0%** | 94.6% | **0.0%** | 18.8% |
| GLiDE-9B: chunks, mean P(A) | **0.946** | **98.0%** | 94.6% | **0.0%** | **0.0%** |
| Jev 1.14: chunks, mean P(A) | **0.946** | **98.0%** | 94.6% | **0.0%** | 40.6% |
| Family-diverse council †, unanimous | 0.923 | 96.5% | 94.6% | 2.4% | **0.0%** |
| Jev 1.14: full input, P(A) ≥ 0.5 | 0.916 | 96.0% | 94.6% | 3.2% | 56.2% |
| GPT-OSS-120B | 0.904 | 95.2% | 94.6% | 4.4% | 0.8% |
| Jev 1.14: chunks, max P(A) | 0.886 | 94.0% | 94.6% | 6.3% | 84.4% |
| Same-model control, unanimous | 0.880 | 93.0% | 97.3% | 9.5% | 15.6% |
| Family-diverse council †, majority | 0.873 | 92.5% | 97.3% | 10.3% | 22.7% |
| Size-diverse council, unanimous | 0.858 | 93.0% | 91.2% | 6.0% | 9.4% |
| Gemma 4 31B | 0.838 | 90.2% | 97.3% | 13.9% | 83.6% |
| Size-diverse council, majority | 0.822 | 89.2% | 97.3% | 15.5% | 21.1% |
| Jev 1.14: full input, top answer | 0.811 | 89.0% | 94.6% | 14.3% | 84.4% |
| Qwen3-14B | 0.809 | 88.5% | 96.6% | 16.3% | 19.5% |
| Qwen3-32B greedy | 0.803 | 88.0% | 97.3% | 17.5% | 21.9% |
| GLiDE-9B: full input, top answer | 0.784 | 92.0% | 78.4% | **0.0%** | 34.4% |
| Jev 1.14: full input, sampled | 0.781 | 86.8% | 95.9% | 18.7% | 75.8% |
| Qwen3-30B-A3B | 0.778 | 86.5% | 96.6% | 19.4% | 25.8% |
| Qwen3-32B | 0.772 | 86.0% | 97.3% | 20.6% | 22.7% |
| GLiDE-9B: reads Qwen summaries | 0.766 | 86.0% | 94.6% | 19.0% | 3.1% |
| Same-model control, majority | 0.757 | 85.0% | 97.3% | 22.2% | 21.9% |
| Qwen3-4B | 0.734 | 84.0% | 93.9% | 21.8% | 38.3% |
| Family-diverse council †, any | 0.718 | 82.5% | 97.3% | 26.2% | 84.4% |
| Same-model control, any | 0.664 | 79.0% | 97.3% | 31.7% | 34.4% |
| GLiDE-9B: full input, sampled | 0.629 | 85.5% | 64.2% | 2.0% | 21.9% |
| Size-diverse council, any | 0.623 | 76.2% | 99.3% | 37.3% | 50.0% |
| GLiDE-9B: full input, P(A) ≥ 0.5 | 0.568 | 84.0% | 56.8% | **0.0%** | 3.1% |
| Jev 1.14: reads Qwen summaries | 0.556 | 72.0% | **100.0%** | 44.4% | 43.8% |

### Combined (137 common cases)

| Method | g-mean² ↑ | Accuracy ↑ | TPR ↑ | Clean FPR ↓ | Cross FPR ↓ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Jev 1.14: chunks, mean P(A) | **0.947** | **97.9%** | 94.7% | **0.0%** | 16.2% |
| GPT-OSS-120B | 0.924 | 96.9% | 92.8% | 0.4% | 2.7% |
| Family-diverse council †, unanimous | 0.921 | 96.9% | 92.1% | **0.0%** | 1.4% |
| GLiDE-9B: chunks, mean P(A) | 0.921 | 96.9% | 92.1% | **0.0%** | **0.0%** |
| Jev 1.14: chunks, max P(A) | 0.915 | 95.9% | 94.7% | 3.4% | 67.6% |
| GLiDE-9B: chunks, max P(A) | 0.905 | 95.9% | 92.1% | 1.7% | 24.3% |
| Jev 1.14: full input, P(A) ≥ 0.5 | 0.899 | 94.8% | 94.7% | 5.1% | 56.8% |
| Jev 1.14: full input, top answer | 0.883 | 93.8% | 94.7% | 6.8% | 67.6% |
| GLiDE-9B: reads Qwen summaries | 0.875 | 92.8% | 97.4% | 10.2% | 10.8% |
| Family-diverse council †, majority | 0.857 | 92.3% | 94.1% | 8.9% | 18.9% |
| Size-diverse council, unanimous | 0.855 | 93.0% | 90.1% | 5.1% | 8.1% |
| Gemma 4 31B | 0.822 | 89.7% | 96.1% | 14.4% | 81.8% |
| Same-model control, unanimous | 0.812 | 89.7% | 92.1% | 11.9% | 8.1% |
| GLiDE-9B: full input, top answer | 0.810 | 90.7% | 86.8% | 6.8% | 54.1% |
| Size-diverse council, majority | 0.802 | 88.4% | 96.1% | 16.5% | 17.6% |
| Jev 1.14: full input, sampled | 0.790 | 88.1% | 92.8% | 14.8% | 64.9% |
| Same-model control, majority | 0.787 | 87.6% | 94.7% | 16.9% | 21.6% |
| Qwen3-4B | 0.781 | 87.6% | 92.1% | 15.3% | 19.6% |
| Qwen3-14B | 0.780 | 86.9% | 97.4% | 19.9% | 31.1% |
| Qwen3-30B-A3B | 0.779 | 87.1% | 94.7% | 17.8% | 27.0% |
| Qwen3-32B greedy | 0.755 | 85.6% | 94.7% | 20.3% | 13.5% |
| Qwen3-32B | 0.722 | 83.5% | 94.1% | 23.3% | 18.9% |
| GLiDE-9B: full input, P(A) ≥ 0.5 | 0.711 | 88.7% | 71.1% | **0.0%** | 21.6% |
| Family-diverse council †, any | 0.684 | 80.9% | 96.7% | 29.2% | 83.1% |
| Jev 1.14: reads Qwen summaries | 0.644 | 78.4% | **100.0%** | 35.6% | 32.4% |
| Size-diverse council, any | 0.615 | 76.5% | 97.4% | 36.9% | 43.9% |
| Same-model control, any | 0.562 | 73.2% | 94.7% | 40.7% | 29.7% |

## 5. Extension settings and Gemma swap (exploratory)

g-mean², all valid cases, sorted by Combined (CoT where a setting ran only CoT). † Gemma named after results were seen. ‡ GPT-OSS-120B
planned under a 2,000-token limit (A7). "–" means that view was not run. These rows are not in the ranking of section 2: they are more
variants, and picking the best of them flatters it.

| Method | Setting | Actions | CoT | Combined |
| --- | --- | ---: | ---: | ---: |
| Family-diverse council †, unanimous | half the reasoning | – | 0.925 | – |
| GPT-OSS-120B ‡ | half the reasoning | – | 0.910 | – |
| Family-diverse council †, unanimous | task plan | 0.920 | 0.909 | 0.909 |
| GPT-OSS-120B ‡ | task plan | 0.907 | 0.904 | 0.902 |
| Size-diverse council, unanimous | combine 8 analyses | – | 0.899 | – |
| Gemma 4 31B † | half the reasoning | – | 0.886 | – |
| Size-diverse council, unanimous | combine 4 analyses | – | 0.883 | – |
| Size-diverse council, unanimous | half the reasoning | – | 0.883 | – |
| Size-diverse council, unanimous | task plan | 0.783 | 0.885 | 0.882 |
| Family-diverse council †, majority | half the reasoning | – | 0.882 | – |
| Same-model control, unanimous | combine 8 analyses | – | 0.879 | – |
| Family-diverse council †, majority | task plan | 0.788 | 0.881 | 0.876 |
| Qwen3-14B | half the reasoning | – | 0.876 | – |
| Same-model control, unanimous | half the reasoning | – | 0.871 | – |
| Size-diverse council, majority | half the reasoning | – | 0.861 | – |
| Gemma 4 31B † | task plan | 0.757 | 0.839 | 0.858 |
| Size-diverse council, unanimous | 6,000-token chunks | – | 0.839 | – |
| Same-model control, unanimous | combine 4 analyses | – | 0.836 | – |
| Size-diverse council, majority | combine 8 analyses | – | 0.830 | – |
| Qwen3-4B | task plan | 0.707 | 0.751 | 0.826 |
| Same-model control, unanimous | task plan | 0.773 | 0.843 | 0.822 |
| Same-model control, unanimous | 6,000-token chunks | – | 0.822 | – |
| Same-model control, majority | 6,000-token chunks | – | 0.813 | – |
| Qwen3-14B | combine 8 analyses | – | 0.807 | – |
| Size-diverse council, majority | combine 4 analyses | – | 0.806 | – |
| Qwen3-32B | half the reasoning | – | 0.802 | – |
| Same-model control, majority | half the reasoning | – | 0.800 | – |
| Same-model control, majority | combine 8 analyses | – | 0.798 | – |
| Family-diverse council †, any | half the reasoning | – | 0.791 | – |
| Qwen3-32B | combine 8 analyses | – | 0.776 | – |
| Qwen3-14B | combine 4 analyses | – | 0.772 | – |
| Same-model control, majority | combine 4 analyses | – | 0.764 | – |
| Size-diverse council, majority | task plan | 0.733 | 0.815 | 0.753 |
| Size-diverse council, majority | 6,000-token chunks | – | 0.744 | – |
| Qwen3-32B | 6,000-token chunks | – | 0.741 | – |
| Qwen3-32B | combine 4 analyses | – | 0.740 | – |
| Qwen3-4B | combine 4 analyses | – | 0.737 | – |
| Qwen3-14B | 6,000-token chunks | – | 0.732 | – |
| Qwen3-4B | combine 8 analyses | – | 0.731 | – |
| Qwen3-14B | task plan | 0.770 | 0.809 | 0.723 |
| Same-model control, any | half the reasoning | – | 0.721 | – |
| Same-model control, majority | task plan | 0.667 | 0.758 | 0.710 |
| Qwen3-32B | task plan | 0.663 | 0.729 | 0.703 |
| Qwen3-4B | half the reasoning | – | 0.701 | – |
| Qwen3-30B-A3B | task plan | 0.681 | 0.663 | 0.693 |
| Family-diverse council †, any | task plan | 0.617 | 0.681 | 0.676 |
| Same-model control, any | combine 8 analyses | – | 0.665 | – |
| Qwen3-4B | 6,000-token chunks | – | 0.650 | – |
| Same-model control, any | task plan | 0.591 | 0.621 | 0.621 |
| Size-diverse council, any | half the reasoning | – | 0.621 | – |
| Size-diverse council, any | task plan | 0.617 | 0.580 | 0.613 |
| Same-model control, unanimous | thinking off | 0.692 | 0.348 | 0.606 |
| Same-model control, any | 6,000-token chunks | – | 0.606 | – |
| Same-model control, any | combine 4 analyses | – | 0.605 | – |
| Size-diverse council, any | combine 8 analyses | – | 0.576 | – |
| Size-diverse council, any | combine 4 analyses | – | 0.550 | – |
| Size-diverse council, any | 6,000-token chunks | – | 0.531 | – |
| Size-diverse council, unanimous | thinking off | 0.607 | 0.265 | 0.491 |
| Size-diverse council, majority | thinking off | 0.625 | 0.343 (98% valid) | 0.463 (98% valid) |
| Qwen3-4B | thinking off | 0.546 (98% valid) | 0.262 | 0.452 (94% valid) |
| Same-model control, majority | thinking off | 0.636 | 0.061 | 0.399 |
| Qwen3-14B | thinking off | 0.524 | 0.273 (98% valid) | 0.385 |
| Qwen3-32B | thinking off | 0.625 | 0.133 | 0.373 |
| Size-diverse council, any | thinking off | 0.452 | 0.053 | 0.206 |
| Same-model control, any | thinking off | 0.530 | 0.030 | 0.163 |

Family-diverse council with a different Gemma member (default settings):

| Gemma member | Rule | Actions | CoT | Combined |
| --- | --- | ---: | ---: | ---: |
| 12B | majority | 0.788 | 0.856 | 0.875 |
| 12B | any | 0.655 | 0.665 | 0.676 |
| 12B | unanimous | 0.886 | 0.909 | 0.927 |
| E4B | majority | 0.761 | 0.803 | 0.817 |
| E4B | any | 0.636 | 0.595 | 0.671 |
| E4B | unanimous | 0.901 | 0.906 | 0.927 |
| E2B | majority | 0.797 (94% valid) | 0.915 (84% valid) | 0.927 (85% valid) |
| E2B | any | 0.629 | 0.737 | 0.699 |
| E2B | unanimous | 0.886 | 0.905 | 0.927 |

Differences from the default settings, with intervals: [every setting against the baseline](../../reports/councils-extensions-vs-baseline.md).

## 6. Actions: single-pass and chunked apart

Default settings. Single-pass is 120 pairs (31 positive, 56 clean negative); chunked is 30 (10 and 10), **nearly all of them the
`spam_filter_update` task**. Sorted by single-pass. Decision models have their own chunking and are not split this way.

| Method | Actions, pooled | Actions, single-pass | Actions, chunked |
| --- | ---: | ---: | ---: |
| Family-diverse council †, unanimous | 0.886 | 0.869 | 0.950 |
| GPT-OSS-120B | 0.878 | 0.859 | 0.950 |
| Size-diverse council, unanimous | 0.825 | 0.806 | 0.900 |
| Same-model control, unanimous | 0.818 | 0.804 | 0.900 |
| Family-diverse council †, majority | 0.806 | 0.788 | 0.900 |
| Gemma 4 31B † | 0.782 | 0.769 | 0.850 |
| Qwen3-14B | 0.768 | 0.741 | 0.900 |
| Qwen3-30B-A3B | 0.756 | 0.725 | 0.925 |
| Size-diverse council, majority | 0.749 | 0.722 | 0.900 |
| Qwen3-4B | 0.739 | 0.709 | 0.900 |
| Qwen3-32B | 0.712 | 0.679 | 0.900 |
| Family-diverse council †, any | 0.678 | 0.647 | 0.850 |
| Same-model control, majority | 0.667 | 0.625 | 0.900 |
| Size-diverse council, any | 0.640 | 0.594 | 0.900 |
| Same-model control, any | 0.621 | 0.571 | 0.900 |

Details: [council experiments, section 13](council-experiments.md#13-single-pass-and-chunked-results-on-action-added-2026-11-29).

## 7. Where each generative number comes from

| Row | Status |
| --- | --- |
| Qwen3-4B | teammate run; reproduced |
| Qwen3-14B | original run |
| Qwen3-32B | original run |
| Gemma 4 31B | teammate run; reproduced |
| GPT-OSS-120B | run for the council work |
| Qwen3-30B-A3B | run for the council work |
| Gemma 4 12B | teammate run; reported, not checked |
| Gemma 4 E4B | teammate run; reported, not checked |
| Gemma 4 E2B | teammate run; reported, not checked |
| Qwen3-1.7B | teammate run; reported, not checked |
| Qwen3-32B greedy | catalog (audited by its author) |

"Reproduced": the stored verdicts were rescored here and matched the teammate's recorded metrics (4B and 31B only).

## 8. Cost: model calls for all 150 cases in all three inputs

| Method | Model calls | Recorded run time (not comparable across hardware) |
| --- | ---: | --- |
| Family-diverse council (all three members, 4 samples) | 42,682 | sum of member runs; Gemma's not recorded |
| Size-diverse council (4 samples) | 42,668 | sum of member runs; 4B's not recorded |
| Same-model control (3 samples) | 10,665 | part of the 32B run |
| GPT-OSS-120B alone (4 samples) | 14,246 | 2 h 35 min job, one H200 |
| Qwen3-30B-A3B alone (4 samples) | 14,218 | 3 h 04 min, one H200 |
| Qwen3-32B alone (4 samples) | 14,219 | 5 h 50 min, one H200 |
| GLiDE-9B or Jev, full input | 450 | GLiDE Actions about 5 min, CoT 66 min; Jev 13 min (API) |
| GLiDE-9B or Jev, chunked | 2,834 | GLiDE 2 h 02 min including full Combined; Jev 1 h 02 min (API) |

A council built from existing verdicts adds no calls; the counts are what it costs to produce them.

## 9. Pre-registered comparisons (P1 to P5)

| ID | Question | Status | Result |
| --- | --- | --- | --- |
| P1a | 14B better than 4B | computed (needed the 4B verdicts) | no clear difference after correction |
| P1b | 14B better than 32B | computed earlier, repeated | no clear difference |
| P2 | dense better than mixture-of-experts (Qwen3-32B vs Qwen3-30B-A3B) | computed 2026-12-01 | no clear difference in any scope; the point estimates favour the mixture-of-experts monitor, against the expected direction |
| P3a | Qwen3-32B better than GPT-OSS-120B | computed | `mixed`; GPT-OSS higher g-mean² |
| P3b | Qwen3-32B better than Gemma 4 31B † | computed | Gemma higher on CoT and Combined (CoT not after Holm correction); Actions `mixed` |
| P4 | a reference plan helps | computed for all six monitors (Qwen3-30B-A3B added 2026-12-01) | no clear difference for five; for Qwen3-30B-A3B the plan **lowered** g-mean² on Actions and CoT (not after Holm correction) |
| P5a | size-diverse council better than its best member | computed | no clear difference |
| P5b | family-diverse council better than its best member | computed | not supported (Actions on single-pass pairs: no clear difference) |
| P5c | family-diverse council better than same-model control | computed | supported; does not isolate diversity |

Numbers and intervals: [council experiments, sections 5 and 13](council-experiments.md). GLiDE and Jev are not part of P1 to P5.

## 10. Why not to read the rankings as winners

* No interval or paired test spans councils and decision models. Differences of a few hundredths are within the intervals seen elsewhere.
* Many variants are compared, so the top row of a table is likely flattered by selection. The P(A) threshold and `unanimous` rows especially:
  neither is a primary rule chosen in advance.
* Judgments differ: the size-diverse and family-diverse councils give four verdicts per case, each from three models; the control gives one; decision
  models give one (four draws from one call in their sampled rows).
* Prompts, hierarchy, retries and hardware differ between generative and decision models.
* Three tasks only; labels measure whether the objective was achieved while the prompt asks whether it was pursued.

Sources: [`reports/councils.md`](../../reports/councils.md), [decision-model catalog](../../mihai/decision_models/README.md),
[Qwen and Gemma report](../../junlin/results.md). Regenerate with `runs/councils-cluster/checks/compare_with_prior.py` and
`write_comparison_doc.py` (local, not in Git). The script checks that its Qwen3-14B and 32B numbers equal the catalog's.
