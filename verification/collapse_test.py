"""Test the one-round collapse conjecture at degree 3:
   iterative fixpoint == span{E_e, y_w E_e : e edges, w vertices}
If true universally, degree-3 refutability is pure linear algebra of a
Theta(n^2)-dimensional space, and characterization becomes tractable.
"""
import random
from itertools import combinations
from gf3ind import (IterativeClosure, oracle3, cycle, mycielski, edge_poly,
                    pmulvar, Basis, monomial_order, complete)

random.seed(42)

def oneshot_dim(n, edges, cap=3):
    key = monomial_order(n, cap)
    B = Basis(key)
    for (u, v) in edges:
        B.insert(edge_poly(u, v))
    for (u, v) in edges:
        ep = edge_poly(u, v)
        for w in range(n):
            B.insert(pmulvar(ep, w))
    return len(B.rows), B

def iter_dim(n, edges):
    cl = IterativeClosure(n, edges, 3)
    res, tm = cl.run(max_time=300)
    return cl.dim(), res

def compare(n, edges, name):
    d1, _ = oneshot_dim(n, edges)
    d2, res = iter_dim(n, edges)
    tag = "SAME" if d1 == d2 else f"DIFFER (oneshot {d1} vs iterative {d2})"
    print(f"  {name}: {tag}  [{res}]")
    return d1 == d2

allok = True

# named families
print("named graphs:")
for name, n, edges in [
    ("K4", 4, complete(4)),
    ("W5", 6, cycle(5) + [(i, 5) for i in range(5)]),
    ("W7", 8, cycle(7) + [(i, 7) for i in range(7)]),
]:
    n2, e2 = 5, cycle(5)
allok &= compare(4, complete(4), "K4")
allok &= compare(6, cycle(5) + [(i, 5) for i in range(5)], "W5")
allok &= compare(8, cycle(7) + [(i, 7) for i in range(7)], "W7")
nM4, eM4 = mycielski(cycle(5), 5)
allok &= compare(nM4, eM4, "M4(Grotzsch)")
# M3(C7) counterexample graph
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
n37, e37 = build(7, 3)
allok &= compare(n37, sorted(set(tuple(sorted(e)) for e in e37)), "M3(C7)")

# random graphs: mixed colorability
print("random graphs (30x, n=8..12):")
mismatches = 0
for t in range(30):
    n = random.randint(8, 12)
    pairs = list(combinations(range(n), 2))
    edges = [e for e in pairs if random.random() < random.choice([0.35, 0.45, 0.55])]
    if not compare(n, edges, f"rand{t} n={n} m={len(edges)}"):
        mismatches += 1
print(f"\nmismatches: {mismatches}")
print("COLLAPSE CONJECTURE:", "SUPPORTED on all tests" if mismatches == 0 and allok else "DEAD or mixed")
