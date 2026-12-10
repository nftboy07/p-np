"""The decisive triangle-hypothesis test.
E4 showed M4 + triangle edge (0,2) drops degree 4 -> 3.
Question: does M3(C7) + triangle edge also collapse (from 5)?
If yes: triangles universally drive degree-3/4 refutability.
If no: hardness is structural, triangles are not the driver.
Also: M5 + triangle edge.
"""
from gf3ind import IterativeClosure, oracle3, cycle, mycielski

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

def dmin(n, edges, dmax=5, tlim=3600):
    out = []
    for d in range(3, dmax + 1):
        cl = IterativeClosure(n, edges, d, priority=True)
        res, tm = cl.run(max_time=tlim)
        if res == "refuted":
            return d, tm
        if res != "saturated":
            return f">{d}(cap)", tm
    return f">{dmax}", tm

n37, e37 = build(7, 3)
e37 = sorted(set(tuple(sorted(e)) for e in e37))
# triangle-creating edge on the base cycle: add (0,2) creating triangle 0-1-2
e37t = sorted(set(tuple(sorted(e)) for e in e37 + [(0, 2)]))
sat, _, _ = oracle3(n37, e37t)
print(f"M3(C7)+(0,2): oracle={'SAT' if sat else 'UNSAT'}")
print(f"  dmin: {dmin(n37, e37t, dmax=5)}   (unmodified M3(C7) is 5)", flush=True)

nM5, eM5 = mycielski(*[cycle(5), 5][::-1]) if False else (None, None)
nM5, eM5 = mycielski(cycle(5), 5)  # that's M4 actually; build M5 properly below
# proper chain: M4 = M(C5); M5 = M(M4)
nM4b, eM4b = mycielski(cycle(5), 5)
nM5b, eM5b = mycielski(eM4b, nM4b)
print(f"M5: n={nM5b} m={len(eM5b)}")
eM5t = sorted(set(tuple(sorted(e)) for e in eM5b + [(0, 2)]))
print(f"  M5+(0,2) dmin: {dmin(nM5b, eM5t, dmax=5)}   (unmodified M5 is 4)", flush=True)

# control: M3(C7) unmodified at d=4 must saturate (already known) — skip.
