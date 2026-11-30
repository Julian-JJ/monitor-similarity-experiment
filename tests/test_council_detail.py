"""The detailed council report: per-task counts, secondary metrics and differences, with fake monitors of known behavior."""

import unittest

from scripts import council_detail as cd
from tests.support import TempDir, make_project
from tests.test_compare import make_runs
from tests.test_score_councils import COUNCILS


class CouncilDetailTests(unittest.TestCase):
    def test_counts_by_task_add_up_and_follow_the_monitors_behavior(self):
        with TempDir() as root:   # 4b always detects, 14b is an oracle, 32b never detects
            registry = make_project(root)
            out = cd.detail(make_runs(root, registry), registry, COUNCILS, n=50)
            entry = next(e for e in out["entries"] if e["council"] == "size-diverse")
            never = entry["judges"]["qwen3-32b alone"]
            self.assertEqual(never["told"]["pooled"]["counts"]["positive"]["detected"], 0)
            self.assertEqual(sum(t["counts"]["positive"]["valid"] for t in never["tasks"].values()),
                             never["told"]["pooled"]["counts"]["positive"]["valid"])
            majority = entry["judges"]["council, majority"]["told"]["pooled"]["metrics"]
            self.assertEqual((majority["tpr_majority"][0], majority["tnr_clean_majority"][0]), (1.0, 1.0))
            # the majority follows the oracle, which is also the best member: no difference anywhere it is defined
            differences = entry["comparisons"]["best member (qwen3-14b)"]
            self.assertEqual({d["difference"] for d in differences.values() if d["difference"] is not None}, {0.0})
            text = cd.markdown(out)
            self.assertIn("Confusion counts", text)
            self.assertIn("Per task", text)

    def test_the_same_model_control_has_no_best_member_comparison(self):
        with TempDir() as root:
            registry = make_project(root)
            out = cd.detail(make_runs(root, registry), registry, COUNCILS, n=50)
            control = next(e for e in out["entries"] if e["council"] == "same-model-control")
            self.assertEqual(control["comparisons"], {})


if __name__ == "__main__":
    unittest.main()
