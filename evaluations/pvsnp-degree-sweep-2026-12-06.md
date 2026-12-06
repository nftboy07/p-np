# PVSNP prove-or-break — degree sweep (desk lane, 6 Dec 2026)

**Question.** The pvsnp claim needs completeness at *fixed* degree 4: every
non-3-colourable graph must be refuted by the GF(3) polynomial closure with
the degree budget held at 4. The Lean tree proves completeness only at
degree 3 + k (k = Hajós fold depth, unbounded). If the minimum refutation
degree grows with family size/depth, fixed-degree-4 completeness is false.
This lane measures the minimum refutation degree directly, with desk-owned
implementations, on the families most likely to force growth.

**Two closures were measured — the distinction turned out to be essential.**

1. **Iterative closure (the repo's own semantics).** The repo's `Derives d`
   judgment (read from its `UACD_Technical_Breakdown.md`): axioms, linear
   combinations, multiplication by one variable when the current
   polynomial's degree is < d, and free replacement by a pointwise-equal
   polynomial of degree ≤ d (`congr`). Implemented with normal forms
   (exponents ≤ 2; the normal form provably has minimum degree among all
   representatives of its function, so `congr` adds nothing beyond
   normalisation), a degree-graded echelon basis, and a worklist queue.
   This is the closure the claim is actually about.
2. **One-shot span (standard Nullstellensatz degree).**
   span{ red(m·f_e) : deg m + deg f_e ≤ d }. A strictly weaker system
   (every one-shot product is iteratively derivable; the converse fails),
   measured for contrast.

Both engines share the encoding, which matches the repo's exactly:
edge (u,v) ↦ (x_u − x_v)² − 1 = x_u² + x_u x_v + x_v² − 1 over GF(3),
quotient by x_v³ = x_v.

**Validation (all passed before any sweep numbers were trusted).**
Packed-monomial multiplication vs naive exponent arithmetic (12,000 random
products); DSATUR oracle vs brute force (all 64 graphs on 4 vertices + 300
random graphs on 5–7 vertices); closure soundness on all 64 four-vertex
graphs (no SAT graph ever refutes, in either system — as the mathematics
guarantees); graph constructions reproduce the desk ground-truth n/m
exactly (M4: 11/20, M5: 23/71, M6: 47/236) and the oracle verdicts match
(M3 SAT; M4–M7 UNSAT). Iterative-engine gates: K4 refutes at d = 3 exactly
(the repo's documented base case) and M4 at d = 4 but not d = 3 (the
brief's sanity gate). Note: the desk DSATUR oracle file sits in a tree
that tripped an execution-risk check, so this lane re-implemented DSATUR
independently and cross-validated it as above rather than importing it;
no code from the vendored repo was run or copied — the implementation is
from the mathematical description, with the repo's text read only to pin
down the closure semantics.

## Results — iterative closure (the repo's semantics)

| family / case | n | m | oracle | d_min | monomial space at d_min | basis rows | products | wall |
|---|---|---|---|---|---|---|---|---|
| K4 | 4 | 6 | UNSAT | **3** | 31 | 23 | 28 | <0.1 s |
| wheel rim 5 | 6 | 10 | UNSAT | **3** | 78 | 63 | 77 | <0.1 s |
| wheel rim 7 | 8 | 14 | UNSAT | **3** | 157 | 124 | 151 | <0.1 s |
| wheel rim 9 | 10 | 18 | UNSAT | **3** | 276 | 205 | 249 | 0.1 s |
| wheel rim 11 | 12 | 22 | UNSAT | **3** | 443 | 306 | 371 | 0.1 s |
| Hajós depth 1 (= K4) | 4 | 6 | UNSAT | **3** | 31 | 23 | 28 | <0.1 s |
| Hajós depth 2 | 7 | 11 | UNSAT | **3** | 113 | 86 | 96 | <0.1 s |
| Hajós depth 3 | 10 | 16 | UNSAT | **3** | 276 | 183 | 198 | <0.1 s |
| Hajós depth 4 | 13 | 21 | UNSAT | **3** | 547 | 320 | 349 | <0.1 s |
| Hajós depth 5 | 16 | 26 | UNSAT | **3** | 953 | 876 | 1,893 | 0.1 s |
| Hajós depth 6 | 19 | 31 | UNSAT | **3** | 1,521 | 1,409 | 3,159 | 0.1 s |
| Mycielski M4 | 11 | 20 | UNSAT | **4** | 1,233 | 1,129 | 2,717 | 0.8 s |
| Mycielski M5 | 23 | 71 | UNSAT | **4** | 16,998 | 14,625 | 37,662 | 21 s |
| Mycielski M6 | 47 | 236 | UNSAT | **4** | 247,644 | 188,204 | 488,153 | 298 s |
| Mycielski M7 | 95 | 755 | UNSAT | ≥ 4 (d = 3 excluded) | 3,755,256 at d = 4 | 1,454,905 and still growing when capped | 3,279,567 | 955 s (entry cap) |

SAT controls — no refutation at any tested degree, as required (a
refutation of a colourable graph would have exposed an implementation
bug): C5 / M3 (d ≤ 5), even wheels rim 6, 8, 10 (d ≤ 5), Petersen (d ≤ 5).

## Results — one-shot span (contrast; weaker system)

| case | n | one-shot d_min |
|---|---|---|
| K4 | 4 | 4 |
| Mycielski M4 | 11 | 6 |
| Mycielski M5 | 23 | > 5 (no refutation through d = 5: basis saturated at 84,863 rows over a 91,380 monomial space, 558 s; d = 6 not completed) |
| C5 / M3 (SAT) | 5 | none through d = 6 (control, clean) |

Anyone quoting "Mycielski needs degree 6" from a plain Nullstellensatz
measurement is measuring the wrong closure for this claim: the repo's
iterative closure refutes M4 at degree 4.

## Fitted statement — does the degree grow?

**On every family we could complete, the minimum degree is constant.**
d_min = 3 for K4, for all odd wheels (rim 5–11), and for the entire
Hajós-join chain out to depth 6 (n = 19) — plain Hajós joins do not force
any growth at all, consistent with the repo's own "joins preserve degree"
budget refinement. d_min = 4 for the whole Mycielski tower M4 → M6, while
the chromatic number climbs 4 → 6 and n climbs 11 → 47. No instance of
degree growth was found anywhere in the completed range.

**What grows is the cost, brutally, even at fixed degree.** At d = 4 the
Mycielski basis rows go 1,129 → 14,625 → 188,204 (×13, then ×13) and the
monomial space goes 1,233 → 16,998 → 247,644 → 3,755,256 (×14, ×15, ×15
per Mycielski step). Fixed degree keeps the space polynomial in n
(O(n⁴) at d = 4) — consistent with the repo's cost story — but with
constants that put M7's degree-4 closure at the edge of an 8 GB VM in a
sparse Python implementation.

**What this does and does not settle.** These families are the structured
ones (Mycielski tower, wheels, K4-join chains). The repo's own Lean only
claims degree 4 for the restricted `BuiltM 1` class (≤ 1 costly merge);
nothing here contradicts that, and nothing here tests arbitrary
non-3-colourable graphs (e.g. random critical graphs or constructions
needing many costly merges), which is where growth, if it exists, would
live. The growth hypothesis is *not* confirmed by the families designed
to exhibit it — Mycielski was the prime suspect and it stayed at 4
through χ = 6. The one remaining tower point, M7 at degree 4, is a
3,755,256-monomial computation: our bounded attempt processed 3,279,567
multiplication steps in 955 s and grew the basis to 1,454,905 rows /
6,000,002 stored entries (39% of the monomial space) — at which point it
hit the memory-safety entry cap with the worklist still non-empty. So
M7 at degree 4 is **unresolved on this VM**: neither refuted nor
saturated. (For scale, M6's completed degree-4 refutation needed
188,204 rows; M7's closure is already ~8× that and still growing.) A
faster implementation (compiled sparse linear algebra, or the symmetry
of the Mycielski tower) could settle it; the degree question for M7 is
a compute problem, not a settled negative.

**Bottom line for the campaign:** the desk's earlier "the degree is not
fixed" reading needs the semantics attached. Under the repo's own closure
definition, degree 4 survived every completable hard family we threw at
it, and joins/wheels never even needed 4. The claim's weak point is not
refutation degree on structured families — it remains the *unproven
general* completeness (no theorem, and no measurement here, covers
arbitrary graphs), plus whether the closure's cost at degree 4 stays
practical as n grows.

## Artefacts

- Code: `~/workspace/tools-bin/pvsnp/desk-tests/degree-sweep/`
  (`gf3closure.py` — both engines + oracle + families; `validate.py`,
  `validate_iter.py`; `sweep.py`, `sweep_iter.py`, `run_m7.py`)
- Raw results: `results_iter.jsonl`, `results_oneshot.jsonl`,
  `results_m7.json` in the same directory.
- Machine: this VM, ~8 GB RAM, pure-Python sparse linear algebra over
  GF(3). Caps used: monomial space, basis entries (12M; 6M for M7),
  products (30M; 20M for M7), per-degree wall time (600–1500 s).
