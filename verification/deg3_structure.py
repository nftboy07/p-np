"""Degree-3 refutability: structural experiments.

Key fact: degree-d-refutability is monotone in the subgraph order (axioms
of a subgraph are a subset). So the characterization question is exactly:
which 4-CRITICAL graphs refute at degree 3?

Experiments:
  E0  iteration strength: does iterative d=3 exceed the one-round span?
  E1  M4 alone: control, needs degree 4
  E2  M4 glued to K4 at one vertex: if it still needs 4, 'contains a
      triangle' is NOT sufficient for degree 3 (locality of hardness)
  E3  K4 glued to K4 at one vertex: expect degree 3
  E4  M4 + one triangle-creating edge: does the triangle kill the hardness?
  E5  wheel W5 (triangles, K4-free): expect degree 3 (control)
"""
import time
from gf3ind import IterativeClosure, oracle3, mycielski, cycle, edge_poly, pmulvar, padd, pdeg, Basis, monomial_order

def dmin(n, edges, dmax=5, tlim=1200):
    for d in range(3, dmax + 1):
        cl = IterativeClosure(n, edges, d, priority=True)
        res, tm = cl.run(max_time=tlim)
        if res == "refuted":
            return d, tm, cl.dim(), cl.mults
        if res != "saturated":
            return f">{d} (cap at {res})", tm, cl.dim(), cl.mults
    return f">{dmax}", tm, cl.dim(), cl.mults

def is_critical(n, edges):
    """4-critical: non-3-colourable, but deleting any single edge makes it 3-colourable."""
    sat, _, _ = oracle3(n, edges)
    if sat:
        return False, "colourable"
    for e in edges:
        rest = [x for x in edges if x != e]
        sat2, _, _ = oracle3(n, rest)
        if not sat2:
            return False, f"still non-colourable without {e}"
    return True, "4-critical"

# base pieces
nM4, eM4 = mycielski(cycle(5), 5)   # n=11, m=20

print("E0: iteration strength at d=3")
# one-round span: edges + y_v*edges, no iteration
key = monomial_order(nM4, 3)
B = Basis(key)
for (u, v) in eM4:
    B.insert(edge_poly(u, v))
for (u, v) in eM4:
    ep = edge_poly(u, v)
    for w in range(nM4):
        B.insert(pmulvar(ep, w))
print(f"  M4 one-round span dim at d=3: {len(B.rows)}")
cl = IterativeClosure(nM4, eM4, 3)
res, tm = cl.run()
print(f"  M4 iterative fixpoint dim at d=3: {cl.dim()} ({res})")
print(f"  => iteration {'EXCEEDS one round' if cl.dim() > len(B.rows) else 'equals one round'}")

print("\nE1: M4 control")
print(" ", dmin(nM4, eM4, dmax=4))

print("\nE2: M4 glued to K4 at one vertex (vertex-sum)")
# vertices 0..10 M4; K4 on vertices 0, 11, 12, 13 (sharing vertex 0)
e_glue = list(eM4)
for a, b in [(0,11),(0,12),(0,13),(11,12),(11,13),(12,13)]:
    e_glue.append((a, b))
n_glue = 14
e_glue = sorted(set(tuple(sorted(e)) for e in e_glue))
sat, _, _ = oracle3(n_glue, e_glue)
print(f"  n={n_glue} m={len(e_glue)} oracle={'SAT' if sat else 'UNSAT'}")
crit, why = is_critical(n_glue, e_glue)
print(f"  criticality: {crit} ({why})")
print("  dmin:", dmin(n_glue, e_glue, dmax=4))

print("\nE3: K4 glued to K4 at one vertex")
e_k4k4 = []
# K4 on 0,1,2,3 and K4 on 0,4,5,6
for base in (0,):
    for a, b in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3),(0,4),(0,5),(0,6),(4,5),(4,6),(5,6)]:
        e_k4k4.append((a, b))
n3 = 7
crit, why = is_critical(n3, e_k4k4)
print(f"  criticality: {crit} ({why})")
print("  dmin:", dmin(n3, e_k4k4, dmax=4))

print("\nE4: M4 + one triangle-creating edge")
# in M4 (C5 base 0..4, shadows 5..9, apex 10): add edge (0,2) — creates triangle? 0-1? no.
# edges in base cycle: (0,1),(1,2),(2,3),(3,4),(0,4). adding (0,2) creates triangle 0-1-2.
e_tri = sorted(set(tuple(sorted(e)) for e in eM4 + [(0, 2)]))
sat, _, _ = oracle3(nM4, e_tri)
print(f"  oracle: {'SAT' if sat else 'UNSAT'}")
print("  dmin:", dmin(nM4, e_tri, dmax=4))

print("\nE5: wheel W5 control")
rim = cycle(5)
w5 = rim + [(i, 5) for i in range(5)]
print("  dmin:", dmin(6, w5, dmax=4))
