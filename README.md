# u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/brendley224der/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/brendley224der/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A pure-stdlib Python 3.13 program that answers single-source shortest path queries on large sparse directed graphs with non-negative integer edge weights, for make.fun's "Shortest Path Blitz: Fastest Solver Wins" bounty.

## How it works

- **Dijkstra once per distinct query source** (binary heap, exact Python integers — answers can exceed 2^53, so no floats anywhere), with **early stop** as soon as every target asked from that source is settled.
- **CSR adjacency** (flat offset / target / weight arrays) and a **generation-stamped distance array**, so a new source never pays an O(N) reset.
- **Fast parsing** via a single `map(int, data.split())` over the whole case.
- Handles parallel edges, self-loops, zero-weight edges and zero-weight cycles, unreachable targets (`-1`), repeated queries, and `s == t` (answer `0`).

## Input / output

The grader runs `python3 main.py` once per test case: the program reads the case from `/input/<id>.in` and writes one answer line per query to `/output/<id>.out`. Input format: `N M Q`, then `M` lines `u v w` (directed edge u→v, weight w), then `Q` lines `s t` (query). Each answer is the exact minimum total weight from `s` to `t`, or `-1` when unreachable. (Run locally without `/input` and it reads stdin and writes stdout instead.)

## Run it

```sh
python3 main.py < case.in
```

## Test it

```sh
python3 -m py_compile main.py
# against the kit's public examples (see the make.fun kit for this bounty)
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
