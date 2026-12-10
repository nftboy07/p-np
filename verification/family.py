"""Corroboration: the issue's family table, independent engine, d=4.
Also measures d=5 where d=4 saturates, when feasible."""
import time, sys
from gf3ind import IterativeClosure, gen_mycielski_cycle, oracle3

def build(c, r):
    # issue notation M_r(C_c): r layers + apex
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

table = [
    ("M2(C5) Grotzsch", 5, 2, "refuted"),
    ("M3(C5)", 5, 3, "refuted"),
    ("M4(C5)", 5, 4, "refuted"),
    ("M3(C7)", 7, 3, "NOT refuted"),
    ("M3(C9)", 9, 3, "NOT refuted"),
    ("M4(C7)", 7, 4, "NOT refuted"),
    ("M5(C7)", 7, 5, "NOT refuted"),
    ("M4(C9)", 9, 4, "NOT refuted"),
]

for name, c, r, expect in table:
    n, edges = build(c, r)
    edges = sorted(set(tuple(sorted(e)) for e in edges))
    sat, _, nodes = oracle3(n, edges, node_limit=5_000_000)
    t0 = time.time()
    cl = IterativeClosure(n, edges, 4, priority=True)
    res, tm = cl.run(max_time=3600)
    vc = ""
    if res == "saturated":
        vc = f" verify_closed={cl.verify_closed()}"
    print(f"{name}: n={n} m={len(edges)} oracle={'SAT' if sat else 'UNSAT'}({nodes} nodes) "
          f"d4={res} rows={cl.dim()} mults={cl.mults} [{tm:.1f}s]{vc}  expect:{expect}", flush=True)
