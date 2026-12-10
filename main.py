#!/usr/bin/env python3
"""Shortest Path Blitz: exact single-source shortest paths, fast.

Reads one case from /input/<id>.in and writes one answer per query to
/output/<id>.out (env overrides MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR exist
only for local testing; the grader mounts /input and /output).

Input: N M Q, then M lines "u v w" (directed, 0 <= w <= 10**12, parallel
edges and self-loops allowed), then Q lines "s t". Output: Q lines, the
exact minimum total weight from s to t, or -1 when unreachable; s == t is 0.

Method: Dijkstra with a binary heap (heapq), once per distinct query
source, stopping as soon as every target asked from that source is settled.
Queries are grouped by source and duplicate (s, t) pairs share one answer.
All arithmetic is exact Python integers (path totals reach ~1e16, past
2**53, so floats are never used). Deterministic: no clock, no randomness,
no dict-order dependence in the output.
"""

import heapq
import os
import sys

INF = 1 << 62


def solve() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = os.listdir(in_dir)
    in_path = None
    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            break
    if in_path is None:
        raise SystemExit("no .in file in input dir")
    case_id = os.path.basename(in_path)[:-3]

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    # Index-based walk: measurably faster than iterator next() calls when
    # the case holds hundreds of thousands of numbers.
    pos = 0
    n = nums[pos]; pos += 1
    m = nums[pos]; pos += 1
    q = nums[pos]; pos += 1

    # Adjacency: list of lists of (head, weight).
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[pos]; v = nums[pos + 1]; w = nums[pos + 2]; pos += 3
        adj[u].append((v, w))

    # Group queries by source: source -> {target: [query indices]}.
    by_source = {}
    for qi in range(q):
        s = nums[pos]; t = nums[pos + 1]; pos += 2
        tgt = by_source.get(s)
        if tgt is None:
            by_source[s] = {t: [qi]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [qi]
            else:
                lst.append(qi)

    answers = [""] * q
    heappush = heapq.heappush
    heappop = heapq.heappop

    if m == 0:
        # No edges at all: every query is 0 when s == t, else -1.
        for s, targets in by_source.items():
            for t, idxs in targets.items():
                ans = "0" if t == s else "-1"
                for qi in idxs:
                    answers[qi] = ans
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, case_id + ".out")
        with open(out_path, "w", encoding="ascii") as f:
            f.write("\n".join(answers))
            f.write("\n")
        return

    for s, targets in by_source.items():
        # s == t answers are 0 without any search.
        pending = {}
        for t, idxs in targets.items():
            if t == s:
                for qi in idxs:
                    answers[qi] = "0"
            else:
                pending[t] = idxs
        if not pending:
            continue

        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = len(pending)
        while heap and remaining:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            idxs = pending.pop(u, None)
            if idxs is not None:
                ds = str(d)
                for qi in idxs:
                    answers[qi] = ds
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        if remaining:
            for idxs in pending.values():
                for qi in idxs:
                    answers[qi] = "-1"

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "w", encoding="ascii") as f:
        f.write("\n".join(answers))
        f.write("\n")


if __name__ == "__main__":
    solve()
