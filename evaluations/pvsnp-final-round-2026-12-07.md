# PVSNP prove-or-break — final-round consolidation (7 Dec 2026)

Date: 2026-12-07. Target: zizorobotics/pvsnp @ `bd8740e` (vendored, unmodified).
Campaign-closing record consolidating seven lanes (A–G). Per-lane reports:
`work/{A..G}/REPORT.md`; consolidated verdict: `work/consolidated/VERDICT-2026-12-06.md`.
Prior records: `pvsnp-lean-audit-2026-12-05.md`, `pvsnp-counterexample-hunt-2026-12-05.md`,
`pvsnp-lower-bounds-2026-12-06.md`, `pvsnp-degree-sweep-2026-12-06.md`,
`pvsnp-random-sparse-degree-2026-12-06.md`.

## Verdict

**The claim — fixed-degree-4 GF(3) closure deciding 3-colourability in
polynomial time, hence P = NP — is refuted three independent ways: in the
Lean tree itself, by transferred published lower bounds, and by a measured
infinite counterexample family. Nothing survives.** The repo's stated goal
"prove it if it can be proved" is answered: it cannot be proved, because it
is false.

## 1. Lane A — what the Lean tree actually proves

Built with the pinned toolchain (leanprover/lean4:v4.31.0). All 24 real
library targets compile; the single `lake build` failure (`GuardedPooling`)
is a packaging defect — a missing root module — and all 18 of its
submodules build cleanly. **All 1,126 theorems axiom-checked** (928 public +
198 private, 100% parsed): zero `sorry`, zero custom axioms, and the entire
3-colourability/closure chain depends only on
`{propext, Classical.choice, Quot.sound}`. (10 theorems in the unrelated SAT
side-library depend on a `native_decide` trusted-compiler axiom.)

The strongest completeness theorem in the tree, verbatim:

- `PCHajosThm.refuted_some_degree` — every non-3-colourable G satisfies
  `∃ k, PCCertSize.answerT G (3 + k) = true`. The degree is existential;
  k = unbounded Hajós fold depth.

Fixed-degree theorems exist only for restricted graph classes (`BuiltM 1`,
`ER`-refutable). **No theorem anywhere jointly states fixed constant
degree + polynomial cost + completeness over all non-3-colourable
graphs.** The proof of P = NP is simply absent from the tree — as the
author's HEAD commit concedes ("Remove disputed completeness statement
from implementation table").

## 2. Lane C — the iterative `Derives` system IS polynomial calculus

The prior README said: "No published bound covers this iterative system —
this is the one place the claim is still alive." **That door is now
closed.**

- `Derives ⊆ PC` (PROVED): the only prima facie extra rule, `congr`, is
  simulatable at the same degree — any f vanishing on GF(3)^n of degree
  ≤ d has ideal membership through the field axioms x³ − x within
  degree d.
- `PC ⊆ Derives` (PROVED for d ≥ 3).
- Encoding translation (PROVED, verified numerically over GF(3)):
  root-of-unity translations fail in characteristic 3 (no primitive cube
  root of unity), but the native map y_v ↦ x_{v,1} + 2x_{v,2} works with
  explicit bounded-degree certificates, so `Derives`-degree(G) ≥
  indicator-PC-degree(G) whenever the latter is ≥ 4.

Consequence (CITED + composition): Lauria–Nordström (CCC 2017, Thm 3.7)
and Conneryd–de Rezende–Nordström–Pang–Risse (FOCS 2023, Thm 6.1 /
Cors 6.2, 6.4) apply **verbatim** to the iterative system: degree Ω(n) is
required on explicit bounded-degree graphs and a.a.s. on sparse random
graphs, over any field. **Fixed-degree completeness fails at every
constant degree d, provably** — not just at d = 4. This also reconciles
the flat degree-3 measurements at n ≤ 80
(`pvsnp-random-sparse-degree-2026-12-06.md`): the lower bounds are
asymptotic with tiny constants, and n ≤ 80 is far below the regime.
Every step in the Lane C report is labelled PROVED or CITED; zero
CONJECTURED.

## 3. Lanes B + D — measured completeness failure: an infinite family, minimal instance n = 22

