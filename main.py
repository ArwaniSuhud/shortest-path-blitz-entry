import os
import sys
from heapq import heappush, heappop


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = os.listdir(in_dir)
    if len(names) != 1:
        raise SystemExit("expected exactly one file in /input")
    name = names[0]
    case_id = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    if len(nums) < 3:
        raise SystemExit("empty input")
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    p = 3
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        if 0 <= u < n and 0 <= v < n:
            adj[u].append((v, w))
    queries = []
    for _ in range(q):
        queries.append((nums[p], nums[p + 1]))
        p += 2

    ans = ["-1"] * q
    # Group query indices by source; cache duplicate (s, t) pairs.
    by_source = {}
    pair_cache = {}
    for idx, (s, t) in enumerate(queries):
        if s == t:
            ans[idx] = "0"
            continue
        key = (s, t)
        if key in pair_cache:
            ans[idx] = pair_cache[key]
            continue
        by_source.setdefault(s, []).append((idx, t))

    dist = [0] * n
    stamp = [0] * n
    tidx = [None] * n
    gen = 0
    for s, qlist in by_source.items():
        gen += 1
        touched = []
        for idx, t in qlist:
            lst = tidx[t]
            if lst is None:
                tidx[t] = [idx]
                touched.append(t)
            else:
                lst.append(idx)
        remaining = len(touched)
        dist[s] = 0
        stamp[s] = gen
        heap = [(0, s)]
        push = heappush
        pop = heappop
        adj_l = adj
        dist_l = dist
        stamp_l = stamp
        tidx_l = tidx
        while heap and remaining:
            d, u = pop(heap)
            if stamp_l[u] != gen or dist_l[u] != d:
                continue
            lst = tidx_l[u]
            if lst is not None:
                val = str(d)
                for idx in lst:
                    ans[idx] = val
                    pair_cache[(s, u)] = val
                tidx_l[u] = None
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj_l[u]:
                nd = d + w
                if stamp_l[v] != gen or nd < dist_l[v]:
                    dist_l[v] = nd
                    stamp_l[v] = gen
                    push(heap, (nd, v))
        # Unreached targets keep "-1"; cache them too; reset tidx.
        for t in touched:
            if tidx[t] is not None:
                pair_cache[(s, t)] = "-1"
                tidx[t] = None

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "w") as f:
        f.write("\n".join(ans))
        f.write("\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
