# PVSNP prove-or-break — random sparse graphs under the iterative closure (desk lane, 6 Dec 2026)

**Question.** The one family this campaign had not measured: random sparse
graphs — exactly where published theory predicts degree growth for
fixed-degree refutation systems (Conneryd, de Rezende, Nordström, Pang &
Risse, FOCS 2023: one-shot PC/NS refutations of 3-colourability on sparse
random graphs need degree Ω(n)). If the repo's *iterative* `Derives`
closure also needs growing degree there, fixed-degree completeness is
dead on every reading. If it stays flat, that is the first genuinely
pro-claim evidence in the campaign.

**Method.** G(n, p) graphs at constant average degree c ∈ {4.8, 5.0}
(p = c/(n−1); just above the 3-colourability threshold ≈ 4.69), n from
15 to 80, deterministic seeds. Every instance was verified genuinely
non-3-colourable by the desk DSATUR oracle (node limit 20M; 0 LIMIT
verdicts) *before* measuring; 3-colourable draws were discarded from
measurement (82 drawn → 71 UNSAT measured, 11 SAT). Each UNSAT instance
was flagged for containing a K4 subgraph (a K4 alone refutes at degree 3,
so the K4-free stratum — 29 instances — is the sharp one). Minimum
refutation degree was measured with the desk `IterativeClosure` engine
(the repo's `Derives` semantics, from
`~/workspace/tools-bin/pvsnp/desk-tests/degree-sweep/gf3closure.py`),
testing d = 3, 4, 5, 6 in increasing order and stopping at the first
refutation. Caps per degree: 600 s wall, 12M basis entries, 30M
products, monomial-space cap 4.5M. **No closure run hit any cap — every
instance refuted at the first degree tested, so d = 4, 5, 6 were never
reached.** Separately, the repo's own unmodified `solve_graph`
(`experiments/quartic_bridge_SAT.py`, imported read-only, subprocess
timeout 600 s, 6 GB address-space cap) was run on the same instances at
n ≥ 25.

**Validation gates (re-run in this environment before trusting any
number).** M4: d = 3 → no_refutation, d = 4 → refuted with 1,129 basis
rows (matches the earlier sweep exactly). M5: d = 3 → no_refutation.
Three SAT random controls (n = 20): no refutation at d = 3 or d = 4.
The engine's behaviour is unchanged from the validated sweep.

## Results — iterative closure: d_min is FLAT at 3

**All 71 oracle-verified UNSAT instances refuted at degree 3** — not 4,
3 — across n = 15…80, at both densities, including all 29 K4-free
instances and both n = 80 instances. There is no degree growth anywhere
in the measured range; there is not even a single instance needing the
claim's degree 4.

Cost at the refuting degree (d = 3) grows, but stays well inside the
Θ(n³) degree-3 monomial space:

| n | instances | basis rows at refutation (min/med/max) | max products | max wall | d = 3 monomial space |
|---|---|---|---|---|---|
| 15 | 16 | 408 / 563 / 610 | 731 | 0.8 s | 801 |
| 20 | 22 | 714 / 997 / 1,102 | 1,236 | 0.5 s | 1,751 |
| 25 | 8 | 1,244 / 1,678 / 1,858 | 2,021 | 0.3 s | 3,251 |
| 30 | 7 | 1,961 / 2,279 / 2,444 | 2,568 | 1.1 s | 5,426 |
| 35 | 3 | 3,432 / 7,739 / 7,823 | 18,275 | 14.9 s | 8,401 |
| 40 | 3 | 4,109 / 4,200 / 5,161 | 5,403 | 1.4 s | 12,301 |
| 50 | 5 | 6,508 / 7,071 / 18,024 | 37,470 | 16.5 s | 23,376 |
| 60 | 5 | 10,467 / 29,636 / 33,794 | 76,955 | 77.1 s | 39,651 |
| 80 | 2 | 17,704 / — / 19,026 | 19,465 | 1.5 s | 91,801 |

Two honest caveats on cost: several instances refute only near the end
of the closure computation (n = 35: 7,823 rows of an 8,401 space;
n = 60: 33,794 of 39,651), so worst-case d = 3 cost approaches full
saturation of a Θ(n³) space — polynomial at degree 3, but with no
headroom guarantee; and basis-row counts vary by two orders of magnitude
between instances of the same n (the refutation is found when the
derivation of the graph's 4-critical core completes, and core size is
instance-dependent).

Full per-instance table (seed, m, avg degree, K4 flag, d_min, cost,
repo-solver outcome) is in the raw results:
`results_random.jsonl` + `random_instances.json` +
`results_random_repo.jsonl` in the degree-sweep directory.

## Results — the repo's own solver on the same instances

