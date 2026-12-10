"""DSATUR exact oracle — much stronger pruning — for the large family members."""
def dsatur3(n, edges, node_limit=20_000_000):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v); adj[v].add(u)
    color = [-1] * n
    nodes = [0]
    def bt():
        nodes[0] += 1
        if nodes[0] > node_limit:
            return "limit"
        # pick uncolored vertex with max saturation, ties by degree
        best, bestsat, bestdeg = -1, -1, -1
        for v in range(n):
            if color[v] == -1:
                sat = len({color[w] for w in adj[v] if color[w] != -1})
                if sat > bestsat or (sat == bestsat and len(adj[v]) > bestdeg):
                    best, bestsat, bestdeg = v, sat, len(adj[v])
        if best == -1:
            return True  # all colored
        used = {color[w] for w in adj[best] if color[w] != -1}
        for c in range(3):
            if c not in used:
                color[best] = c
                r = bt()
                if r:
                    return r
                color[best] = -1
        return False
    r = bt()
    return r, nodes[0]

def build(c, r):
    E = set()
    for u in range(c):
        v = (u + 1) % c
        E.add((min(u, v), max(u, v)))
        for i in range(r - 1):
            E.add((i*c + u, (i+1)*c + v))
            E.add((i*c + v, (i+1)*c + u))
    apex = r * c
    E |= {((r-1)*c + u, apex) for u in range(c)}
    return apex + 1, sorted(E)

for name, c, r in [("M4(C9)", 9, 4), ("M5(C7)", 7, 5), ("M4(C7)", 7, 4), ("M3(C9)", 9, 3)]:
    n, edges = build(c, r)
    res, nodes = dsatur3(n, edges)
    print(f"{name}: n={n} DSATUR result={res} nodes={nodes}", flush=True)
