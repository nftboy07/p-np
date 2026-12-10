# PVSNP — independent verification + impossibility proof (10 Dec 2026)

Lane: fully independent reproduction — new engine written from the mathematical
semantics with zero code shared with zizorobotics/pvsnp or the prior desk, all
validation gates re-run, all measurements re-taken. **This record ships its
artefacts**: everything below is reproducible from `verification/` in this
repository. This is the first record in the campaign whose evidence is
checkable by a reader without access to the original machine.

## What this lane adds beyond the earlier records

1. **Independent reproduction, bit-exact.** The n=22 counterexample saturates
   identically under a from-scratch engine: same dimension, same product
   count, two different scheduling orders.
2. **The impossibility proof, assembled end-to-end with every step labelled
   PROVED / CITED / MEASURED** — see `verification/IMPOSSIBILITY-PROOF.md`.
   Two of the steps the prior investigation left soft are hardened here:
   the Derives ⊆ PC simulation is proved in full (key lemma written out),
   and the encoding transfer is upgraded from "~90%, finite check
   uncomputed" to certain-by-algebra (radicality + finite-field
   Nullstellensatz; no computation is even needed).
3. **The d=5 measurement the earlier caps missed**, in seconds, with the
   scheduling-artifact explanation independently reproduced.

## Verification artefacts (in `verification/`)

- `gf3ind.py` — independent iterative-closure engine (sparse dict
  polynomials over GF(3), echelon basis, FIFO or degree-priority
  scheduling), exact DSATUR-free backtracking oracle, graph constructors.
- `validate.py` — validation gates. All pass:
  - monomial multiplication/reduction vs naive exponent arithmetic,
    20,000 random products;
  - oracle vs brute force on all 64 four-vertex graphs + 300 random
    graphs (n=5..8), witness validity independently checked;
  - closure soundness on all 64 four-vertex graphs at d=3 and d=4 —
    no 3-colourable graph ever refuted;
  - K4 refutes at d=3 exactly; Mycielski M4 saturated at d=3
    (self-certified), refuted at d=4;
  - SAT controls (C5, even wheel C6, Petersen) never refute.
- `attack.py` — the counterexample reproduction (below).
- `deg5.py` — degree-5 measurement + scheduling-order control.
- `family.py` — the issue's family table re-measured.
- `IMPOSSIBILITY-PROOF.md` — the full proof document.

## Headline measurements (this lane, independent engine)

M₃(C₇) — issue #2's graph, construction verified edge-for-edge identical
to the issue's generator; n=22, m=42, triangle-free, exactly 0 proper
3-colourings by exhaustive count, χ=4 by a verified 4-colouring:

| run | result | rows | mults | wall |
|---|---|---|---|---|
| d=4, FIFO | **saturated — no refutation** | 9,338 | 19,866 | 1.6 s |
| d=4, degree-priority | **saturated — identical invariant** | 9,338 | 19,866 | 3.1 s |
| d=5, degree-priority | **refuted** | 20,103 | 44,989 | 6.0 s |

Independent `verify_closed` saturation certificate passes at d=4: the
missing 1 is not an unfinished computation. The minimum refutation degree
of M₃(C₇) is exactly 5 — the graph is refutable, but not at the claim's
degree. The multi-hour d=5 caps in the earlier desk records were FIFO
scheduling artifacts, as the final-round report concluded — reproduced
here independently in pure Python.

Cross-checks with the repo's own unmodified code: `Closure4` refuted=False,
`verify_closed` True, `solve_graph` UNDECIDED ("greedy prefix cannot be
extended; no backtracking") — verbatim reproduction of issue #2.

Positive control M₂(C₅) (Grötzsch) refutes at d=4 in the same engine —
the boundary case is genuine, not an engine-wide failure.

## Lean audit spot verification (direct grep of the vendored tree)

- zero `sorry`; one `native_decide` confined to GuardedPooling (matches
  the prior audit);
- every `Derives 4 … const 1` theorem is restricted-class (`Built`,
  `BuiltM 1`, `chain k`, `ER`) — verbatim in PCTight/PCHajosBudget/PCEdgeRes;
- strongest completeness `PCHajosThm.refuted_some_degree` is existential
  in the degree (∃k, answerT G (3+k)) — verbatim;
- the universal fixed-degree statement is confirmed absent.

## Verdict impact

Nothing in this lane softens the verdict; everything hardens it. The
claim's refutation now stands on (a) a bit-exactly reproduced small
counterexample with shipped artefacts, and (b) a proof chain whose two
previously soft steps are closed in `verification/IMPOSSIBILITY-PROOF.md`.
