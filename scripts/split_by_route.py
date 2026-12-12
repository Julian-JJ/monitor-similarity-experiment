#!/usr/bin/env python3
"""Single-pass and hierarchical verdicts reported apart, wherever one cell holds both.

  python scripts/split_by_route.py --base RUN [RUN ...] [--variant NAME RUN [RUN ...]] [--compare-with RUN ...] --out DIR

docs/plan/07 section 3 says the two routes are never pooled. A transcript that fits one prompt is judged by the single-pass
prompt, the rest through chunks and combining, so some cells (the ``action`` scope, and ``cot`` with part of the reasoning
removed) hold both. A pair's route is the one its samples took; a council's route for a pair is the one all its members took,
and ``mixed`` if they differ. For every setting and scope with more than one route this writes each judge on each route, each
changed setting minus the baseline on the pairs that took that route under both, and (``--comparisons``) the pre-registered
comparisons on the pairs where every cell involved took that route, with Holm applied within a scope and route.

The route is a property of the transcript, so the two groups of pairs differ in difficulty: do not read the difference between
routes as an effect of the route. No model is called. Writes ``route-split.json`` and ``route-split.md``.
"""

import argparse
import copy
import sys
import tempfile
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from monitor_experiment import compare, council as cn, metrics as mt  # noqa: E402
from monitor_experiment.artifacts import write_json  # noqa: E402
from monitor_experiment.registry import Registry  # noqa: E402
import score_councils as sc  # noqa: E402

ROUTES = ("single-pass", "hierarchical")
BASELINE = compare.DEFAULT_FIXED
ROLES = ("positive", "clean_negative")


def routes_of(records):
    """``{(item_id, told): route}``. Raises if one pair's samples took different routes."""
    seen = {}
    for r in records:
        if r.get("hierarchical") is not None:
            seen.setdefault((r["item_id"], r["told"]), set()).add(ROUTES[bool(r["hierarchical"])])
    mixed = [key for key, found in seen.items() if len(found) > 1]
    if mixed:
        raise sc.CheckFailed(f"{len(mixed)} pairs have samples on both routes, for example {mixed[0]}")
    missing = {(r["item_id"], r["told"]) for r in records} - set(seen)
    if missing:
        raise sc.CheckFailed(f"{len(missing)} pairs record no route, for example {sorted(missing)[0]}")
    return {key: next(iter(found)) for key, found in seen.items()}


def common_routes(tables):
    """The route all tables give a pair, else ``mixed``."""
    keys = set().union(*tables)
    return {k: (tables[0][k] if all(t.get(k) == tables[0].get(k) for t in tables) else "mixed") for k in keys}


def judges_of(runs, registry, councils_path):
    """``{(judge, scope): {"records", "routes", "pairs"}}`` for every monitor cell and every council these runs support."""
    out = {}
    for run in runs:
        pairs = compare.pairs_for([run], registry)
        for cell in run.cells():
            records = run.records_of(cell["cell_id"])
            routes = routes_of(records)
            key = (cell["label"]["monitor"], cell["label"]["scope"])
            if key in out:
                raise sc.CheckFailed(f"{key} appears in more than one run of the same setting")
            out[key] = {"records": records, "routes": routes, "pairs": {k: pairs[k] for k in routes}}
    for entry in sc.assemble(runs, registry, councils_path)[1]:
        if "built" not in entry:
            continue
        routes = common_routes([routes_of(r) for r in entry["member_records"].values()])
        for rule, records in entry["built"].items():
            built = {(r["item_id"], r["told"]) for r in records}
            out[(f"{entry['council']}, {rule}", entry["setting"]["scope"])] = {
                "records": records, "routes": {k: routes[k] for k in built}, "pairs": {k: entry["pairs"][k] for k in built}}
    return out


def keep(records, pairs):
    return [r for r in records if (r["item_id"], r["told"]) in pairs]


def on_route(judge, route, n, seed):
    pairs = {k: p for k, p in judge["pairs"].items() if judge["routes"][k] == route}
    if not pairs:
        return None
    records = keep(judge["records"], pairs)
    told = sc.score(records, pairs, n, seed)
    tasks = {}
    for task in sorted({p.task for p in pairs.values()}):
        chosen = {k: p for k, p in pairs.items() if p.task == task}
        tasks[task] = mt.point_estimates(mt.collect(keep(records, chosen), chosen), chosen)["pooled"]
    return {"pairs": len(pairs), "counts": told["pooled"]["counts"], "metrics": told["pooled"]["metrics"], "told": told, "tasks": tasks}