(Naming note: issue #2's and Lane D's "M₃(C₇)" — 3 levels over C₇ — is
Lane B's "M₂(C7)" — 2 shadow levels. Same graph: n = 22, m = 42.)

- **Minimal counterexample, unique in reach.** Exhaustive sweep of all
  **223,951 connected 4-critical graphs on n ≤ 13** (own enumeration
  n ≤ 7; McKay/Lalonde catalogue for 8 ≤ n ≤ 13): **every one refuted at
  degree 4** — so no counterexample exists below n = 14. Within
  generalized Mycielskians, minimality and uniqueness at n = 22 are
  *proved*, and the graph is 4-critical (cannot be shrunk). χ = 4
  verified multiple independent ways; 0 proper 3-colourings
  (2,314-node exhaustive count); a proper 4-colouring verified
  edge-by-edge.
- **Against the rule system itself, not the implementation.** The
  shipped `Closure4` computes exactly the iterative `Derives` semantics;
  an independent dict-based engine reproduces the **bit-identical**
  saturated basis (rank 9,338), and the native Rust engine reproduces it
  exactly as well. Three implementations, two languages, one answer:
  saturated, no refutation. The repo's own `verify_closed` self-certifies
  the saturation, and `solve_graph` returns UNDECIDED — termination, not
  a timeout.
- **Infinite family.** M_r(C_{2l+1}) with r ≥ 2, l ≥ 3 — every member
  oracle-verified non-3-colourable, every degree-4 closure saturated at
  fixpoint with no refutation. Measured: M_r(C₇) for r = 2..6
  (n = 22..50), M₂–M₄(C₉), M₂–M₃(C₁₁). Fixed-degree-4 completeness fails
  on a two-parameter family, not one graph.

## 4. Lanes B + E — scheduling-artifact correction; degree growth measured 4 → 5, flat

- **M7 refutes at d = 4.** The earlier multi-hour caps were pure
  scheduling artifacts: FIFO breadth-first worklists fill most of the
  Θ(n⁴) monomial space before reaching the refutation, while
  degree-priority scheduling (same closure semantics, identical fixpoint
  and verdicts — only the discovery schedule differs) drives the
  derivation through low-degree lines first. Rust engine:
  **478,052 rows / 922k products / 0.18 s / 50 MB**; Python
  degree-priority: 62 s at 568,306 rows. Work on refuting instances is
  ~n^2.2–3.2 — *sublinear in the monomial space*. All nine previously
  capped random sparse UNSAT instances (n = 80–100) refute at d = 4 in
  < 0.07 s each. Cost at fixed degree on refuting instances is real and
  polynomial — but moot for the claim: the §3 family has no degree-4
  refutation at all, so for those the budget itself fails.
- **Degree growth measured, not hypothesized.** d_min(M₁(C₇)) = 4;
  d_min = 5 for M_r(C₇), r = 2..6 (d = 4 saturates, d = 5 refutes —
  M₆(C₇): 1.87M rows / 44 s / 188 MB, soundness-certified). M_2(C₉) and
  M_2(C₁₁) also refute at d = 5 (Lane B's caps stopped just short:
  164,060 vs the 165,940 rows needed). Exactly the "degree 3 +
  fold-depth" growth shape the Lean completeness theorem states — and
  the fixed-degree-4 claim denies. **No jump to degree 6 anywhere in
  computational reach.**

## 5. Lane F — the treewidth upper bound (the round's real theorem)

Attempting to prove unbounded degree growth on M_r(C_{2l+1}) produced
instead a rigorous *upper* bound:

- **PROVED:** every non-3-colourable graph of treewidth w has a
  Derives/PC refutation of degree ≤ max(3, 2(w+1)) over GF(3)
  (finite-domain dynamic-programming construction; machine-checked).
- **PROVED consequence:** DDeg(M_r(C_{2l+1})) = O(min(r, l)) — via two
  path decompositions with branches 8l+6 and 6r+8. Hence: fixed l — no
  unbounded growth in r (impossible, not merely unproven); fixed r — no
  unbounded growth in l; growth, if any, requires joint r,l → ∞ and is
  at most O(√n).
- **PROVED obstructions:** the FOCS'23 sparsity hypothesis fails on this
  family at constant scale (an induced 3×6 strip — 18 vertices, 20 edges —
  violates (18, 1/12)-sparsity for r ≥ 6, and the violation is
  scale-invariant in Δ); the large-girth route is inapplicable
  (4-cycles once r ≥ 2).
- **Reconciliation with §2:** the transferred Ω(n) lower bounds are real
  but govern high-treewidth expander-type families — *not* generalized
  Mycielskians, whose treewidth grows only with min(r,l). The empirical
  flatness at d = 5 through r = 6 is consistent with the mathematics on
  both sides: this family refutes fixed-degree-4 completeness
  concretely, but it is not a hard family for PC asymptotically — the
  published explicit families carry that weight.
- **CONJECTURED (low confidence):** joint growth may be Θ(min(r,l)); a
  uniform constant degree (even 5) is **not** ruled out.

## 6. Lane G — Lean formalization of the equivalence core (partial, honest)

Standalone Lean 4.31.0 package (`work/G/lean-equiv`, no mathlib):
multivariate GF(3) polynomials formalized; the multivariate reduced
uniqueness lemma proved (vanishing on GF(3)^n + exponents ≤ 2 ⟹ all
coefficients zero — the induction core of Lane C's encoding lemma).
Compiles, zero `sorry`, axioms `[propext, Quot.sound]` only. **Not yet
formalized:** the reduction algorithm and bounded-degree
ideal-membership witness (the degree-preservation half of Lane C's key
lemma).

## Honestly unresolved

- n = 14–21 *outside* the Mycielskian family: closed provably within
  generalized Mycielskians; randomized search (~415 additional
  4-criticals via local mutation, vertex-split expansion, edge-swap
  minimization) found nothing, but unconditional exhaustive enumeration
  is beyond reach (the 4-critical census explodes: 207,969 already at
  n = 13).
- d ≥ 5 verdicts on the higher saturated genmycs (M₃–M₄(C₉), M₃(C₁₁) at
  d = 5; anything at d = 6): not completed. No instance requiring degree
  ≥ 6 has been found in reach.
- The joint r,l → ∞ regime: no exact data on the diagonal sequence; both
  Θ(min(r,l)) and a uniform constant are consistent with current
  evidence.
- Lane G formalization: the degree-preservation half of the equivalence
  remains on paper only (see §6).
- A handful of large structured d = 4 runs (e.g. the largest Kneser
  instances) capped under FIFO and were not all rerun under
  degree-priority — recorded as unresolved measurements, not failures.

None of these affect the verdict: they concern edge cases of a claim
already refuted in its core.

## Bottom line

| component | verdict |
|---|---|
| Soundness of the closure (Lean) | ✓ proved, axiom-clean |
| Cost at fixed degree on refuting instances | ✓ cheap — degree-priority scheduling is sublinear in the monomial space; all FIFO caps were artifacts |
| Fixed-degree-4 completeness | ✗ **FALSE** — measured infinite counterexample family (M_r(C_{odd≥7}), r ≥ 2), minimal instance n = 22, three independent implementations in two languages |
| Completeness at any constant degree | ✗ **provably false** — Derives ≡ PC (Lane C), Ω(n) lower bounds transfer (hard families are expander-type, not Mycielskians) |
| Degree growth on Mycielskians specifically | bounded by O(min(r,l)) — measured flat at 5 through r = 6; cannot grow in r or l alone; possibly constant |
| P vs NP | open, as expected — this claim is dead with no residue supporting it |

**Corrections to earlier records, stated plainly.** Two earlier desk
readings are superseded: (a) "No published bound covers this iterative
system — the one place the claim is still alive" (README, 6 Dec) — closed
by the Derives ≡ PC equivalence; (b) the "brutal ×14–15 cost growth" and
M7-unresolved readings of the degree-sweep record — substantially a FIFO
scheduling artifact; M7 refutes at d = 4 in 0.18 s. The honest positive
residue: the M_r(C_{odd≥7}) degree-growth measurements (d_min 4 → 5) are
new small-scale data points for the proof-complexity literature on PC
refutations of colouring, and the exact Derives ≡ PC equivalence is worth
a footnote.

## Artefacts

- `work/A` — Lean audit: per-target build logs, 1,126-theorem axiom table.
- `work/B` — 170 measured runs, scheduling findings, degree-4 saturation
  family.
- `work/C` — Derives ≡ PC equivalence + encoding transfer (paper proof).
- `work/D` — minimal counterexample n = 22 (edges, certificates),
  exhaustive n ≤ 13 sweep, verbatim solver outputs.
- `work/E` — native Rust engine; all big computations resolved.
- `work/F` — treewidth upper bound, growth obstructions
  (`check_structure.py` prints `ALL CHECKS PASSED`).
- `work/G` — Lean formalization core (partial).
- `work/consolidated/VERDICT-2026-12-06.md` — consolidated verdict.
