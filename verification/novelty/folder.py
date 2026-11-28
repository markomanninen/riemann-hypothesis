#!/usr/bin/env python3
"""Count how many declarations of one folder of the Lean text a theorem rests on.

Usage: python3 -I verification/novelty/folder.py MODULE_PREFIX NAME [NAME ...]

MODULE_PREFIX is the start of a module name, such as Development.WeilBound. A NAME is the full
name of a compiled constant, or the end of one from a dot onwards, as in cone.py of
verification/strategy. Run exact_graph.py of verification/decl-graph first, because this script
reads the graph that it writes.

The script prints the number of source declarations in the modules that start with the prefix.
For each NAME it prints the number of source declarations that the constant rests on, and how
many of them lie in those modules, split by the next part of the module name.
"""
import collections
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "strategy"))
from cone import Graph  # noqa: E402


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    prefix, names = sys.argv[1], sys.argv[2:]
    g = Graph()
    depth = prefix.count(".") + 2
    inside = np.array([m == prefix or m.startswith(prefix + ".") for m in g.modules]) & (g.row >= 0)
    print("%s holds %s source declarations" % (prefix, format(int(inside.sum()), ",")))
    for name in names:
        hits = g.find(name)
        if not hits:
            print("not found  " + name)
            continue
        seen = g.reached(hits[0])
        part = collections.Counter(".".join(g.modules[i].split(".")[:depth]) for i in np.nonzero(seen & inside)[0])
        print("%s rests on %s source declarations, of which %s in %s" % (
            g.names[hits[0]], format(int((seen & (g.row >= 0)).sum()), ","), format(int((seen & inside).sum()), ","), prefix))
        for key in sorted(part):
            print("    %7s  %s" % (format(part[key], ","), key))


main()
