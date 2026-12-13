# Minimum Spanning Tree Blitz solver

Entry for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins".

`main.py` reads an undirected weighted graph from the single `.in` file in the
input directory, then writes the exact total weight of a minimum spanning tree to
the output directory, or `-1` when the graph is disconnected.

Approach: Kruskal with union-find (path halving, union by rank). Edges are packed
into one integer key `(weight << 34) | (vertex_u << 17) | vertex_v` so the sort
compares plain integers instead of tuples; loops are dropped while parsing.
Early exit once `n - 1` edges are merged.

Input and output directories come from `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
when set (local grader), else `/input` and `/output` (server sandbox).

Run locally:

```
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 main.py
```
