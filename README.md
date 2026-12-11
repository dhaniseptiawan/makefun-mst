[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dhaniseptiawan/makefun-mst/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dhaniseptiawan/makefun-mst/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Bounty page: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

# Minimum Spanning Tree Blitz — Fastest Python Solver

An exact minimum spanning tree solver in pure Python 3.13, standard
library only. It reads one undirected weighted graph and writes the
total weight of its minimum spanning tree, or `-1` when the graph is
not connected (a single vertex is connected, answer `0`).

## How to run

```sh
python3 main.py
```

In grading, the program reads the single `<id>.in` file from `/input`
and writes the answer to `/output/<id>.out` — standard input is closed
and standard output is not read there, so the file mode takes priority
whenever `/input` holds exactly one `.in` file. Locally you can also
pipe a graph on standard input and the answer comes back on standard
output, or point `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` at test
folders.

## Input / output

- Input: first line `n m`, then `m` lines `u v w` (vertices numbered
  `0` to `n - 1`, `0 <= w < 2**62`). Loops and repeated edges may
  occur; `m` may be `0`.
- Output: one line, the exact MST total weight, or `-1`. The total can
  pass 2**63, so all arithmetic is exact Python `int` — weights are
  never read or ordered as floats, and nothing is truncated to 32 or
  53 bits.

## Algorithm

Kruskal's algorithm with union-find:

- **Parse** — the whole file is read as bytes and all integers are
  converted in one lazy C-level pass (`map(int, data.split())`),
  with no intermediate list of all ints built.
- **Sort** — edges are stored as `(weight, u, v)` tuples so a plain
  `list.sort()` orders by weight with no key function.
- **Union-find** — iterative find with path halving and union by size
  (no recursion, so long chains cannot hit the recursion limit). Loops
  are skipped naturally because both ends already share a root.
- **Early exits** — `n == 1` answers `0` at once, and `m < n - 1`
  answers `-1` without sorting, since no tree on `n` vertices can
  exist. The scan also stops as soon as `n - 1` tree edges are taken.

## Local results

All 7 public examples pass the kit's own scorer (`passed: 1`,
`score: 100`, 7/7), including the practice test
(17,600 vertices, 50,600 edges) in ~0.13 s. A synthetic worst-size
graph (50,000 vertices, 100,000 edges, weights up to 2**62) solves in
~0.23 s connected and ~0.23–0.32 s disconnected, verified against an
independent Prim implementation — well inside the hidden tests'
1.05–1.28 s caps.
