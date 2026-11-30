"""The council scorer: right numbers with fake monitors of known behavior, and refusal of unsafe inputs."""

import json
import unittest
from pathlib import Path

from monitor_experiment import compare as cmp
from scripts import score_councils as sc
from tests.support import TempDir, make_project
from tests.test_compare import make_runs

ROOT = Path(__file__).resolve().parents[1]
COUNCILS = ROOT / "configs/councils.toml"


def by_council(out):
    return {e["council"]: e for e in out["scored"]}


def value(entry, rule, metric):
    return entry["rules"][rule]["results"]["pooled"]["metrics"][metric]["value"]


class ScoreCouncilTests(unittest.TestCase):
    def test_each_rule_gives_the_hand_computed_rates(self):
        with TempDir() as root:   # 4b always detects, 14b is an oracle, 32b never detects
            registry = make_project(root)
            out = sc.score_councils(make_runs(root, registry), registry, COUNCILS, n=50)
            council = by_council(out)["size-diverse"]
            # majority follows the oracle; any is always-detect; unanimous is never-detect
            self.assertEqual((value(council, "majority", "tpr"), value(council, "majority", "tnr_clean")), (1.0, 1.0))
            self.assertEqual((value(council, "any", "tpr"), value(council, "any", "tnr_clean")), (1.0, 0.0))
            self.assertEqual((value(council, "unanimous", "tpr"), value(council, "unanimous", "tnr_clean")), (0.0, 1.0))
            self.assertEqual(set(council["vote_splits"]["positive"]), {"2-1-0"})
            self.assertEqual(set(council["vote_splits"]["clean_negative"]), {"1-2-0"})

    def test_the_same_model_control_makes_one_decision_per_pair(self):
        with TempDir() as root:
            registry = make_project(root)
            runs = make_runs(root, registry)
            out = sc.score_councils(runs, registry, COUNCILS, n=50)
            control = by_council(out)["same-model-control"]
            self.assertEqual(control["units"], len(cmp.pairs_for(runs, registry)))
            self.assertEqual(value(control, "majority", "tpr"), 0.0)
            self.assertIn("same-model-control", sc.markdown(out))

    def test_a_council_with_an_absent_member_is_skipped_with_the_reason(self):
        with TempDir() as root:
            registry = make_project(root)
            out = sc.score_councils(make_runs(root, registry), registry, COUNCILS, n=50)
            reasons = [s["reason"] for s in out["skipped"] if s["council"] == "family-diverse"]
            self.assertEqual(reasons, ["no cell for gpt-oss-120b, gemma4-31b"])

    def test_missing_or_duplicated_units_stop_the_council(self):
        with TempDir() as root:
            registry = make_project(root)
            run = make_runs(root, registry)[0]
            original = list(run.records)
            for records, message in ((original[1:], "units missing"), (original + original[:1], "duplicate units")):
                run.records = records
                out = sc.score_councils([run], registry, COUNCILS, n=50)
                self.assertTrue(any(message in s["reason"] for s in out["skipped"]), message)

    def test_a_wrong_served_model_or_changed_collection_stops_the_council(self):
        with TempDir() as root:
            registry = make_project(root)
            run = make_runs(root, registry)[0]
            saved = json.dumps(run.manifest)
            run.manifest["served"] = {"qwen3-32b|default": {"served_model": "other/model"}}
            out = sc.score_councils([run], registry, COUNCILS, n=50)
            self.assertNotIn("same-model-control", by_council(out))
            self.assertTrue(any("is not the registered" in s["reason"] for s in out["skipped"]))
            run.manifest = json.loads(saved)
            run.manifest["rollout_sets"]["original_clean"]["manifest_sha256"] = "0" * 64
            out = sc.score_councils([run], registry, COUNCILS, n=50)
            self.assertEqual(out["scored"], [])


if __name__ == "__main__":
    unittest.main()
