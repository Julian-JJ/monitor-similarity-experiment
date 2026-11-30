#!/usr/bin/env python3
"""Rebuild a run directory for one monitor when its verdicts are readable but its ``manifest.json`` is not.

  python scripts/rebuild_run.py --monitor gemma4-31b --items THEIR_RUN/items.jsonl --registry-dir THEIR_PINNED_REGISTRY \
      --experiment configs/experiments/qwen-gemma-baseline.toml --server-logs LOG [LOG ...] \
      --reference-metrics THEIR_RUN/metrics.csv --out runs/rebuilt/gemma4-31b

A cell ID is a hash of the monitor's identity (including its pinned revision), the axes, parameters, options and the prompt,
tool-list, objective and tokenizer fingerprints. The rebuild is accepted only if the IDs recomputed from this checkout are
exactly the IDs on the stored verdicts, every server log names the registered model, and rescoring against the local
collections reproduces the source run's recorded metric values. Sources are only read.
"""

import argparse
import csv
import dataclasses
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from monitor_experiment import spec as sp  # noqa: E402
from monitor_experiment.artifacts import write_json  # noqa: E402
from monitor_experiment.registry import Registry  # noqa: E402
from monitor_experiment.runner import SCHEMA_VERSION, fingerprints_for, load_items, now, read_jsonl, score_run  # noqa: E402


class RebuildError(ValueError):
    pass


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def served_names(log_paths):
    """``{log: served model name}`` from the command line ``serve_monitor.py`` prints first into each server log."""
    out = {}
    for path in log_paths:
        for line in Path(path).read_text(errors="replace").splitlines():
            if line.startswith("[") and "--served-model-name" in line:
                command = json.loads(line)
                out[str(path)] = command[command.index("--served-model-name") + 1]
                break
    return out


def rebuild(monitor_name, items_path, registry, spec, root, out, server_logs):
    monitor = registry.monitor(monitor_name)
    prints = fingerprints_for(registry, root)
    if monitor_name not in spec.monitors:
        raise RebuildError(f"The experiment has no cell for {monitor_name}")
    # A job's pinned registry holds only its own monitor, so expand the experiment for that monitor alone.
    cells = sp.expand(dataclasses.replace(spec, monitors=type(spec.monitors)([monitor_name])), registry, prints)
    expected = {c.cell_id for c in cells}
    lines = [line for line in Path(items_path).read_text().splitlines() if line.strip()]
    kept = [line for line in lines if json.loads(line)["cell_id"] in expected]
    found = {json.loads(line)["cell_id"] for line in kept}
    if found != expected:
        raise RebuildError(f"{monitor_name}: only {len(found)} of {len(expected)} recomputed cell IDs appear in {items_path}; the "
                           "revision, prompts, tokenizer or settings differ from the ones that produced the verdicts")
    served = served_names(server_logs)
    if not served:
        raise RebuildError(f"{monitor_name}: no server log records a served model name")
    wrong = {log: name for log, name in served.items() if name != monitor.model_id}
    if wrong:
        raise RebuildError(f"{monitor_name}: server logs name another model: {wrong}")
    items, sets_info = load_items(registry, spec.rollout_sets, spec.options["item_limit"])
    out = Path(out)
    if out.exists():
        raise RebuildError(f"{out} already exists")
    out.mkdir(parents=True)
    (out / "items.jsonl").write_text("".join(line + "\n" for line in kept))
    manifest = {"schema_version": SCHEMA_VERSION, "name": spec.name,
                "cells": [{"cell_id": c.cell_id, "label": c.label, "params": c.params, "options": c.options,
                           "partial_cot": c.partial_cot, "relation_to_actor": monitor.relation_to(registry.actor)} for c in cells],
                "monitors": {monitor_name: monitor.identity()},
                "served": {f"{monitor_name}|{reasoning}": {"served_model": monitor.model_id}
                           for reasoning in sorted({c.label["reasoning"] for c in cells})},
                "actor": registry.actor.__dict__, "rollout_sets": sets_info, "told": list(spec.told),
                "samples": spec.options["samples"], "fingerprints": prints, "item_ids": sorted(i.item_id for i in items),
                "sessions": [],
                "reconstructed": {"at": now(), "reason": "source manifest.json not readable by this account",
                                  "source_items": str(items_path), "source_items_sha256": file_hash(items_path),
                                  "server_logs": served,
                                  "note": "rollout_sets hashes are those of the collections read at reconstruction time"}}
    write_json(out / "manifest.json", manifest)
    return {"cells": len(cells), "units": len(kept), "server_logs": len(served)}


def check_metrics(run_dir, registry, reference_csv, *, bootstrap_n=20):
    """Rescore the rebuilt run and require the source's recorded point values. Returns how many were compared."""
    score_run(run_dir, registry, bootstrap_n=bootstrap_n)

    def values(path):
        with Path(path).open(newline="") as stream:
            return {(r["cell_id"], r["told"], r["metric"]): r["value"] for r in csv.DictReader(stream)}

    mine, theirs = values(Path(run_dir) / "metrics.csv"), values(reference_csv)
    missing = [key for key in mine if key not in theirs]
    if missing:
        raise RebuildError(f"The reference metrics lack {len(missing)} values, for example {missing[0]}")
    different = [(key, mine[key], theirs[key]) for key in mine
                 if mine[key] != theirs[key] and (not mine[key] or not theirs[key] or abs(float(mine[key]) - float(theirs[key])) > 1e-9)]
    if different:
        raise RebuildError(f"{len(different)} metric values differ from the source run, for example {different[0]}")
    return len(mine)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--monitor", required=True)
    parser.add_argument("--items", required=True)
    parser.add_argument("--registry-dir", required=True, help="the job's pinned registry (monitors.toml, rollout_sets.toml)")
    parser.add_argument("--experiment", required=True)
    parser.add_argument("--server-logs", nargs="+", required=True)
    parser.add_argument("--reference-metrics", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    registry = Registry.load(config_dir=args.registry_dir)
    summary = rebuild(args.monitor, args.items, registry, sp.load_spec(args.experiment), ROOT, args.out, args.server_logs)
    compared = check_metrics(args.out, registry, args.reference_metrics)
    write_json(Path(args.out) / "rebuild-check.json", {**summary, "metric_values_matched": compared,
                                                        "reference_metrics_sha256": file_hash(args.reference_metrics)})
    print(f"{args.monitor}: {summary['cells']} cell IDs matched, {summary['units']} units, {summary['server_logs']} server logs "
          f"name the model, {compared} metric values equal the source run. Wrote {args.out}")


if __name__ == "__main__":
    main()
