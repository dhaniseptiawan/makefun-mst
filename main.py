#!/usr/bin/env python3
"""Minimum spanning tree solver: exact MST total weight, or -1.

Modes (see RULES.txt):
  * grading: /input holds exactly one <id>.in -> answer goes to
    /output/<id>.out (stdin is closed and stdout is not read there,
    so this mode takes priority whenever /input holds one .in file)
  * sample check: otherwise stdin is read and the answer is printed
    on stdout

Input: first line n m, then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Output: one line, the MST total weight, or -1 when
the graph is not connected (a single vertex is connected, answer 0).
The total can pass 2**63, so all arithmetic is exact Python int.
"""

import os
import sys


def solve(data):
    """Parse one graph (bytes) and return the answer line."""
    # Lazy map: no intermediate list of all ints is built, only the
    # token list from split() and the edge tuples.
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    if n == 1:
        # A single vertex is connected; every edge is a loop.
        return "0\n"
    if m < n - 1:
        # A tree on n vertices needs n - 1 edges; fewer cannot connect.
        return "-1\n"
    # (weight, u, v) so a plain sort orders by weight first.
    edges = [(w, u, v) for u, v, w in zip(it, it, it)]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Find with path halving, inlined to avoid call overhead.
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if ru != v:
            # Union by size; attach the smaller tree under the larger.
            if size[ru] < size[v]:
                ru, v = v, ru
            parent[v] = ru
            size[ru] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    if taken != need:
        return "-1\n"
    return str(total) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    ins = [nm for nm in names if nm.endswith(".in")]
    if len(ins) == 1:
        name = ins[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
        result = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "wb") as fh:
            fh.write(result.encode())
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