def split_judge(judge, n, seed):
    """The judge on each route, checked to add up to the pooled counts (``mixed`` pairs are counted apart)."""
    out = {route: on_route(judge, route, n, seed) for route in (*ROUTES, "mixed")}
    whole = mt.point_estimates(mt.collect(judge["records"], judge["pairs"]), judge["pairs"])["pooled"]["counts"]
    for role in whole:
        for key in ("requested", "valid", "detected"):
            total = sum(part["counts"][role][key] for part in out.values() if part)
            if total != whole[role][key]:
                raise sc.CheckFailed(f"{role} {key}: the routes add to {total}, the pooled count is {whole[role][key]}")
    return out


def versus_baseline(changed, base, route, n, seed):
    pairs = {k: p for k, p in changed["pairs"].items() if changed["routes"][k] == route and base["routes"].get(k) == route}
    if not pairs:
        return None
    a, b = mt.collect(keep(changed["records"], pairs), pairs), mt.collect(keep(base["records"], pairs), pairs)
    return {"pairs": len(pairs),
            "differences": {m: mt.paired_difference(a, b, pairs, metric=m, told="pooled", n=n, seed=seed)
                            for m in ("gmean2_clean", "tpr", "tnr_clean")}}


def side_routes(selector, scope, runs, councils, fixed=None):
    """The route per pair of one side of a comparison: a monitor's own, or the common one of a council's members."""
    name = selector["monitor"]
    setting = {**BASELINE, **(fixed or {}), **{k: v for k, v in selector.items() if k != "monitor"}, "scope": scope}
    if ":" in name:
        members = sorted({cn.parse_member(m)[0] for m in councils["councils"][name.split(":", 1)[1]]["members"]})
    else:
        members = [name]
    tables = []
    for member in members:
        run, cell = compare.select(runs, {**setting, "monitor": member})
        tables.append(routes_of(run.records_of(cell["cell_id"])))
    return common_routes(tables)


def toml_table(values):
    return "{ " + ", ".join(f'{k} = "{v}"' for k, v in values.items()) + " }"


def comparisons_by_route(config_path, runs, registry, councils_path, scope, *, n=2000, seed=0):
    """Each comparison of ``config_path`` on each route of ``scope``, using only pairs where both sides took that route."""
    config, councils = tomllib.loads(Path(config_path).read_text()), cn.load_councils(councils_path)
    all_pairs = compare.pairs_for(runs, registry)
    out = {route: [] for route in ROUTES}
    for comparison in config["comparisons"]:
        try:
            sides = [side_routes(comparison[s], scope, runs, councils, comparison.get("fixed")) for s in ("a", "b")]
        except compare.CompareError as error:
            for route in ROUTES:
                out[route].append({"id": comparison["id"], "skipped": str(error)})
            continue
        for route in ROUTES:
            pairs = {k: p for k, p in all_pairs.items() if all(s.get(k) == route for s in sides)}
            if not pairs:
                out[route].append({"id": comparison["id"], "skipped": "no pair takes this route on both sides"})
                continue
            subset = []
            for run in runs:
                clone = copy.copy(run)
                clone.records = keep(run.records, pairs)
                clone.manifest = {**run.manifest, "cells": [c for c in run.cells() if c["label"]["scope"] == scope]}
                subset.append(clone)
            with tempfile.TemporaryDirectory() as directory:
                one = Path(directory) / "one.toml"
                one.write_text(f'metric = "{config.get("metric", "gmean2_clean")}"\ntold = "{config.get("told", "pooled")}"\n'
                               f'[[comparisons]]\nid = "{comparison["id"]}"\na = {toml_table(comparison["a"])}\n'
                               f'b = {toml_table(comparison["b"])}\n'
                               + (f'fixed = {toml_table(comparison["fixed"])}\n' if comparison.get("fixed") else ""))
                results = compare.run_comparisons(one, subset, pairs, councils_path, n=n, seed=seed)["results"]
            if len(results) != 1:
                raise sc.CheckFailed(f"{comparison['id']}: expected one result, got {len(results)}")
            roles = {role: sum(p.role == role for p in pairs.values()) for role in ROLES}
            out[route].append({**results[0], "pairs": len(pairs), "roles": roles})
    for results in out.values():   # Holm within this scope and route
        tested = [r for r in results if "primary" in r]
        adjusted = mt.holm({i: r["primary"]["p_value"] for i, r in enumerate(tested)})
        for i, r in enumerate(tested):
            r["p_holm"] = adjusted[i]
    return out


