# makefun-shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/iammai0816/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/iammai0816/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast exact single-source shortest-path solver in one Python file
(`main.py`, standard library only). For each query it writes the exact
minimum total weight from `s` to `t`, or `-1` when unreachable.

## How it runs

The program reads one case from `/input/<id>.in` and writes its answers to
`/output/<id>.out`. Input: `N M Q`, then `M` lines `u v w` (directed edge,
`0 <= w <= 10**12`, parallel edges and self-loops allowed), then `Q` lines
`s t`. Output: `Q` lines, one exact integer per query.

## Algorithm

Dijkstra with a binary heap (`heapq`), run once per distinct query source,
stopping as soon as every target asked from that source is settled. Queries
are grouped by source and duplicate `(s, t)` pairs share one answer, so
50,000 queries over a few sources cost a few searches, not 50,000. All
arithmetic is exact Python integers: path totals reach about 10^16, past
2^53, so floats are never used. Zero-weight edges and zero cycles are
handled (Dijkstra stays correct), `s == t` answers `0` without a search,
and a no-edge case answers directly. Deterministic: no clock, no
randomness, so two runs write byte-identical answers.

Local results (this machine): all 4 public examples pass; a max-bounds
stress case (25,000 nodes, 60,000 edges, 50,000 queries) runs in ~0.45 s;
60 random small graphs cross-checked against a naive Dijkstra agree.

---

<sub>Entered on [make.fun](https://make.fun/?ref=x2cehm2b&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
