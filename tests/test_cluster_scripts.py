"""Smoke checks on the cluster scripts: they cannot be run without Slurm and GPUs, but their syntax and safety properties can be."""

import re
import subprocess
import unittest
import json
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = {name: ROOT / "mihai/cluster" / name for name in ("setup_cluster.sh", "run_controls.sbatch", "run_monitor.sbatch", "sync_to_cluster.sh", "download_monitor.sbatch", "run_councils.sbatch", "rebuild_member_runs.sbatch", "submit_council_ext.sh", "score_gemma_swap.sbatch", "pilot_gate.sbatch")}
SCRIPTS["submit_qwen_gemma_baselines.sh"] = ROOT / "junlin/submit_qwen_gemma_baselines.sh"
for name in ("setup.sh", "setup.sbatch", "run.sh", "retry.sh", "repair_gemma.sbatch", "run_monitor.sbatch", "download_monitor.sbatch"):
    SCRIPTS[name] = ROOT / "junlin" / name
SCRIPTS["serve_with_cuda.sh"] = ROOT / "junlin/serve_with_cuda.sh"
WRITES = re.compile(r"(?:>>?\s*|\bmkdir(?:\s+-p)?\s+|\bln\s+-s\s+\S+\s+|\bcp\s+\S+\s+|\btee(?:\s+-a)?\s+|--out(?:put)?\s+|--cache-dir\s+)\"?\$SHARED")


class ScriptTests(unittest.TestCase):
    def test_every_script_parses_as_bash(self):
        for name, path in SCRIPTS.items():
            result = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, f"{name}: {result.stderr}")

    def test_scripts_fail_fast_and_are_executable(self):
        for name, path in SCRIPTS.items():
            text = path.read_text()
            self.assertIn("set -euo pipefail", text, name)
            self.assertTrue(path.stat().st_mode & 0o100, f"{name} is not executable")

    def test_nothing_is_ever_written_under_the_teammates_directory(self):
        for name, path in SCRIPTS.items():
            for number, line in enumerate(path.read_text().splitlines(), 1):
                if line.lstrip().startswith("#"):
                    continue
                self.assertIsNone(WRITES.search(line), f"{name}:{number} writes under $SHARED: {line.strip()}")

    def test_the_default_output_directory_is_the_users_own_not_the_teammates(self):
        for name, path in SCRIPTS.items():
            if name in ("setup.sh", "setup.sbatch", "run.sh", "retry.sh", "repair_gemma.sbatch", "serve_with_cuda.sh"):
                continue  # The helper discovers the current account and saves it; wrappers load that configuration.
            defaults = re.findall(r'ME="\$\{ME:-([^}]+)\}"', path.read_text())
            self.assertEqual(defaults, ["/nfs/roberts/project/cpsc4880/cpsc4880_as4833"], name)

    def test_the_control_job_protects_the_identity_of_the_cached_batch(self):
        text = SCRIPTS["run_controls.sbatch"].read_text()
        self.assertIn("verify-checkout", text)                   # same commit, unmodified, same implementation hash
        self.assertIn('EXPECTED_COMMIT="${EXPECTED_COMMIT:-5dc0417}"', text)
        self.assertIn("flock -n 9", text)                          # one pipeline at a time
        self.assertIn("run_pairs.py", text)                        # one process per pair, so a failed sample does not end a block
        self.assertNotIn("worker_pids", text, "block workers lose the rest of a block when one sample fails")
        self.assertIn('PARALLEL="${PARALLEL:-8}"', text)
        self.assertIn("--max-model-len \"$MAX_MODEL_LEN\" --yarn-factor \"$YARN_FACTOR\"", text)
        self.assertIn("MAX_MODEL_LEN=131072", text)
        self.assertIn("--tensor-parallel-size 1", text)
        self.assertIn("trap cleanup EXIT", text)
        self.assertNotIn("share_outputs", text, "the original's permission changes for teammates are not wanted here")

    def test_the_monitor_job_runs_one_monitor_and_scores_and_records_the_gpu(self):
        text = SCRIPTS["run_monitor.sbatch"].read_text()
        for needle in ("--monitor \"$MONITOR\"", "--base-url", "--gpu \"$GPU_LABEL\"", "--job-id \"$JOB\"", "--score", "serve_monitor.py",
                       ': "${MONITOR:?', "trap cleanup EXIT"):
            self.assertIn(needle, text)
        self.assertIn('flock -n 9', text)
        self.assertEqual(text.count('"${registry_args[@]}"'), 3,
                         "cache import, server and runner must use the same pinned registry")
        self.assertIn('if [[ "$MONITOR" == gemma4-* ]]; then', text)
        self.assertLess(text.index('    configure_monitor_cuda'), text.index('setsid "$SERVING_PY"'))
        self.assertIn('"$MONITOR_NVCC_VERSION" "$CUDA_HOME"', text)

    def test_the_port_precheck_tolerates_time_wait_sockets_from_a_previous_server(self):
        """A job submitted right after another ended on the same node failed because the check bound without SO_REUSEADDR."""
        for name in ("run_controls.sbatch", "run_monitor.sbatch"):
            self.assertIn("SO_REUSEADDR", SCRIPTS[name].read_text(), name)

    def test_the_sync_script_records_which_code_it_copied(self):
        text = SCRIPTS["sync_to_cluster.sh"].read_text()
        self.assertIn(".sync-commit.json", text)
        self.assertIn("git rev-parse HEAD", text)
        self.assertIn("--exclude .git", text)
        self.assertIn("--exclude cache", text)

    def test_setup_keeps_the_checkout_clean_and_verifies_it(self):
        text = SCRIPTS["setup_cluster.sh"].read_text()
        self.assertIn("verify-checkout", text)
        self.assertIn('ln -s "$ME/$name" "$CHECKOUT/$name"', text)
        self.assertIn("models cache", text)                        # only these git-ignored links are added to the checkout



class PilotGateTests(unittest.TestCase):
    def run_gate(self, statuses, planned):
        with tempfile.TemporaryDirectory() as run:
            (Path(run) / "items.jsonl").write_text("".join(json.dumps({"status": s}) + "\n" for s in statuses))
            env = {**os.environ, "RUN": run, "UNITS": str(planned), "ANALYSIS_PY": sys.executable}
            return subprocess.run(["bash", str(SCRIPTS["pilot_gate.sbatch"])], capture_output=True, text=True, env=env)

    def test_the_gate_needs_every_unit_and_ninety_percent_valid(self):
        passed = self.run_gate(["complete"] * 9 + ["invalid"], 10)
        self.assertEqual((passed.returncode, "PASS" in passed.stdout), (0, True), passed.stderr)
        for statuses, planned in ((["complete"] * 8 + ["invalid"] * 2, 10), (["complete"] * 9, 10)):
            failed = self.run_gate(statuses, planned)
            self.assertEqual((failed.returncode, "FAIL" in failed.stdout), (1, True), failed.stderr)


if __name__ == "__main__":
    unittest.main()
