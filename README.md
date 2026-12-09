# Shortest Path Blitz — Adaptive Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kiko719/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/kiko719/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 program that answers single-source shortest path queries on large sparse directed graphs with non-negative integer edge weights — as fast as possible.

- **Competition:** [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
- **Slug:** `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`
- **Entrant:** kiko719

## How it runs

The program reads the single case file from `/input/<id>.in` and writes one answer per query to `/output/<id>.out` (standard input is closed and standard output is not read, so the program uses files only). `main.py` is standard library only.

```sh
python3 main.py
```

## The solver

- **Grouped search:** queries are grouped by source, so each distinct source is searched once, and the search stops as soon as that source's targets are all settled. Repeated `(source, target)` pairs are answered from one search.
- **Adaptive search:** when the largest edge weight is a tiny integer (≤ 64), the search runs Dial's algorithm on cyclic buckets — every queued distance lies within `[cur, cur + wmax]`, so `wmax + 1` buckets suffice and each relaxation is O(1) with no heap. Otherwise it runs a binary-heap Dijkstra. Both use exact integer arithmetic (answers pass 2^53, so no floats anywhere).
- **Cheap resets:** distances live in stamp arrays, so a new source costs no O(N) clearing — this matters on the many-sources tests.
- **Fast paths:** with no edges at all, only `s == t` answers 0 and everything else is -1, with no search; a source with no outgoing edge answers -1 for all its targets.
- **Layout:** the graph is stored once as flat CSR arrays (`head` / `to` / `w`) with local bindings in the hot loops.

## Example output

Input (`ex1-brief.in`):

```
4 4 2
0 1 5
1 2 3
0 2 20
2 3 7
0 3
3 0
```

Output:

```
15
-1
```

Verified against the kit's reference outputs: all four public examples (`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`) match byte for byte, and the solver agrees with an independent per-query Dijkstra on randomized differential tests (zero weights, parallel edges, self-loops, unreachable targets, `s == t`, repeated pairs, weights to 10^12).

## Files

- `main.py` — entry program
- `README.md` — this file
- `LICENSE` — MIT License
