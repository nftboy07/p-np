# P vs NP — Prove-or-Break Investigation

Independent investigation of the claim in [zizorobotics/pvsnp](https://github.com/zizorobotics/pvsnp)
(commit `bd8740e`, vendored and pinned for all tests): that graph 3-colourability is
decided in polynomial time by a GF(3) degree-4 polynomial-closure solver, with a
~23k-line Lean 4 development claimed to formalise it.

**Our goal is to prove it if it can be proved.** Every lane below was run to
destruction in both directions — proof audit, counterexample hunt, published
lower bounds, and direct measurement. Findings are published either way.

## Verdict so far (6 Dec 2026)

1. **The Lean proof does not prove P = NP — settled.** The closure refuter is
   proven *sound* and *polynomial-cost at fixed degree*, but completeness is
   proven only at degree 3 + an unbounded fold-depth `k`, and at fixed degree 4
   only for a restricted graph class. The missing statement — fixed-degree
   completeness at polynomial cost, jointly — is not in the tree. The repo
   itself concedes this, and the author's HEAD commit is literally "Remove
   disputed completeness statement from implementation table".

2. **The one-shot Nullstellensatz / polynomial-calculus reading is refuted by
   published results — settled.** Conneryd, de Rezende, Nordström, Pang &
   Risse (FOCS 2023): PC/NS refutations of 3-colourability on sparse random
   graphs need degree Ω(n) on any field. Lauria & Nordström (CCC 2017):
   explicit graphs needing PC degree Ω(n).

3. **A concrete counterexample is independently verified.** GitHub issue #2's
   generalised Mycielskian M₃(C₇) (n=22, triangle-free, χ=4 exactly — verified
   three independent ways) saturates the degree-4 closure with no refutation,
   and the repo's own unmodified solver terminates with **UNDECIDED** on it.

4. **Under the repo's own iterative `Derives` semantics, minimum degree is
   FLAT on every structured family measured** (K4, odd wheels, Hajós-join
   chains, Mycielski M4–M6, n up to 47). What explodes is the *cost* at fixed
   degree 4: the monomial space grows ×14–15 per Mycielski step. No published
   bound covers this iterative system — this is the one place the claim is
   still alive.

## In flight

- Lean toolchain build + axiom check (download interrupted; resumes on
  network recovery).

## Random sparse graphs — DONE (6 Dec 2026)

The decisive experiment ran: 71 oracle-verified non-3-colourable random
sparse graphs (n = 15–80, incl. 29 K4-free) under the repo's iterative
semantics. **Minimum refutation degree is FLAT at 3 — no growth at all,**
below even the claim's degree 4. This is the strongest pro-claim evidence
produced anywhere so far, and it does not contradict FOCS 2023 (that bound
governs the one-shot system). It still does not rescue the claim: the
verified M₃(C₇) counterexample and the missing completeness theorem stand,
and the shipped solver itself dies on cost (600 s timeout at n = 50 on
graphs the math refutes at degree 3). Full record:
`evaluations/pvsnp-random-sparse-degree-2026-12-06.md`.

## P-256 ECDLP challenge

The same desk verified the `ECDLP-PROOF-V01` challenge point
(hash_to_curve("p-256 is broken"), RFC 9380) byte-for-byte and audited
P-256 against every known weak-curve class: it passes all of them.
Provenance + literature dossier: `provenance-and-literature-2026-12-06.md`.

## Records

- `evaluations/pvsnp-2026-12-05.md` — initial evaluation of the claim
- `evaluations/pvsnp-lean-audit-2026-12-05.md` — Lane A: full Lean audit
  (22,914 lines, ~1,113 theorems, zero sorry/custom axioms)
- `evaluations/pvsnp-counterexample-hunt-2026-12-05.md` — Lane B: static
  refutation, 31-instance oracle-verified battery, issue #2 verification
- `evaluations/pvsnp-lower-bounds-2026-12-06.md` — published lower bounds
- `evaluations/pvsnp-degree-sweep-2026-12-06.md` — minimum-degree measurement
  under both closure semantics
- `evaluations/pvsnp-random-sparse-degree-2026-12-06.md` — random sparse
  graphs under the iterative semantics: degree flat at 3 (see above)
- `evaluations/pvsnp-model-swarm-2026-12-05.md` — independent model review
  (transport-blocked, honest zero)
- `evaluations/pvsnp-devin-lane-2026-12-05.md` — Devin lane record
- `harvest/` — everything public about the claim: GitHub, X/Twitter, web
  (one substantive external review exists; zero independent uptake)

All verdicts are oracle-verified or source-pinned. Timeouts and compute caps
are recorded as "unresolved", never as negatives.
