"""Changed settings against the baseline: right sign and size with fake monitors, and refusal of runs that cannot be paired."""

import unittest
from pathlib import Path

from monitor_experiment import compare as cmp
from monitor_experiment import hierarchy as h, runner
from monitor_experiment import spec as sp
from scripts import compare_settings as cs
from tests.support import TempDir, make_project
from tests.test_compare import always_a, always_c, oracle, words
from tests.test_score_councils import COUNCILS


def run(root, registry, name, behaviors, **options):
    spec = sp.parse_spec({"name": name, "monitors": list(behaviors), "rollout_sets": ["original_clean", "main_only_v1"],
                          "grid": {"scope": ["cot"]},
                          "options": {"samples": 3, "chunk_tokens": 250, "single_pass_if_fits": False, "concurrency": 2, **options}})
    return [cmp.Run(runner.run_experiment(spec, registry, Path(root) / "runs", make_complete=lambda m, r: (behaviors[m.name], {}),
                                          count=words, prompts=h.load_prompts(), root=root, progress=lambda *_: None))]


BASE = {"qwen3-4b": oracle, "qwen3-14b": oracle, "qwen3-32b": always_c}


class CompareSettingsTests(unittest.TestCase):
    def test_differences_are_changed_minus_baseline_for_monitors_and_councils(self):
        with TempDir() as root:   # with bins of 3, 4b and 14b now always detect: they gain no recall and lose every negative
            registry = make_project(root)
            base = run(root, registry, "base", BASE)
            changed = run(root, registry, "changed", {**BASE, "qwen3-4b": always_a, "qwen3-14b": always_a}, bin_size=3)
            out = cs.compare_variant("bins", changed, base, registry, COUNCILS, n=50)
            self.assertIn("params.bin_size", out["changed"])
            rows = {r["judge"]: r["differences"] for r in out["rows"]}
            for judge in ("qwen3-14b", "size-diverse, majority"):
                self.assertEqual(rows[judge]["tpr"]["difference"], 0.0, judge)
                self.assertEqual(rows[judge]["tnr_clean"]["difference"], -1.0, judge)
            self.assertEqual(rows["qwen3-32b"]["tpr"]["difference"], 0.0)
            text = cs.markdown({"bootstrap": {"replicates": 50, "seed": 0}, "variants": [out]})
            self.assertIn("`params.bin_size`", text)

    def test_a_run_with_the_baseline_settings_or_another_sample_count_is_refused(self):
        with TempDir() as root:
            registry = make_project(root)
            base = run(root, registry, "base", BASE)
            with self.assertRaisesRegex(cs.sc.CheckFailed, "baseline's own settings"):
                cs.compare_variant("same", run(root, registry, "again", BASE), base, registry, COUNCILS, n=50)
            with self.assertRaisesRegex(cs.sc.CheckFailed, "differ in samples"):
                cs.compare_variant("fewer", run(root, registry, "fewer", BASE, samples=2, bin_size=3), base, registry, COUNCILS, n=50)


if __name__ == "__main__":
    unittest.main()
