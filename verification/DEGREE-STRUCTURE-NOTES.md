# Research notes: what determines the minimum refutation degree?

**Status: measurements + analysis, honestly labelled.** Everything marked
MEASURED is reproduced by the shipped independent engine (`gf3ind.py`);
everything marked CONJECTURE is unsupported speculation pending proof;
nothing below is a theorem except where marked.

Framing fact (trivial, PROVED): degree-d-refutability is monotone in the
subgraph order — the edge axioms of a subgraph are a subset of the graph's
axioms, so a refutation of H ⊆ G is a refutation of G. Hence the whole
question is driven by **4-critical subgraphs** (the minimal obstructions):
G refutes at degree d iff some 4-critical subgraph does.

## 1. MEASURED: iteration genuinely matters at degree 3

At degree 3 the one-round span {E_e, y_w·E_e} is strictly smaller than the
iterative fixpoint on essentially every graph tested: K4 (22 → 24),
wheels W5/W7 (55 → 66, 105 → 127), and 30/30 random graphs on n = 8–12 —
sometimes dramatically (rand23: 232 → 342). The only graphs showing *no*
iterative gain were exactly the hard cases M4 and M₃(C₇) — consistent with
their obstructions living entirely above degree 3, so there is nothing
for the contraction to recover.

So the contraction mechanism of the UACD writeup is real and quantifiable:
quadratic recovery from cubic products is what drives degree-3
refutations beyond the trivial one-round span. A characterization of
degree-3-refutability cannot be pure one-shot linear algebra; any future
characterization must go through the iterated quadratic-recovery chain.

## 2. MEASURED: the triangle-edge effect — degree drops by exactly one

For a graph G and a non-edge (u,v) whose addition creates a triangle,
measured minimum degrees:

| graph | d_min(G) | d_min(G + triangle edge) |
|---|---|---|
| M4 (Grötzsch) | 4 | **3** |
| M5 (n=23) | 4 | **3** |
| M₃(C₇) (n=22) | 5 | **4** |

In all three cases the drop is exactly one degree — including the hard
counterexample, whose resistance is *not* fully collapsed by a triangle
(5 → 4, not 5 → 3). The structural hardness of the generalized
Mycielskian is therefore genuinely deeper than the Mycielski tower's:
it survives one merge-step's worth of added structure.

## 3. The emerging structural picture (CONJECTURE, but sharply posed)

The measured minimum degrees align exactly with the shape of the repo's
own proven upper bound (completeness at degree 3 + Hajós fold depth k):

| family | measured d_min | consistent with |
|---|---|---|
| K4, odd wheels, Hajós join chains, random sparse 4-critical cores | 3 | fold depth 0 — joins only, no costly merges |
| Mycielski tower M4–M6 | 4 | one effective costly merge |
| generalized Mycielskians M_r(C_odd≥7), r ≥ 2 | 5 | two effective merge levels |
| any graph + one triangle edge | drops exactly 1 | one merge step absorbed by the explicit triangle |

**Conjecture (informal, unproven either direction):** the minimum
Derives/PC refutation degree of a non-3-colourable graph over GF(3) is
3 + (the costly-merge depth of its 4-critical core), at least for the
structured families — i.e. the repo's Hajós upper bound is essentially
*tight* as a refutation-degree measure, even though it is worthless as a
P=NP witness (the depth is unbounded — exactly what killed the claim).

If true, this unifies every measurement of the campaign: the random-sparse
flatness at degree 3 (fold-heavy cores essentially never appear in random
graphs at n ≤ 80), the Mycielski tower at 4, the counterexample at 5, the
triangle effect, and the impossibility (depth is unbounded across all
graphs — Lauria–Nordström's expander families have depth growing linearly).

**What would kill it:** a 4-critical graph whose measured degree deviates
from its Hajós-depth prediction — in particular any graph needing degree
≥ 6 (none has been found in reach — the investigation's caps agree) or a
fold-depth-2 construction refuting at degree 4.

**What would prove it:** a lower-bound technique tracking merge depth —
currently no such method exists; the expansion-based methods do not see
merge structure. Honestly: the lower-bound half is out of reach of any
published technique we know; the upper-bound half is in the repo's Lean
tree already.

## 4. MEASURED corroboration tables (this lane, independent engine)

Issue #2's family table at degree 4, every saturation self-certified by
the engine's own independent closure check, every instance's
non-3-colourability re-verified by exact DSATUR:

| graph | n | m | DSATUR | d=4 result | rows | mults |
|---|---|---|---|---|---|---|
| M₂(C₅) | 11 | 20 | UNSAT (457 nodes) | refuted | 482 | 587 |
| M₃(C₅) | 16 | 30 | UNSAT (2,335) | refuted | 1,062 | 1,252 |
| M₄(C₅) | 21 | 40 | UNSAT (9,715) | refuted | 1,867 | 2,167 |
| M₃(C₇) | 22 | 42 | UNSAT (34,063) | **saturated** | 9,338 | 19,866 |
| M₃(C₉) | 28 | 54 | UNSAT (7,246) | **saturated** | 19,782 | 41,580 |
| M₄(C₇) | 29 | 56 | UNSAT (14,014) | **saturated** | 22,057 | 46,284 |
| M₅(C₇) | 36 | 70 | UNSAT (129,346) | **saturated** | 43,008 | 89,460 |
| M₄(C₉) | 37 | 72 | UNSAT (93,076) | **saturated** | 46,791 | 97,236 |

The C₅-column refutes; the C₇-and-longer columns saturate — the boundary
is exactly where the issue put it, and the saturation sizes grow smoothly
with n while remaining certifiable in seconds-to-half-a-minute in pure
Python.

## 5. Where this leaves the research direction

The positive mathematics that survives the campaign, honestly scoped:

1. The treewidth degree bound — proved architecture in
   `TREEWIDTH-THEOREM.md` — treewidth is the parameter controlling
   refutation degree from above, expansion controls it from below, and
   they meet up to constants. This is a real theorem-shaped object worth
   finishing (the flagged 2–3 pages of DP bookkeeping).
2. The fold-depth conjecture of §3 — sharp, falsifiable, and backed by
   every measurement in two campaigns, but lacking a lower-bound method.
   A disproof would be as valuable as a proof; both are new science.
3. Quantitative iteration/contraction data at degree 3 (§1) — the first
   direct measurement of the contraction mechanism's real effect,
   reproducible from the shipped code.

None of this moves anyone an inch toward P = NP — that door is proved
shut in `IMPOSSIBILITY-PROOF.md` — but it is honest new knowledge about
exactly where algebraic refutation degree comes from.
