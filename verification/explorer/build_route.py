#!/usr/bin/env python3
"""Copy the route of the proof for the Route tab of the explorer.

Usage: python3 -I verification/explorer/build_route.py

The script reads verification/strategy/route.json and the list of claims
verification/strategy/CLAIMS.md and writes data/route.json. It copies the route as it is and adds
from the list of claims the text of every table row and the lists under the tables, so that the
page can show the claim behind each entry. It writes no entry of its own.

Before it writes, it checks the route against the list of claims and against the data of the
landscape, so the page never shows an entry that points nowhere:

  every station, part and the top theorem names a module of the landscape
  every step, term and part names stations that exist
  every tie joins two terms, and the ties form no cycle
  every row number that an entry names is a row of the list of claims, and every
  "list under step N" is a list under the table of step N

Run build_mountain.py first, because the check reads the module names that it writes.
"""
import base64
import datetime
import gzip
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STRATEGY = os.path.join(os.path.dirname(HERE), "strategy")
DOCS = "https://github.com/markomanninen/riemann-hypothesis/blob/main/verification/strategy/"
ROW = re.compile(r"^\| (\d+\.\d+) \| (.*) \|$")
LIST = re.compile(r"^list under step (\d+)$")


def module_names():
    """The module names of the landscape, from the name index that build_mountain.py writes."""
    with open(os.path.join(HERE, "data", "names.gz.txt"), encoding="ascii") as f:
        coded = json.loads(gzip.decompress(base64.b64decode(f.read())))
    names, prev = set(), ""
    for keep, rest in coded:
        prev = prev[:keep] + rest
        names.add(prev)
    return names


def claims():
    """The rows of the list of claims by number, and the lists under its tables by step.

    A row holds the claim, the declarations that state it and how much of the proof was read.
    The list under the table of step N holds what the readings added, one entry per bullet. The
    rows of the supply of the premises are numbered 10, and their list goes under step 10."""
    rows, lists, step, title, item = {}, {}, None, "", None
    with open(os.path.join(STRATEGY, "CLAIMS.md"), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("## "):
                head = line[3:]
                m = re.match(r"Step (\d+), (.*)", head)
                step, title = (int(m.group(1)), m.group(2)) if m else (10 if head.startswith("The supply") else None, head)
                item = None
                continue
            if step is None:
                continue
            m = ROW.match(line)
            if m:
                cells = m.group(2).split(" | ")
                if len(cells) != 4:
                    sys.exit(f"Row {m.group(1)} of CLAIMS.md has {len(cells) + 1} cells, and the script reads five.")
                rows[m.group(1)] = {"says": cells[0], "lean": cells[1], "read": cells[2], "step": step}
                continue
            if line.startswith("- "):
                item = line[2:]
                lists.setdefault(step, {"title": title, "items": []})["items"].append(item)
            elif line.startswith("  ") and item is not None:
                lists[step]["items"][-1] += " " + line.strip()
            elif not line.strip():
                pass
            else:
                item = None
    return rows, lists


def check(route, names, rows, lists):
    faults = []
    stations = {s["id"] for s in route["stations"]}
    terms = {t["id"] for t in route["terms"]}
    parts = {p["id"] for p in route["parts"]}
    places = [("station " + s["id"], s["module"]) for s in route["stations"]]
    places += [("part " + p["id"], p["module"]) for p in route["parts"]] + [("the top theorem", route["top"]["module"])]
    for what, module in places:
        if module not in names:
            faults.append(f"The module of {what}, {module}, is not a module of the landscape.")
    for s in route["stations"]:
        if s["part"] not in parts:
            faults.append(f"Station {s['id']} names the part {s['part']}, which the route lacks.")
    for x in route["steps"] + route["terms"]:
        if x["station"] not in stations:
            faults.append(f"{x.get('id', 'step ' + str(x.get('n')))} names the station {x['station']}, which the route lacks.")
    for p in route["parts"]:
        for s in p["stations"]:
            if s not in stations:
                faults.append(f"Part {p['id']} names the station {s}, which the route lacks.")
    for p in route["premises"]:
        if p["feeds"] not in parts:
            faults.append(f"The premise {p['id']} feeds the part {p['feeds']}, which the route lacks.")
    for t in route["ties"]:
        for end in ("from", "to"):
            if t[end] not in terms:
                faults.append(f"A tie names the term {t[end]}, which the route lacks.")
    entries = route["parts"] + [route["top"]] + route["premises"] + route["terms"] + route["ties"]
    for x in entries:
        for c in x["claims"]:
            m = LIST.match(c)
            if m and int(m.group(1)) not in lists:
                faults.append(f"An entry names the {c}, and CLAIMS.md has no list under that table.")
            elif not m and c not in rows:
                faults.append(f"An entry names the row {c}, and CLAIMS.md has no such row.")
    # The page lays the ties out in layers, which needs them to form no cycle.
    out = {}
    for t in route["ties"]:
        out.setdefault(t["from"], []).append(t["to"])
    state = {}

    def visit(v, trail):
        state[v] = 1
        for w in out.get(v, []):
            if state.get(w) == 1:
                faults.append("The ties form a cycle through " + " and ".join(trail + [w]) + ".")
            elif not state.get(w):
                visit(w, trail + [w])
        state[v] = 2

    for v in terms:
        if not state.get(v):
            visit(v, [v])
    return faults


def main():
    with open(os.path.join(STRATEGY, "route.json"), encoding="utf-8") as f:
        route = json.load(f)
    rows, lists = claims()
    faults = check(route, module_names(), rows, lists)
    if faults:
        sys.exit("The route was not written.\n" + "\n".join(faults))
    out = dict(route)
    out["docs"] = DOCS
    out["built"] = datetime.date.today().isoformat()
    out["rows"] = rows
    out["lists"] = {str(k): v for k, v in sorted(lists.items())}
    path = os.path.join(HERE, "data", "route.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Wrote {os.path.relpath(path)} with {len(route['stations'])} stations, {len(route['terms'])} terms, "
          f"{len(route['ties'])} ties, {len(rows)} rows of the list of claims and {len(lists)} lists under its tables.")


if __name__ == "__main__":
    main()
