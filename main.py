"""Shortest Path Blitz solver: grouped Dijkstra per distinct source.

Reads the single case file from /input/<id>.in, writes answers to
/output/<id>.out. Standard library only, exact integer arithmetic.
"""

import os
from heapq import heappush, heappop


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [nm for nm in os.listdir(in_dir) if nm.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    case = names[0]
    with open(os.path.join(in_dir, case), "rb") as f:
        data = f.read()
    a = list(map(int, data.split()))
    n = a[0]
    m = a[1]
    q = a[2]

    ans = [-1] * q

    # Fast path: no edges at all. Only s == t can be reached.
    if m == 0:
        base = 3
        for i in range(q):
            s = a[base + 2 * i]
            t = a[base + 2 * i + 1]
            if s == t:
                ans[i] = 0
        _write(out_dir, case, ans)
        return

    # Build CSR adjacency: head[u]..head[u+1] indexes edges of u.
    head = [0] * (n + 1)
    for i in range(m):
        head[a[3 + 3 * i] + 1] += 1
    for i in range(n):
        head[i + 1] += head[i]
    to_arr = [0] * m
    w_arr = [0] * m
    pos = head[:-1][:]
    wmax = 0
    for i in range(m):
        u = a[3 + 3 * i]
        p = pos[u]
        to_arr[p] = a[3 + 3 * i + 1]
        w = a[3 + 3 * i + 2]
        w_arr[p] = w
        if w > wmax:
            wmax = w
        pos[u] = p + 1

    # Group queries by source, then by target (dedupe repeated pairs).
    base = 3 + 3 * m
    by_src = {}
    for i in range(q):
        s = a[base + 2 * i]
        t = a[base + 2 * i + 1]
        if s == t:
            ans[i] = 0
            continue
        tgt = by_src.get(s)
        if tgt is None:
            by_src[s] = {t: [i]}
        else:
            lst = tgt.get(t)
            if lst is None:
                tgt[t] = [i]
            else:
                lst.append(i)

    dist = [0] * n
    vis = [0] * n
    mark = 0
    heappop_l = heappop
    heappush_l = heappush

    def dijkstra_heap(s, tmap):
        nonlocal mark
        mark += 1
        dist[s] = 0
        vis[s] = mark
        heap = [(0, s)]
        remaining = len(tmap)
        while heap and remaining:
            d, u = heappop_l(heap)
            if d != dist[u]:
                continue
            idxs = tmap.get(u)
            if idxs is not None:
                for qi in idxs:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            for ei in range(head[u], head[u + 1]):
                v = to_arr[ei]
                nd = d + w_arr[ei]
                if vis[v] != mark or nd < dist[v]:
                    vis[v] = mark
                    dist[v] = nd
                    heappush_l(heap, (nd, v))

    def dijkstra_dial(s, tmap):
        # Dial buckets for tiny integer weights (wmax <= 64): every queued
        # distance lies within [cur, cur + wmax], so wmax + 1 cyclic buckets
        # suffice and each relaxation is O(1) with no heap.
        nonlocal mark
        mark += 1
        nb = wmax + 1
        buckets = [[] for _ in range(nb)]
        dist[s] = 0
        vis[s] = mark
        buckets[0].append(s)
        pending = 1
        cur = 0
        remaining = len(tmap)
        while pending and remaining:
            b = buckets[cur % nb]
            while b:
                u = b.pop()
                pending -= 1
                if dist[u] != cur:
                    continue
                idxs = tmap.get(u)
                if idxs is not None:
                    for qi in idxs:
                        ans[qi] = cur
                    remaining -= 1
                    if remaining == 0:
                        return
                for ei in range(head[u], head[u + 1]):
                    v = to_arr[ei]
                    nd = cur + w_arr[ei]
                    if vis[v] != mark or nd < dist[v]:
                        vis[v] = mark
                        dist[v] = nd
                        buckets[nd % nb].append(v)
                        pending += 1
            cur += 1

    # Adaptive search: Dial buckets win when weights are tiny integers;
    # otherwise the binary heap. Both stop once the source's targets settle.
    search = dijkstra_dial if 0 < wmax <= 64 else dijkstra_heap
    for s, tmap in by_src.items():
        # Source with no outgoing edge: every target unreachable.
        if head[s] == head[s + 1]:
            continue
        search(s, tmap)

    _write(out_dir, case, ans)


def _write(out_dir, case, ans):
    os.makedirs(out_dir, exist_ok=True)
    stem = case[:-3] if case.endswith(".in") else case
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