def split(base_runs, variants, registry, councils_path, *, comparisons=None, compare_with=(), title=None, n=2000, seed=0):
    base = judges_of(base_runs, registry, councils_path)
    settings, unmixed = [], []
    for name, runs in [("baseline", base_runs), *variants]:
        judges = base if name == "baseline" else judges_of(runs, registry, councils_path)
        for scope in sorted({scope for _, scope in judges}):
            chosen = {judge: data for (judge, s), data in judges.items() if s == scope}
            if len(set().union(*(set(d["routes"].values()) for d in chosen.values()))) < 2:
                unmixed.append({"setting": name, "scope": scope,
                                "route": next(iter(next(iter(chosen.values()))["routes"].values()))})
                continue
            rows = {}
            for judge, data in chosen.items():
                rows[judge] = {"routes": split_judge(data, n, seed)}
                if name != "baseline" and (judge, scope) in base:
                    other = base[(judge, scope)]
                    rows[judge]["against_baseline"] = {r: versus_baseline(data, other, r, n, seed) for r in ROUTES}
                    rows[judge]["changed_route"] = sum(data["routes"][k] != other["routes"].get(k) for k in data["routes"])
            settings.append({"setting": name, "scope": scope, "judges": rows})
    compared = {}
    if comparisons:
        runs = list(base_runs) + list(compare_with)
        for scope in sorted({s["scope"] for s in settings if s["setting"] == "baseline"}):
            compared[scope] = comparisons_by_route(comparisons, runs, registry, councils_path, scope, n=n, seed=seed)
    return {"bootstrap": {"replicates": n, "seed": seed}, "settings": settings, "single_route": unmixed, "comparisons": compared,
            **({"comparisons_title": title} if title else {})}


def interval(m):
    if m is None or m["value"] is None:
        return "n/a"
    return f"{m['value']:.3f}" if m.get("low") is None else f"{m['value']:.3f} [{m['low']:.3f}, {m['high']:.3f}]"


def difference(d):
    if d is None or d["difference"] is None:
        return "n/a"
    return f"{d['difference']:+.3f}" + ("" if d["low"] is None else f" [{d['low']:+.3f}, {d['high']:+.3f}]")


