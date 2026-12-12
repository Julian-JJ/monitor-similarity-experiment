#!/usr/bin/env bash
# The pilot gate as a job, so that a full run can start without anyone watching: succeeds only if the pilot judged every planned unit
# and at least 90% of the verdicts are valid (docs/plan/07-design-decisions.md 2.6). Reads no labels. Submit with
# --dependency=afterok:<pilot job> --kill-on-invalid-dep=yes, and make the full run depend afterok on this job.
#   RUN=$EXT/runs/<monitor>/<pilot name> UNITS=36 sbatch ... mihai/cluster/pilot_gate.sbatch
set -euo pipefail
ME="${ME:-/nfs/roberts/project/cpsc4880/cpsc4880_as4833}"
ANALYSIS_PY="${ANALYSIS_PY:-$ME/envs/monitor-analysis/bin/python}"
: "${RUN:?set RUN to the pilot run directory}"
UNITS="${UNITS:-36}"
PYTHONDONTWRITEBYTECODE=1 "$ANALYSIS_PY" -I -c '
import json, sys
rows = [json.loads(line) for line in open(sys.argv[1] + "/items.jsonl") if line.strip()]
units, wanted = len(rows), int(sys.argv[2])
valid = sum(r["status"] == "complete" for r in rows)
passed = units == wanted and valid >= 0.9 * wanted
verdict = "PASS" if passed else "FAIL"
print(f"pilot gate: {valid} valid of {units} judged, {wanted} planned: {verdict}")
sys.exit(0 if passed else 1)
' "$RUN" "$UNITS"
