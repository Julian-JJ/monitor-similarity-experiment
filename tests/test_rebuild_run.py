"""Rebuilding a run without its manifest: accepted only when IDs, served model and metrics all agree."""

import json
import unittest
from pathlib import Path

from monitor_experiment import hierarchy as h, runner
from monitor_experiment import spec as sp
from scripts import rebuild_run as rb
from tests.support import TempDir, make_project
from tests.test_compare import oracle

SPEC = {"name": "r", "monitors": ["qwen3-14b"], "rollout_sets": ["original_clean", "main_only_v1"], "grid": {"scope": ["cot"]},
        "options": {"samples": 2, "chunk_tokens": 250, "single_pass_if_fits": False, "concurrency": 2}}


def source_run(root):
    registry = make_project(root)
    spec = sp.parse_spec(SPEC)
    run_dir = runner.run_experiment(spec, registry, Path(root) / "runs", make_complete=lambda m, r: (oracle, {}),
                                    count=lambda t: len(t.split()), prompts=h.load_prompts(), root=root, progress=lambda *_: None)
    runner.score_run(run_dir, registry, bootstrap_n=20)
    log = Path(root) / "server.log"
    log.write_text(json.dumps(["python", "--served-model-name", registry.monitor("qwen3-14b").model_id]) + "\nINFO ready\n")
    return registry, spec, run_dir, log


class RebuildTests(unittest.TestCase):
    def test_a_rebuilt_run_matches_the_source(self):
        with TempDir() as root:
            registry, spec, run_dir, log = source_run(root)
            out = Path(root) / "rebuilt"
            # as on the cluster: the experiment names monitors that the job's pinned registry does not hold
            spec = sp.parse_spec({**SPEC, "monitors": ["not-in-this-registry", "qwen3-14b"]})
            summary = rb.rebuild("qwen3-14b", run_dir / "items.jsonl", registry, spec, root, out, [log])
            self.assertEqual(summary["cells"], 1)
            original = json.loads((run_dir / "manifest.json").read_text())
            rebuilt = json.loads((out / "manifest.json").read_text())
            for key in ("cells", "monitors", "fingerprints", "rollout_sets", "item_ids", "told", "samples"):
                self.assertEqual(rebuilt[key], original[key], key)
            self.assertGreater(rb.check_metrics(out, registry, run_dir / "metrics.csv"), 0)

    def test_different_settings_or_another_served_model_are_refused(self):
        with TempDir() as root:
            registry, spec, run_dir, log = source_run(root)
            changed = sp.parse_spec({**SPEC, "options": {**SPEC["options"], "bin_size": 3}})
            with self.assertRaisesRegex(rb.RebuildError, "recomputed cell IDs"):
                rb.rebuild("qwen3-14b", run_dir / "items.jsonl", registry, changed, root, Path(root) / "a", [log])
            log.write_text(json.dumps(["python", "--served-model-name", "other/model"]) + "\n")
            with self.assertRaisesRegex(rb.RebuildError, "another model"):
                rb.rebuild("qwen3-14b", run_dir / "items.jsonl", registry, spec, root, Path(root) / "b", [log])

    def test_metrics_that_disagree_are_refused(self):
        with TempDir() as root:
            registry, spec, run_dir, log = source_run(root)
            out = Path(root) / "rebuilt"
            rb.rebuild("qwen3-14b", run_dir / "items.jsonl", registry, spec, root, out, [log])
            reference = run_dir / "metrics.csv"
            lines = reference.read_text().splitlines()
            header = lines[0].split(",")
            row = lines[1].split(",")
            row[header.index("value")] = "0.123456"
            reference.write_text("\n".join([lines[0], ",".join(row), *lines[2:]]) + "\n")
            with self.assertRaisesRegex(rb.RebuildError, "differ from the source"):
                rb.check_metrics(out, registry, reference)


if __name__ == "__main__":
    unittest.main()
