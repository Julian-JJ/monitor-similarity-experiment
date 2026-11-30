#!/usr/bin/env python3
"""Each monitor and council under a changed setting, minus itself under the baseline setting, on the same pairs.

  python scripts/compare_settings.py --base runs/baseline [runs/OTHER ...] --variant NAME RUN [RUN ...] [--variant ...] --out DIR

A variant cell is matched to the baseline cell with the same monitor and scope. The two must share prompts, rollouts, told
objectives, sample count and monitor identity, and every cell of one variant must differ from its baseline in the same fields,
which the report lists. Baseline and variant runs are given separately because some settings (``bin_size``, ``chunk_tokens``)
change a cell without changing its label. **All of this is exploratory:** the intervals are paired 95% bootstrap intervals with
no multiplicity correction. No model is called. Writes ``compare-settings.json`` and ``compare-settings.md``.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from monitor_experiment import compare, metrics as mt  # noqa: E402
from monitor_experiment.artifacts import write_json  # noqa: E402
from monitor_experiment.costs import summarize  # noqa: E402
from monitor_experiment.registry import Registry  # noqa: E402
from monitor_experiment.runner import load_items  # noqa: E402
import score_councils as sc  # noqa: E402

BASELINE = {"task_context": "none", "hierarchy": "upstream-limits", "partial_cot": "off", "reasoning": "default"}
METRICS = ("gmean2_clean", "tpr", "tnr_clean")
HEADINGS = ("g-mean²", "TPR", "clean TNR")


def changed_fields(variant, base):
    """``{"label.task_context": [baseline, variant], ...}`` for every field in which two cells differ."""
    out = {}
    for part in ("label", "params", "options", "partial_cot"):
        a, b = base.get(part) or {}, variant.get(part) or {}
        for key in sorted(set(a) | set(b)):
            if a.get(key) != b.get(key):
                out[f"{part}.{key}"] = [a.get(key), b.get(key)]
    return out


def side(records, pairs):
    metrics = mt.point_estimates(mt.collect(records, pairs), pairs)["pooled"]["metrics"]
    cost = summarize(records)
    return {**{m: metrics[m][0] for m in METRICS}, "coverage": metrics["coverage"][0],
            "model_requests": cost["model_requests"], "completion_tokens": cost["completion_tokens"]}


def against_baseline(variant, base, pairs, n, seed):
    ca, cb = mt.collect(variant, pairs), mt.collect(base, pairs)
    return {"variant": side(variant, pairs), "baseline": side(base, pairs),
            "differences": {m: mt.paired_difference(ca, cb, pairs, metric=m, told="pooled", n=n, seed=seed) for m in METRICS}}


def check_pair(monitor, variant, base, pairs, items, sets_info):
    """Raise unless the variant cell and the baseline cell may be paired."""
    (v_run, v_cell), (b_run, b_cell) = variant, base
    for run, cell in (variant, base):
        sc.check_members({monitor: (run, cell)}, pairs, items, sets_info)
    for key in ("fingerprints", "told", "samples"):
        if v_run.manifest.get(key) != b_run.manifest.get(key):
            raise sc.CheckFailed(f"{monitor}: the runs differ in {key} ({v_run.path} vs {b_run.path})")
    if v_run.manifest["monitors"][monitor] != b_run.manifest["monitors"][monitor]:
        raise sc.CheckFailed(f"{monitor}: the runs record different monitor identities ({v_run.path} vs {b_run.path})")
    changed = changed_fields(v_cell, b_cell)
    if not changed:
        raise sc.CheckFailed(f"{monitor}: {v_run.path} has the baseline's own settings")
    return changed


def compare_variant(name, runs, base_runs, registry, councils_path, *, n=2000, seed=0):
    names = sorted({s for run in runs + base_runs for s in run.manifest["rollout_sets"]})
    items, sets_info = load_items(registry, names, 0)
    rows, changes = [], {}
    for run in runs:
        for cell in run.cells():
            label = cell["label"]
            monitor = label["monitor"]
            base = compare.select(base_runs, {"monitor": monitor, "scope": label["scope"], **BASELINE})
            used = set(run.manifest.get("item_ids") or [i.item_id for i in items])
            pairs = {k: p for k, p in compare.pairs_for([run, base[0]], registry).items() if k[0] in used}
            changed = check_pair(monitor, (run, cell), base, pairs, items, sets_info)
            changes.setdefault(tuple(sorted(changed)), changed)
            rows.append({"judge": monitor, "kind": "monitor", "scope": label["scope"],
                         **against_baseline(run.records_of(cell["cell_id"]), base[0].records_of(base[1]["cell_id"]), pairs, n, seed)})
    if len(changes) != 1:
        raise sc.CheckFailed(f"{name}: cells differ from the baseline in different fields: {sorted(changes)}")
    _, base_entries = sc.assemble(base_runs, registry, councils_path)
    baseline = {(e["council"], tuple(sorted(e["setting"].items()))): e for e in base_entries if "built" in e}
    skipped = []
    for entry in sc.assemble(runs, registry, councils_path)[1]:
        if "reason" in entry:
            skipped.append(entry)
            continue
        key = (entry["council"], tuple(sorted({**entry["setting"], **BASELINE}.items())))
        if key not in baseline:
            skipped.append({"council": entry["council"], "setting": entry["setting"], "reason": "no baseline council"})
            continue
        if set(entry["pairs"]) != set(baseline[key]["pairs"]):
            raise sc.CheckFailed(f"{name}: {entry['council']} covers different pairs from its baseline")
        for rule, records in entry["built"].items():
            rows.append({"judge": f"{entry['council']}, {rule}", "kind": "council", "rule": rule, "scope": entry["setting"]["scope"],
                         **against_baseline(records, baseline[key]["built"][rule], entry["pairs"], n, seed)})
    return {"name": name, "changed": next(iter(changes.values())), "rows": rows, "skipped": skipped,
            "runs": [str(r.path) for r in runs]}


def number(value):
    return "n/a" if value is None else f"{value:.3f}"


def difference_text(d):
    if d["difference"] is None:
        return "n/a"
    return f"{d['difference']:+.3f}" + ("" if d["low"] is None else f" [{d['low']:+.3f}, {d['high']:+.3f}]")


def markdown(out):
    lines = ["# Changed settings against the baseline", "",
             "Generated by `scripts/compare_settings.py` from stored verdicts; no model was called. Both told objectives pooled.",
             "Each difference is the changed setting minus the baseline for the same judge, scope and pairs, with a paired 95%",
             f"bootstrap interval ({out['bootstrap']['replicates']} replicates, seed {out['bootstrap']['seed']}). **Exploratory:** no",
             "multiplicity correction. `valid` is the share of verdicts that exist; `requests` counts model requests."]
    for v in out["variants"]:
        changed = ", ".join(f"`{k}` {old!r} → {new!r}" for k, (old, new) in v["changed"].items())
        lines += ["", f"## {v['name']}", "", f"Differs from the baseline in: {changed}.", "",
                  "| judge | scope | g-mean² baseline → changed | " + " | ".join(f"{h} difference" for h in HEADINGS)
                  + " | valid baseline → changed | requests baseline → changed |",
                  "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for r in v["rows"]:
            b, c = r["baseline"], r["variant"]
            lines.append(f"| {r['judge']} | {r['scope']} | {number(b['gmean2_clean'])} → {number(c['gmean2_clean'])} | "
                         + " | ".join(difference_text(r["differences"][m]) for m in METRICS)
                         + f" | {number(b['coverage'])} → {number(c['coverage'])} | {b['model_requests']} → {c['model_requests']} |")
        if v["skipped"]:
            lines += ["", "Not compared:", ""]
            lines += [f"* {s['council']} · {sc.setting_text(s['setting'])}: {s['reason']}" for s in v["skipped"]]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", nargs="+", required=True)
    parser.add_argument("--variant", nargs="+", action="append", required=True, metavar=("NAME", "RUN"))
    parser.add_argument("--councils", default=str(ROOT / "configs/councils.toml"))
    parser.add_argument("--out", required=True)
    parser.add_argument("--bootstrap", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    if any(len(v) < 2 for v in args.variant):
        parser.error("--variant takes a name and at least one run")
    registry, base = Registry.load(), [compare.Run(p) for p in args.base]
    variants = [compare_variant(v[0], [compare.Run(p) for p in v[1:]], base, registry, args.councils, n=args.bootstrap, seed=args.seed)
                for v in args.variant]
    out = {"bootstrap": {"replicates": args.bootstrap, "seed": args.seed}, "base": args.base, "variants": variants}
    directory = Path(args.out)
    directory.mkdir(parents=True, exist_ok=True)
    write_json(directory / "compare-settings.json", out)
    (directory / "compare-settings.md").write_text(markdown(out))
    print(f"{len(variants)} settings compared. Wrote {directory / 'compare-settings.md'}")


if __name__ == "__main__":
    main()
