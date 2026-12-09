"""Shortest Path Blitz: single-source shortest path queries.

Reads one case from /input/<id>.in (the only file in /input) and writes the
answers to /output/<id>.out. When /input holds no case file (local testing),
reads stdin and writes stdout instead.

Input: N M Q, then M lines "u v w" (directed edge u->v, weight w >= 0),
then Q lines "s t" (query). Output: one line per query, the exact minimum
total weight from s to t, or -1 when unreachable; s == t answers 0.

Method: Dijkstra (binary heap, exact Python ints) once per distinct query
source, with per-source early stop once every target of that source is
settled, and answers cached per (source, target) pair by construction.
Pure standard library.
"""

import os
import sys
from heapq import heappop, heappush


def find_case():
    """Return (input_path, output_path) for the graded case, or (None, None)."""
    try:
        names = os.listdir("/input")
    except OSError:
        return None, None
    names.sort()
    chosen = None
    for name in names:
        if name.endswith(".in"):
            chosen = name
            break
    if chosen is None and names:
        chosen = names[0]
    if chosen is None:
        return None, None
    case_id = chosen[:-3] if chosen.endswith(".in") else chosen
    return "/input/" + chosen, "/output/" + case_id + ".out"


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]

    # Build CSR adjacency: off[u]..off[u+1] index edges out of u.
    outdeg = [0] * n
    idx = 3
    for _ in range(m):
        outdeg[nums[idx]] += 1
        idx += 3
    off = [0] * (n + 1)
    total = 0
    for u in range(n):
        total += outdeg[u]
        off[u + 1] = total
    to = [0] * m
    wt = [0] * m
    cur = off[:-1]
    cur = cur[:]  # writable copy of the per-node write cursors
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        p = cur[u]
        cur[u] = p + 1
        to[p] = v
        wt[p] = w

    # Group queries by source.
    base = 3 + 3 * m
    by_src = {}
    for j in range(q):
        s = nums[base + 2 * j]
        t = nums[base + 2 * j + 1]
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(t, j)]
        else:
            lst.append((t, j))

    dist = [0] * n
    seen = [0] * n
    mark = 0
    ans = [0] * q
    push = heappush
    pop = heappop

    for s, qlist in by_src.items():
        mark += 1
        targets = set()
        for t, _ in qlist:
            targets.add(t)
        remaining = len(targets)
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        while heap:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            if u in targets:
                targets.discard(u)
                remaining -= 1
                if remaining == 0:
                    break
            nxt = off[u + 1]
            for ei in range(off[u], nxt):
                v = to[ei]
                nd = du + wt[ei]
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, j in qlist:
            ans[j] = dist[t] if seen[t] == mark else -1

    return ("\n".join(str(a) for a in ans) + ("\n" if q else "")).encode()


def main():
    in_path, out_path = find_case()
    if in_path is None:
        data = sys.stdin.buffer.read()
        sys.stdout.buffer.write(solve(data))
        return
    with open(in_path, "rb") as f:
        data = f.read()
    result = solve(data)
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open(out_path, "wb") as f:
        f.write(result)


if __name__ == "__main__":
    main()
