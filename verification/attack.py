"""Attack on the M3(C7) counterexample — independent reproduction attempt.

If the counterexample is REAL: my independent degree-4 closure saturates
without deriving 1, and fixed-degree-4 completeness is dead.
If it is WRONG (my engine derives 1): the claim reopens.
"""
import time
import sys
from gf3ind import (IterativeClosure, oracle3, gen_mycielski_cycle,
                    triangle_free, edge_poly, eval_poly)


def issue_construction(c, r):
    """The issue's exact generator, retyped from GitHub issue #2."""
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


def count_colourings(n, edges, ncolors=3, limit=None):
    """Exact count by backtracking, independent implementation."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    order = sorted(range(n), key=lambda x: -len(adj[x]))
    col = {}
    count = [0]

    def bt(idx):
        if idx == n:
            count[0] += 1
            return
        v = order[idx]
        used = {col[w] for w in adj[v] if w in col}
        for k in range(ncolors):
            if k not in used:
                col[v] = k
                bt(idx + 1)
                del col[v]
    bt(0)
    return count[0]


def find_coloring(n, edges, ncolors):
    """Backtracking search for one proper ncolors-colouring."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    order = sorted(range(n), key=lambda x: -len(adj[x]))
    col = {}

    def bt(idx):
        if idx == n:
            return True
        v = order[idx]
        used = {col[w] for w in adj[v] if w in col}
        for k in range(ncolors):
            if k not in used:
                col[v] = k
                if bt(idx + 1):
                    return True
                del col[v]
        return False
    if bt(0):
        return dict(col)
    return None


print("=" * 60)
print("PHASE 1: construction identity + graph properties")
print("=" * 60)

n_mine, e_mine = gen_mycielski_cycle(7, 2)
n_iss, e_iss = issue_construction(7, 3)
# normalize orientation for comparison
norm_mine = sorted(set(tuple(sorted(e)) for e in e_mine))
norm_iss = sorted(set(tuple(sorted(e)) for e in e_iss))
print(f"my construction:      n={n_mine} m={len(norm_mine)}")
print(f"issue construction:   n={n_iss} m={len(norm_iss)}")
print(f"edge sets identical:  {norm_mine == norm_iss and n_mine == n_iss}")

n, edges = n_iss, norm_iss
print(f"\nvertices n = {n}, edges m = {len(edges)}")
print(f"triangle-free: {triangle_free(n, edges)}")

t0 = time.time()
cnt = count_colourings(n, edges, 3)
print(f"proper 3-colourings (exact count): {cnt}  [{time.time()-t0:.1f}s]")

c4 = find_coloring(n, edges, 4)
if c4:
    ok = all(c4[u] != c4[v] for u, v in edges)
    print(f"proper 4-colouring exists and verifies edge-by-edge: {ok}")
    print(f"=> chi = 4 exactly: {cnt == 0 and ok}")
else:
    print("no 4-colouring found?!")

print()
print("=" * 60)
print("PHASE 2: the decisive experiment — independent d=4 closure")
print("=" * 60)
t0 = time.time()
cl = IterativeClosure(n, edges, 4)
res, tm = cl.run(max_time=3600)
print(f"result: {res}")
print(f"wall: {tm:.1f}s   basis rows: {cl.dim()}   multiplications: {cl.mults}")
if res == "saturated":
    t1 = time.time()
    vc = cl.verify_closed()
    print(f"verify_closed (independent saturation certificate): {vc}  [{time.time()-t1:.1f}s]")
    print()
    if vc:
        print(">>> COUNTEREXAMPLE REPRODUCED: degree-4 closure of a chi=4 graph")
        print(">>> saturates with no refutation. Fixed-degree-4 completeness FALSE.")
elif res == "refuted":
    print()
    print(">>> COUNTEREXAMPLE BROKEN: my independent engine DERIVED 1 at d=4!")
    print(">>> The investigation's central claim fails — the door reopens.")

print()
print("=" * 60)
print("PHASE 3: positive control — M2(C5) Grotzsch must refute at d=4")
print("=" * 60)
ng, eg = issue_construction(5, 2)
eg = sorted(set(tuple(sorted(e)) for e in eg))
print(f"M2(C5): n={ng} m={len(eg)}")
t0 = time.time()
clg = IterativeClosure(ng, eg, 4)
resg, tmg = clg.run(max_time=600)
print(f"result: {resg}  [{tmg:.1f}s, dim {clg.dim()}, {clg.mults} mults]")
print("(must be 'refuted' — else the engine itself is broken)")