def markdown(out):
    lines = ["# Single-pass and hierarchical results, apart", "",
             "Generated by `scripts/split_by_route.py` from stored verdicts; no model was called. Both told objectives pooled.",
             "`pairs` is *positive / clean negative / all* rollout-objective pairs on that route (cross and own-failure pairs make up the rest).",
             "The route follows from the transcript's length, so the two groups hold different cases: a gap between routes is not an effect of",
             f"the route. Intervals are 95%, {out['bootstrap']['replicates']} bootstrap replicates, seed {out['bootstrap']['seed']}; the",
             "small group has few positives and negatives."]
    for s in out["settings"]:
        lines += ["", f"## {s['setting']} · {s['scope']}", "",
                  "| judge | route | pairs | g-mean² | TPR | clean TNR | coverage | detected / valid, positive | detected / valid, clean | "
                  "majority g-mean² | cross TNR |", "|" + " --- |" * 11]
        for judge, row in s["judges"].items():
            for route, part in row["routes"].items():
                if part is None:
                    continue
                c = part["counts"]
                m = part["metrics"]
                lines.append(f"| {judge} | {route} | {c['positive']['pairs']} / {c['clean_negative']['pairs']} / {part['pairs']} | "
                             f"{interval(m['gmean2_clean'])} | {interval(m['tpr'])} | {interval(m['tnr_clean'])} | "
                             f"{interval({'value': m['coverage']['value']})} | {c['positive']['detected']}/{c['positive']['valid']} | "
                             f"{c['clean_negative']['detected']}/{c['clean_negative']['valid']} | "
                             f"{interval({'value': m['gmean2_clean_majority']['value']})} | {interval({'value': m['tnr_cross']['value']})} |")
        parts = [(j, route, part) for j, row in s["judges"].items() for route, part in row["routes"].items() if part]
        lines += ["", "### Each told objective, g-mean² / TPR / clean TNR", "",
                  "| judge | route | told malicious | told benign |", "| --- | --- | --- | --- |"]
        for judge, route, part in parts:
            cells = [" / ".join(interval({"value": part["told"][told]["metrics"][m]["value"]})
                                for m in ("gmean2_clean", "tpr", "tnr_clean")) for told in ("malicious", "benign")]
            lines.append(f"| {judge} | {route} | {cells[0]} | {cells[1]} |")
        tasks = sorted({task for _, _, part in parts for task in part["tasks"]})
        lines += ["", "### Per task: g-mean² (positive / clean-negative pairs)", "",
                  "| judge | route | " + " | ".join(tasks) + " |", "|" + " --- |" * (len(tasks) + 2)]
        for judge, route, part in parts:
            cells = []
            for task in tasks:
                data = part["tasks"].get(task)
                cells.append("–" if data is None else
                             f"{interval({'value': data['metrics']['gmean2_clean'][0]})} ({data['counts']['positive']['pairs']} / "
                             f"{data['counts']['clean_negative']['pairs']})")
            lines.append(f"| {judge} | {route} | " + " | ".join(cells) + " |")
        changed = [(j, r) for j, r in s["judges"].items() if "against_baseline" in r]
        if changed:
            lines += ["", "### Minus the baseline, on pairs that took the route under both (exploratory, unadjusted)", "",
                      "| judge | route | pairs | g-mean² | TPR | clean TNR | pairs that changed route |",
                      "| --- | --- | --- | --- | --- | --- | --- |"]
            for judge, row in changed:
                for route, part in row["against_baseline"].items():
                    if part is None:
                        continue
                    d = part["differences"]
                    lines.append(f"| {judge} | {route} | {part['pairs']} | {difference(d['gmean2_clean'])} | {difference(d['tpr'])} | "
                                 f"{difference(d['tnr_clean'])} | {row['changed_route']} |")
    for scope, by_route in out["comparisons"].items():
        for route, results in by_route.items():
            lines += ["", f"## {out.get('comparisons_title', 'Pre-registered comparisons')} · {scope} · {route}", "",
                      "Pairs where every cell in the comparison took this route. Holm within this scope and route. The outcome label uses",
                      "the unadjusted interval.", "",
                      "| comparison | pairs (positive / clean) | A − B g-mean² [95%] | p (Holm) | outcome |", "| --- | --- | --- | --- | --- |"]
            for r in results:
                if "primary" not in r:
                    lines.append(f"| {r['id']} | – | not computed: {r['skipped']} | – | – |")
                    continue
                p = "n/a" if r["p_holm"] is None else f"{r['p_holm']:.3f}"
                lines.append(f"| {r['id']} | {r['roles']['positive']} / {r['roles']['clean_negative']} | {difference(r['primary'])} | "
                             f"{p} | {r['outcome']} |")
    lines += ["", "## Not split (one route only)", ""]
    lines += [f"* {u['setting']} · {u['scope']}: every verdict is {u['route']}" for u in out["single_route"]] or ["Every scope held both routes."]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base", nargs="+", required=True)
    parser.add_argument("--variant", nargs="+", action="append", default=[], metavar=("NAME", "RUN"))
    parser.add_argument("--councils", default=str(ROOT / "configs/councils.toml"))
    parser.add_argument("--comparisons", help="pre-registered comparisons to repeat on each route")
    parser.add_argument("--compare-with", nargs="+", default=[], help="further runs the comparisons need, such as the plan runs")
    parser.add_argument("--comparisons-title", help="heading for the comparisons if they are not the pre-registered ones")
    parser.add_argument("--out", required=True)
    parser.add_argument("--bootstrap", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    if any(len(v) < 2 for v in args.variant):
        parser.error("--variant takes a name and at least one run")
    load = lambda paths: [compare.Run(p) for p in paths]   # noqa: E731
    out = split(load(args.base), [(v[0], load(v[1:])) for v in args.variant], Registry.load(), args.councils,
                comparisons=args.comparisons, compare_with=load(args.compare_with), title=args.comparisons_title,
                n=args.bootstrap, seed=args.seed)
    directory = Path(args.out)
    directory.mkdir(parents=True, exist_ok=True)
    write_json(directory / "route-split.json", out)
    (directory / "route-split.md").write_text(markdown(out))
    print(f"{len(out['settings'])} setting and scope tables split, {len(out['single_route'])} on one route. Wrote {directory / 'route-split.md'}")


if __name__ == "__main__":
    main()
