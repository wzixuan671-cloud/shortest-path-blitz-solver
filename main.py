"""Single-source shortest path solver (pure Python 3, standard library only).

Reads one case from /input/<id>.in and writes its answers to
/output/<id>.out. When the harness sets MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR, those directories are used instead (they are the
process driver's stand-ins for the /input and /output mounts).

Input: a first line with N, M and Q; then M lines u v w, a directed edge
from u to v of weight w; then Q lines s t, a query. Output: Q lines, one
per query, the least total weight of a directed path from s to t, or -1
when t cannot be reached from s. Weights are non-negative integers, so
Dijkstra's algorithm with a binary heap gives exact answers.

Queries are grouped by source, and each source is searched once with
Dijkstra, stopping as soon as every target asked from that source is
settled. That reuses one search for all queries from the same source and
never searches past the last target asked.
"""

import os
from heapq import heappop, heappush

INF = 10 ** 18


def dijkstra(adj, src, targets):
    """Distances from src to each node in targets; missing means unreachable.

    Stops as soon as every target is settled. The distance from src to
    itself is 0 (the empty path), even when a cycle leads back to it.
    """
    n = len(adj)
    dist = [INF] * n
    dist[src] = 0
    heap = [(0, src)]
    remaining = set(targets)
    found = {}
    if src in remaining:
        remaining.discard(src)
        found[src] = 0
    pop = heappop
    push = heappush
    while heap and remaining:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if u in remaining:
            remaining.discard(u)
            found[u] = d
            if not remaining:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))
    return found


def solve(data: bytes) -> str:
    """Solve the one case in data, returning one answer line per query."""
    nums = list(map(int, data.split()))
    pos = 0
    N = nums[pos]
    M = nums[pos + 1]
    Q = nums[pos + 2]
    pos += 3
    adj = [[] for _ in range(N)]
    for _ in range(M):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))
    by_src = {}
    for qi in range(Q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        if s in by_src:
            by_src[s].append((qi, t))
        else:
            by_src[s] = [(qi, t)]
    ans = [0] * Q
    for src, qlist in by_src.items():
        targets = set(t for _, t in qlist)
        found = dijkstra(adj, src, targets)
        for qi, t in qlist:
            ans[qi] = found.get(t, -1)
    return "\n".join(str(a) for a in ans)


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(ans + "\n")


if __name__ == "__main__":
    main()