23 of the 33 instances at n ≥ 25 were attempted (driver stopped after
the n = 50 pattern was established; the remaining 10 — 1 at n = 50,
2 at n = 50/c = 4.8, 5 at n = 60, 2 at n = 80 — were **not attempted**,
which is recorded here as such, not as any kind of verdict).

- **22 UNSAT, 1 TIMEOUT, 0 UNDECIDED, 0 SAT.** Every completed run
  ended by "unconditioned constant refutation" — the degree-4 closure
  refuted the instance outright and the greedy conditioning layer never
  engaged.
- Solver time grows steeply: ~3–8 s at n = 25, 12–47 s at n = 30,
  80–104 s at n = 35, 160–181 s at n = 40, then at n = 50 one instance
  finished at 533 s (256,669 multiplications) and the next **timed out
  at the 600 s cap**.

So the shipped solver's practical wall on this VM is n ≈ 50 — on
instances the underlying mathematics refutes at degree 3. The failure
mode is pure cost in the repo's bitset implementation, not wrong or
missing verdicts.

## Why this does not contradict the FOCS 2023 lower bound

The Ω(n) bound governs the *one-shot* span (all products formed in one
step). The desk's one-shot measurements agree with that world (M4 needs
one-shot degree 6). The iterative closure is a strictly stronger system:
it multiplies *derived* polynomials step by step and replaces
polynomials by equal normal forms for free, which lets a degree-3
derivation simulate what is a high-degree one-shot refutation. What
these measurements add is *where* the iterative system's power comes
from on random graphs: a sparse random non-3-colourable graph's
obstruction is a bounded, locally-witnessed 4-critical core, and in all
71 samples that core needed zero "costly folds" (the mechanism that
forces degree 4 on the Mycielski tower and degree ≥ 5 on the verified
M₃(C₇) counterexample). Random sampling at n ≤ 80 essentially never
produces fold-heavy cores — which is also the limit of this experiment's
power (below).

## Verdict

**The predicted degree growth does not exist on random sparse graphs
under the repo's semantics. d_min = 3 — flat, and below the claim's
degree 4 — for every one of 71 instances out to n = 80.** This kills
the "degree grows on random graphs" attack on the iterative reading,
and it is the strongest pro-claim result of the campaign: the family
theory singled out as the hard case for fixed-degree systems is, under
this closure, uniformly easy in degree.

**It does not prove the claim, and it does not rescue the solver:**

1. **Completeness still fails where it was already shown to fail** —
   on structured, fold-heavy graphs: the Mycielski tower needs degree
   4 (and its cost explodes there), and the verified M₃(C₇)
   counterexample (n = 22) makes the repo's solver terminate
   UNDECIDED. Random graphs were never where the counterexample was
   going to live; this experiment had low power against the actual
   gap, and its flat result is fully consistent with the gap being
   real but structurally rare.
2. **The shipped solver still does not decide in practical time.**
   Its own closure implementation times out at 600 s on an n = 50
   random graph that the mathematics refutes at degree 3. "Polynomial
   degree" is not "polynomial-time solver as implemented", and no
   general polynomial cost bound for the iterative closure at fixed
   degree has been proven — near-saturation instances show the cost
   can approach the full monomial space.
3. **Finite range.** n ≤ 80, two densities, 71 instances. An
   asymptotic iterative-degree lower bound, if one exists, is not
   excluded by sampling at these sizes; it is only made less plausible
   as the explanation of the claim's failure.

**Campaign bottom line, updated:** the claim now survives *both*
structured families (degree flat at 4, cost explodes) *and* random
sparse graphs (degree flat at 3) on the degree axis. Its refutation
stands on the two grounds already established: no completeness theorem
— with a verified terminating-UNDECIDED counterexample on a structured
graph — and cost explosion at fixed degree in the actual
implementation, reconfirmed here by the repo solver's n ≈ 50 wall.

## Artefacts

- Code: `~/workspace/tools-bin/pvsnp/desk-tests/degree-sweep/`
  (`sweep_random.py` — generator + oracle + measurement;
  `run_repo_random.py` + `repo_solver_one.py` — repo-solver driver;
  engine/oracle in `gf3closure.py`, unchanged from the validated sweep)
- Raw results: `results_random.jsonl` (all draws + degree events),
  `random_instances.json` (every drawn instance with edge lists),
  `results_random_repo.jsonl` (repo-solver verdicts), logs
  `sweep_random.log`, `sweep_random_ext.log`, `run_repo_random.log` —
  all in the same directory.
- Machine: this VM, ~7 GB RAM, pure-Python sparse linear algebra over
  GF(3) (desk engine); repo solver run unmodified under a 600 s
  subprocess timeout and a 6 GB address-space cap. The vendored repo
  was never modified.
