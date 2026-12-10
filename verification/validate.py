"""Validation gates for the independent engine. Every gate must pass
before any attack measurement is trusted."""
import random
import time
from itertools import combinations
from gf3ind import (mmul, edge_poly, eval_poly, IterativeClosure, oracle3,
                    complete, cycle, mycielski, gen_mycielski_cycle,
                    triangle_free, padd, pmulvar)

random.seed(1337)
fails = []

def check(name, cond, detail=""):
    status = "PASS" if cond else "FAIL"
    print(f"  [{status}] {name} {detail}")
    if not cond:
        fails.append(name)

print("== Gate 1: monomial multiplication/reduction vs naive exponent arithmetic ==")
def naive_mul(m1, m2):
    # naive: exponents added, then e -> 1+(e-1)%2 per variable
    cnt = {}
    for v in list(m1) + list(m2):
        cnt[v] = cnt.get(v, 0) + 1
    out = []
    for v in sorted(cnt):
        e = cnt[v]
        # direct exponent arithmetic: x^3 = x means exp 3 -> 1, 4 -> 2
        while e > 2:
            e -= 2
        out.extend([v] * e)
    return tuple(out)

ok = True
for _ in range(20000):
    n = 8
    # build random monomials with exponents <=2 directly:
    def randmon():
        out = []
        for v in range(n):
            r = random.random()
            if r < 0.15:
                out.extend([v, v])
            elif r < 0.4:
                out.append(v)
        return tuple(sorted(out))
    m1, m2 = randmon(), randmon()
    if mmul(m1, m2) != naive_mul(m1, m2):
        ok = False
        break
check("mmul == naive reduction (20k random products)", ok)

print("== Gate 2: oracle vs brute force on all 4-vertex graphs ==")
def bruteforce3(n, edges):
    for bits in range(3 ** n):
        assign = {}
        x = bits
        ok = True
        for v in range(n):
            assign[v] = x % 3
            x //= 3
        for u, v in edges:
            if assign[u] == assign[v]:
                ok = False
                break
        if ok:
            return True
    return False

ok = True
pairs = list(combinations(range(4), 2))
for mask in range(1 << 6):
    edges = [pairs[i] for i in range(6) if (mask >> i) & 1]
    sat, wit, _ = oracle3(4, edges)
    bf = bruteforce3(4, edges)
    if bool(sat) != bf:
        ok = False
        print(f"    mismatch on edges {edges}: oracle={sat} brute={bf}")
        break
    if sat and wit:
        # verify witness independently
        for u, v in edges:
            if wit[u] == wit[v]:
                ok = False
                print("    invalid witness!")
                break
check("oracle agrees with brute force on all 64 four-vertex graphs", ok)

print("== Gate 2b: oracle vs brute force, 300 random graphs n=5..8 ==")
ok = True
for t in range(300):
    n = random.randint(5, 8)
    pairs_n = list(combinations(range(n), 2))
    edges = [e for e in pairs_n if random.random() < 0.45]
    sat, wit, _ = oracle3(n, edges)
    bf = bruteforce3(n, edges)
    if bool(sat) != bf:
        ok = False
        print(f"    mismatch n={n} edges={edges}: oracle={sat} brute={bf}")
        break
check("oracle agrees on 300 random small graphs", ok)

print("== Gate 3: closure soundness — no 3-colourable graph ever refuted (all 64 graphs, d=3 and d=4) ==")
ok = True
t0 = time.time()
for mask in range(1 << 6):
    edges = [pairs[i] for i in range(6) if (mask >> i) & 1]
    sat, _, _ = oracle3(4, edges)
    for d in (3, 4):
        cl = IterativeClosure(4, edges, d)
        res, _ = cl.run(max_time=30)
        if res == "refuted" and sat:
            ok = False
            print(f"    SOUNDNESS BREAK: 3-colourable graph refuted! edges={edges} d={d}")
            break
        if res == "refuted" and not sat:
            # verify it's a genuine refutation: constant 1 in basis means
            # a derivation exists; soundness implies graph non-colourable (consistent)
            pass
    if not ok:
        break
check(f"no SAT graph refuted (64 graphs x 2 degrees) [{time.time()-t0:.1f}s]", ok)

print("== Gate 4: named-family gates ==")
# K4 must refute at d=3 exactly (documented base case)
cl = IterativeClosure(4, complete(4), 3)
res, tm = cl.run()
check("K4 refuted at d=3", res == "refuted", f"({res}, {tm:.2f}s, dim {cl.dim()})")
# K4 is not 3-colourable sanity
sat, _, _ = oracle3(4, complete(4))
check("K4 oracle UNSAT", sat is False)

# Mycielski M4 = Mycielski(C5): n=11, m=20, chi=4, must refute at d=4 but not d=3
n5, e5 = 5, cycle(5)
nM4, eM4 = mycielski(e5, n5)
check("M4 construction n=11 m=20", nM4 == 11 and len(eM4) == 20, f"(n={nM4}, m={len(eM4)})")
sat, _, _ = oracle3(nM4, eM4)
check("M4 oracle UNSAT (chi=4)", sat is False)
t0 = time.time()
cl = IterativeClosure(nM4, eM4, 3)
res3, tm = cl.run(max_time=60)
check("M4 NOT refuted at d=3", res3 == "saturated", f"({res3}, {time.time()-t0:.1f}s, dim {cl.dim()})")
if res3 == "saturated":
    check("M4 d=3 saturation self-certified", cl.verify_closed())
t0 = time.time()
cl = IterativeClosure(nM4, eM4, 4)
res4, tm = cl.run(max_time=120)
check("M4 refuted at d=4", res4 == "refuted", f"({res4}, {time.time()-t0:.1f}s, dim {cl.dim()}, {cl.mults} mults)")

# SAT controls: C5/M3, even wheels, Petersen — no refutation at d<=4
print("== Gate 5: SAT controls never refute ==")
controls = []
controls.append(("C5", 5, cycle(5)))
# even wheel C6+hub: rim 0..5, hub 6
rim = cycle(6)
wheel6 = rim + [(i, 6) for i in range(6)]
controls.append(("wheel_C6", 7, wheel6))
# Petersen graph: standard construction
pet = []
out_v = list(range(5))
in_v = list(range(5, 10))
for i in range(5):
    pet.append((out_v[i], out_v[(i + 1) % 5]))
    pet.append((out_v[i], in_v[i]))
    pet.append((in_v[i], in_v[(i + 2) % 5]))
controls.append(("petersen", 10, pet))
ok = True
for name, n, edges in controls:
    sat, _, _ = oracle3(n, edges)
    if not sat:
        print(f"    WARNING: control {name} is NOT 3-colourable — bad control")
        ok = False
        continue
    cl = IterativeClosure(n, edges, 4)
    res, tm = cl.run(max_time=120)
    print(f"    control {name}: oracle SAT, closure {res} ({tm:.1f}s) — must not be refuted")
    if res == "refuted":
        ok = False
        print(f"    SOUNDNESS BREAK on control {name}")
check("SAT controls clean", ok)

print()
if fails:
    print(f"VALIDATION FAILED: {fails}")
    raise SystemExit(1)
print("ALL VALIDATION GATES PASSED")
