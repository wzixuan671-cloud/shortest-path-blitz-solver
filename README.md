# shortest-path-blitz-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wzixuan671-cloud/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wzixuan671-cloud/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast, exact single-source shortest path solver in pure Python 3 (standard library only).

## Input

The program reads one case from `/input/<id>.in` (the only file in `/input`). The first line holds `N`, `M` and `Q`; then `M` lines `u v w`, a directed edge from `u` to `v` of weight `w`; then `Q` lines `s t`, a query.

## Output

It writes one line per query to `/output/<id>.out`: the least total weight of a directed path from `s` to `t`, or `-1` when `t` cannot be reached from `s`.

## Method

Queries are grouped by source, and each source is searched once with Dijkstra's algorithm (binary heap, exact integers), stopping as soon as every target asked from that source is settled. That reuses one search for all queries from the same source and never searches past the last target asked.

## Run it

```sh
mkdir -p /input /output
printf '4 4 2\n0 1 5\n1 2 3\n0 2 20\n2 3 7\n0 2\n0 3\n' > /input/example.in
python3.13 main.py
cat /output/example.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d5a50dzy&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
