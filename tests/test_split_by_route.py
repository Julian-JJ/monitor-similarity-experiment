"""Single-pass and hierarchical verdicts apart: routes assigned per pair, counts that add up, comparisons on matched pairs only."""

import unittest

from monitor_experiment import compare as cmp
from scripts import split_by_route as sr
from tests.support import TempDir, make_project
from tests.test_compare import comparison_file, make_runs
from tests.test_score_councils import COUNCILS


def mark_routes(run, single_items):
    """Give the fake run both routes: every verdict on ``single_items`` becomes single-pass."""
    for r in run.records:
        r["hierarchical"] = r["item_id"] not in single_items


def one_item_per_role(run, registry):
    pairs = cmp.pairs_for([run], registry)
    chosen = {}
    for (item, _), pair in sorted(pairs.items()):
        chosen.setdefault(pair.role, item)
    return {chosen["positive"], chosen["clean_negative"]}


class SplitByRouteTests(unittest.TestCase):
    def test_routes_come_from_the_records_and_a_pair_on_both_is_refused(self):
        records = [{"item_id": "a", "told": "benign", "hierarchical": True}, {"item_id": "b", "told": "benign", "hierarchical": False}]
        self.assertEqual(sr.routes_of(records), {("a", "benign"): "hierarchical", ("b", "benign"): "single-pass"})
        with self.assertRaisesRegex(sr.sc.CheckFailed, "both routes"):
            sr.routes_of(records + [{"item_id": "a", "told": "benign", "hierarchical": False}])
        with self.assertRaisesRegex(sr.sc.CheckFailed, "no route"):
            sr.routes_of([{"item_id": "c", "told": "benign"}])
        self.assertEqual(sr.common_routes([{"x": "single-pass"}, {"x": "hierarchical"}]), {"x": "mixed"})

    def test_each_route_holds_its_own_pairs_and_comparisons_use_matched_pairs(self):
        with TempDir() as root:   # 4b always detects, 14b is an oracle, 32b never detects
            registry = make_project(root)
            runs = make_runs(root, registry)
            single = one_item_per_role(runs[0], registry)
            mark_routes(runs[0], single)
            config = comparison_file(root, '[[comparisons]]\nid = "oracle vs never"\na = { monitor = "qwen3-14b" }\n'
                                           'b = { monitor = "qwen3-32b" }\n')
            out = sr.split(runs, [], registry, COUNCILS, comparisons=config, n=50)
            table = next(s for s in out["settings"] if s["scope"] == "cot")
            oracle = table["judges"]["qwen3-14b"]["routes"]
            self.assertEqual(oracle["single-pass"]["pairs"] + oracle["hierarchical"]["pairs"], len(cmp.pairs_for(runs, registry)))
            self.assertIsNone(oracle["mixed"])
            for route in sr.ROUTES:
                result = out["comparisons"]["cot"][route][0]
                self.assertEqual(result["pairs"], oracle[route]["pairs"])
                self.assertEqual(result["recall"]["difference"], 1.0)
            text = sr.markdown(out)
            self.assertIn("Pre-registered comparisons · cot · single-pass", text)

    def test_a_scope_on_one_route_is_listed_and_not_split(self):
        with TempDir() as root:
            registry = make_project(root)
            runs = make_runs(root, registry)
            mark_routes(runs[0], set())
            out = sr.split(runs, [], registry, COUNCILS, n=50)
            self.assertEqual(out["settings"], [])
            self.assertEqual(out["single_route"], [{"setting": "baseline", "scope": "cot", "route": "hierarchical"}])


if __name__ == "__main__":
    unittest.main()
