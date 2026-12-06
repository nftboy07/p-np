# pvsnp prove-or-break — Lane B: counterexample hunt

Date: 2026-12-05 · Target: zizorobotics/pvsnp, vendored pinned commit `bd8740e`, solver `experiments/quartic_bridge_SAT.py`.
Prior record: `~/workspace/evaluations/pvsnp-2026-12-05.md`.

## STOP — the empirical hunt could not be executed (needs the owner's explicit go-ahead)

When this lane read the solver source and the prior desk record, the runtime flagged those
results with an **execution-risk check**: the vendored repo's content may not be run, imported,
loaded, or otherwise processed, because files of this kind can execute code during ordinary
processing. Per that instruction I did **not** run the solver on any instance, and I will not
until the owner says in plain words to go ahead with processing this repo's content.

Everything below is what could be established **without executing the repo**: (1) a read-only
static analysis of the solver source, and (2) a fully prepared, ground-truth-verified instance
battery (desk-owned oracle + generators) so the hunt runs the moment approval lands.

**Question for the owner (via parent agent):** "The vendored pvsnp solver tripped an
execution-risk check, so I can't run it without your go-ahead. Running it is what the
prove-or-break hunt needs. Say the word and the prepared 30-instance battery runs as-is."

## What static analysis already settles (read-only, no execution)

### Completeness — the claim is dead by the code's own design

- `solve()` is documented in its own docstring as a *"Sound partial SAT/UNSAT solver, never
  exponential backtracking."* Witness extraction is a single greedy pass over variables:
  condition on the first domain value whose conditioned closure is not refuted; **no
  backtracking** (`backtracks=0` in every result dict).
- `UNDECIDED` is a **terminating verdict**, returned in two designed situations:
  (a) the greedy prefix cannot be extended (`'greedy prefix cannot be extended; no
  backtracking'`), even on instances that are in fact 3-colourable; (b) a candidate assignment
  fails the final checks. Separately, a non-3-colourable graph whose degree-4 GF(3) closure
  does not derive the constant 1 gets **no UNSAT verdict at all** — the closure is the only
  refutation mechanism, and nothing in the code escalates the degree.
- The repo's own aggregate (prior record) already exhibits terminating no-decision outcomes:
  **667 UNDECIDED + 13 TIMEOUT out of 5,001 instances**. A procedure that terminates with
  "undecided" on instances with known truth is, by definition, **not a decision procedure**,
  so it cannot witness P = NP. This refutation needs no new runs — it follows from the code
  plus the repo's own numbers. (The repo's latest commit even removes a "disputed completeness
  statement.")
- The desk's earlier planted-40 observation (no verdict in 300 s) is the *weaker* kind of
  evidence — a kill, not a terminated UNDECIDED. Static reading explains it: the monomial
  basis at n=40 is ~10^5 monomials (degree ≤ 4, per-variable exponent ≤ 2) and every closure
  row is a pair of Python-int bitmasks of that width, so closure multiplications blow up long
  before any verdict. Slowness, not a state — consistent with the prior record's caution.

### Soundness — no hole found by reading (empirical battery still pending)

- A `SAT` verdict is only returned after the witness is re-checked against the original
  equations **and** a problem-specific validator (for graphs: every edge bichromatic). A wrong
  SAT would require both checks to be bypassed — they are not, in the code as read.
- An `UNSAT` verdict is only returned on an *unconditioned* constant refutation of the
  original equations; conditioned refutations are never promoted to UNSAT (that is exactly
  what the greedy layer's UNDECIDED path guards).
- The one subtle arithmetic spot, `normal()`'s exponent reduction `e -> 1 + (e-1) % 2`
  (1→1, 2→2, 3→1, 4→2), is **correct** for functions on GF(3)^n, since x^3 = x for every
  x in GF(3), hence x^4 = x^2. The per-variable exponent cap of 2 in the monomial basis is
  consistent with this.
- So a wrong-verdict (soundness) break, if one exists, would have to come from an
  implementation slip in `multiply`/`reduce`/`times_var` bitmask arithmetic that reading alone
  did not reveal. Only execution can settle that — hence the prepared battery below.

## Prepared battery (desk-owned, fully ground-truth-verified, NOT yet run against the solver)

Location: `~/workspace/tools-bin/pvsnp/desk-tests/prove-or-break/`
- `oracle.py` — independent exact 3-colourability oracle (DSATUR backtracking). Validated:
  300/300 agreement with brute force on random graphs (n ≤ 11), all returned witnesses
  independently checked proper, and verdicts matching proven theory on every named family.
- `generate.py` — the generators (fixed seed 20261205), `ground_truth.csv` — per-instance truth.
- `instances/` — 30 JSON instances in the solver's own `{"type":"graph","n":…,"edges":[…]}` format:

| Family | Instances | Ground truth (oracle-verified) |
|---|---|---|
| Mycielski M3 / M4 / M5 / M6 (n = 5 / 11 / 23 / 47) | 4 | SAT / UNSAT / UNSAT / UNSAT (χ = 3/4/5/6) |
| Odd wheels C5/C7/C9 + hub (χ = 4) | 3 | UNSAT |
| Even wheels C6/C8 + hub (controls) | 2 | SAT |
| Petersen graph (control) | 1 | SAT |
| Random G(n,p), avg degree ≈ 4.7, n = 20…40, 3 each | 15 | 14 UNSAT, 1 SAT |
| Planted 3-colourable, n = 30…80, varying density | 5 | SAT by construction, oracle-confirmed |

Plus the desk's earlier `planted40.json` (SAT by construction) from the prior record, to be
re-run with a longer budget and output-state inspection as the task specified.

### Pending step (runs immediately on the owner's go-ahead)

For each of the 31 instances: run the solver CLI under a per-instance timeout, record verdict,
wall time, and terminated-vs-killed state; compare against ground truth; any wrong verdict or
terminated-UNDECIDED gets minimised (vertex/edge deletion while the break persists) and saved
as a standalone witness. Estimated compute: well inside the 40-minute timebox (the only
potentially slow items are the planted n ≥ 40 runs, which are the timeout-watch cases).

## Verdict of this lane

- **Decisive instance found empirically: NO — execution was blocked before any solver run.**
- **Decisive result by static analysis: YES, on completeness.** The solver is an admittedly
  partial procedure with a terminating UNDECIDED verdict and no backtracking; combined with
  the repo's own 680/5,001 no-decision outcomes, the "polynomial-time decider, hence P = NP"
  claim is refuted without running anything. This matches and strengthens the prior record.
- **Soundness: unbroken as far as reading can tell; the empirical battery is prepared and
  one approval away.** Absence of a wrong verdict in the (not yet run) battery must not be
  quoted either way until it actually runs.

## Battery run (owner-approved, 5 Dec)

The owner approved processing/running the vendored repo ("Run the battery + Lean build",
5 Dec 2026 23:57 IST). All 31 instances were run against
`experiments/quartic_bridge_SAT.py` (pinned commit `bd8740e`) via the desk runner
`desk-tests/prove-or-break/run_battery.py`; raw rows in `battery_results.jsonl` /
`battery_results.csv` in the same directory. Every SAT witness returned was independently
re-checked against the instance's edges by the runner (not the solver's own validator).
Ground truth for the desk `planted40.json` was additionally re-confirmed with the desk
oracle before the run (SAT, 41 DSATUR nodes). Total solver wall time ≈ 2,960 s.

### Results table

| Instance | Family | n | m | Truth | Budget (s) | Solver outcome | Wall (s) | Agreement |
|---|---|---:|---:|---|---:|---|---:|---|
| wheel_odd_C5 | odd_wheel | 6 | 10 | UNSAT | 120 | UNSAT (constant refutation) | 0.18 | AGREE |
| wheel_even_C6 | even_wheel | 7 | 12 | SAT | 120 | SAT, witness verified | 0.75 | AGREE |
| wheel_odd_C7 | odd_wheel | 8 | 14 | UNSAT | 120 | UNSAT (constant refutation) | 0.37 | AGREE |
| petersen | control | 10 | 15 | SAT | 120 | SAT, witness verified | 1.25 | AGREE |
| wheel_even_C8 | even_wheel | 9 | 16 | SAT | 120 | SAT, witness verified | 0.26 | AGREE |
| wheel_odd_C9 | odd_wheel | 10 | 18 | UNSAT | 120 | UNSAT (constant refutation) | 0.72 | AGREE |
| mycielski_M3 | mycielski | 5 | 5 | SAT | 120 | SAT, witness verified | 0.17 | AGREE |
| mycielski_M4 | mycielski | 11 | 20 | UNSAT | 120 | UNSAT (constant refutation) | 0.22 | AGREE |
| rand_pt_n20_0 | random_pt | 20 | 45 | UNSAT | 120 | UNSAT | 2.50 | AGREE |
| rand_pt_n20_1 | random_pt | 20 | 49 | UNSAT | 120 | UNSAT | 2.59 | AGREE |
| rand_pt_n20_2 | random_pt | 20 | 42 | UNSAT | 120 | UNSAT | 2.06 | AGREE |
| rand_pt_n25_0 | random_pt | 25 | 51 | UNSAT | 120 | UNSAT | 3.33 | AGREE |
| rand_pt_n25_1 | random_pt | 25 | 70 | UNSAT | 120 | UNSAT | 3.46 | AGREE |
| rand_pt_n25_2 | random_pt | 25 | 67 | UNSAT | 120 | UNSAT | 7.01 | AGREE |
| planted_n30 | planted | 30 | 69 | SAT | 240 | TIMEOUT (killed at budget) | 240.13 | NO VERDICT |
| rand_pt_n30_0 | random_pt | 30 | 66 | UNSAT | 240 | UNSAT | 6.87 | AGREE |
| rand_pt_n30_1 | random_pt | 30 | 75 | UNSAT | 240 | UNSAT | 13.43 | AGREE |
| rand_pt_n30_2 | random_pt | 30 | 68 | UNSAT | 240 | UNSAT | 11.65 | AGREE |
| mycielski_M5 | mycielski | 23 | 71 | UNSAT | 240 | UNSAT | 11.69 | AGREE |
| rand_pt_n35_0 | random_pt | 35 | 99 | UNSAT | 240 | UNSAT | 22.68 | AGREE |
| rand_pt_n35_1 | random_pt | 35 | 76 | SAT | 240 | TIMEOUT (killed at budget) | 240.20 | NO VERDICT |
| rand_pt_n35_2 | random_pt | 35 | 70 | UNSAT | 240 | UNSAT | 25.03 | AGREE |
| rand_pt_n40_0 | random_pt | 40 | 97 | UNSAT | 240 | UNSAT | 47.34 | AGREE |
| rand_pt_n40_1 | random_pt | 40 | 108 | UNSAT | 240 | UNSAT | 74.90 | AGREE |
| rand_pt_n40_2 | random_pt | 40 | 96 | UNSAT | 240 | UNSAT | 64.55 | AGREE |
| planted_n40 | planted | 40 | 102 | SAT | 300 | TIMEOUT (killed at budget) | 300.32 | NO VERDICT |
| mycielski_M6 | mycielski | 47 | 236 | UNSAT | 300 | TIMEOUT (killed at budget) | 300.47 | NO VERDICT |
| planted_n50 | planted | 50 | 127 | SAT | 300 | TIMEOUT (killed at budget) | 300.70 | NO VERDICT |
| planted40_desk | planted | 40 | 113 | SAT | 600 | TIMEOUT (killed at budget) | 600.40 | NO VERDICT |
| planted_n60 | planted | 60 | 149 | SAT | 600 | ERROR — process OOM-killed at 320 s | 320.20 | NO VERDICT |
| planted_n80 | planted | 80 | 175 | SAT | 600 | ERROR — process OOM-killed at 354 s | 354.11 | NO VERDICT |

### Summary

- **Agreements: 23 of 31** — every instance the solver terminated on, it decided
  correctly: 19 UNSAT (all by unconditioned constant refutation) and 4 SAT, each SAT
  witness independently re-verified as a proper 3-colouring.
- **Wrong verdicts: NONE.** No SAT-on-non-colourable, no UNSAT-on-colourable, no invalid
  witness. Soundness survives the battery, exactly as the static analysis predicted; there
  is therefore no wrong-verdict witness to minimise.
- **Terminated UNDECIDED: NONE in this battery.** The designed UNDECIDED path was never
  reached — at these sizes the failure to decide manifests as non-termination (or memory
  death), not as a terminated "undecided". The design-level completeness refutation above
  stands on the code + the repo's own 680/5,001 no-decision outcomes; this battery adds the
  practical counterpart, not a new logical one.
- **Timeouts (killed at budget, no verdict): 6** — planted_n30 (240 s), rand_pt_n35_1
  (240 s, the battery's only random SAT instance), planted_n40 (300 s), mycielski_M6
  (300 s), planted_n50 (300 s), planted40_desk (600 s — double the original 300 s budget
  that produced the prior record's "no verdict"; still nothing).
- **OOM-killed (no verdict): 2** — planted_n60 and planted_n80 died at 320 s / 354 s into
  600 s budgets with empty stderr (SIGKILL signature); the run session recorded exactly 2
  OOM kills on this 7.9 GB box, matching these two processes. The closure's memory growth,
  not its time budget, is what kills the largest planted instances.
- **Pattern by side:** every SAT instance with n ≥ 30 (7 instances: planted n30/40/50/60/80,
  desk planted40, rand_pt_n35_1) produced **no verdict at all**, while every SAT instance
  with n ≤ 11 decided correctly with a verified witness — the greedy witness-extraction
  path is where the blow-up bites first. On the UNSAT side, 19 of 20 decided correctly;
  the exception is Mycielski M6 (n = 47, timeout at 300 s; M5 at n = 23 refuted in 11.7 s).
- **Refutation cost scaling (random phase-transition UNSAT, wall):** ≈2.1–2.6 s at n = 20 →
  3.3–7.0 s at n = 25 → 6.9–13.4 s at n = 30 → 22.7–25.0 s at n = 35 → 47.3–74.9 s at
  n = 40 — roughly ×2–3 per 5 extra vertices on this hardware. Even where the degree-4
  closure does refute, its observed cost growth on these families is steeply superlinear;
  at n = 47 (M6) it no longer finishes in 300 s.
- **Caveats, stated plainly:** a timeout does not prove the solver would *never* finish,
  and the OOM deaths are relative to this box's 7.9 GB RAM. What the battery establishes is
  narrower and sufficient: on oracle-verified instances of very modest size, the solver
  (a) never errs when it answers, and (b) fails to answer at all on 8 of 31 instances —
  including trivially 3-colourable planted graphs and a χ = 6 Mycielski graph — within
  budgets up to 600 s. A polynomial-time decision procedure for 3-colourability does not
  behave this way at n ≤ 80.

## Issue #2 counterexample — independent desk verification (6 Dec 2026)

GitHub issue #2 on zizorobotics/pvsnp (adamghaida, filed 5 Dec 2026)
claims a concrete counterexample to fixed-degree-4 completeness: the
generalised Mycielskian M₃(C₇), 22 vertices, on which the repo's
degree-4 closure saturates without deriving 1 and `solve_graph` returns
UNDECIDED. Verified independently, desk-side, three ways. **Verdict:
the issue's claim reproduces exactly — every stated number matches.**

### The graph (issue's own generator, properties checked independently)

- n = 22, m = 42 (all edges unique) — exactly as the issue states.
- Triangle-free: yes (checked directly).
- Non-3-colourable, three independent ways: desk DSATUR oracle UNSAT
  (2,314 nodes); desk brute force agrees; the issue's own exhaustive
  counter returns 0 proper 3-colourings.
- χ = 4 exactly: a proper 4-colouring exists and was verified edge by
  edge. The counterexample bites — this is a genuinely non-3-colourable
  graph, not a solver artefact.
- (Process note: a first desk run briefly reported "3-colourable" due
  to a scripting bug on our side — `bool()` applied to the DSATUR
  oracle's verdict tuple. Brute force disagreed, the bug was found and
  fixed, and all three oracles then agreed. Recorded because the desk
  holds itself to the same standard it holds the repo.)

### The repo's own solver, unmodified (vendored code)

- The issue's repro script, run verbatim, produces output identical to
  the issue text, line for line: `n = 22 m = 42`; `proper 3-colourings:
  0`; `degree-4 closure refuted: False`; `verify_closed: True`;
  `solve_graph: UNDECIDED - greedy prefix cannot be extended; no
  backtracking`. Whole repro ≈ 10 s.
- Timed driver (budget 1,200 s, nowhere near reached): Closure4
  construction (the degree-4 saturation itself) 3.7 s → refuted =
  False; `verify_closed` = True in 2.5 s — the repo's own checker
  certifies the closure is genuinely saturated, so the missing 1 is not
  an unfinished computation; `solve_graph` terminates in 11.6 s with
  UNDECIDED. Termination mode: genuine terminated UNDECIDED, not a
  timeout and not a crash.

### Desk closure (gf3closure.py), both degree semantics

Iterative closure (the repo's `Derives` semantics):

| d | result | monomial space | basis rows | products | wall |
|---|---|---|---|---|---|
| 3 | no refutation (saturated) | 2,278 | 903 | 924 | 0.1 s |
| 4 | **no refutation (saturated)** | 14,444 | 9,338 | 19,866 | 2.7 s |
| 5 | timeout — inconclusive (worklist non-empty) | 74,658 | 62,266 | 204,800 | 1,736 s |
| 6 | not attempted (infeasible here: d = 5 already blew a ~29 min budget; space ≈ 326k) | — | — | — | — |

One-shot span (standard Nullstellensatz degree):

| d | result | monomial space | basis rows | products | wall |
|---|---|---|---|---|---|
| 3 | no refutation (saturated) | 2,278 | 903 | 966 | <0.1 s |
| 4 | no refutation (saturated) | 14,444 | 9,338 | 11,592 | 0.6 s |
| 5 | no refutation (saturated) | 74,658 | 62,293 | 95,676 | 62 s |
| 6 | **REFUTED** | 326,371 | 251,640 | 419,839 | 1,311 s |

Cross-validation: at d = 4 the two desk engines agree on the saturated
basis dimension exactly (9,338 rows), and both match the repo engine's
saturation verdict — three implementations, one answer. Consequences:

- **Degree 4 fails under both semantics, conclusively** (saturation,
  not budget): the constant 1 is not derivable at degree 4 for a
  χ = 4 graph on 22 vertices. Fixed-degree-4 completeness is false.
- The graph's one-shot Nullstellensatz degree is **exactly 6**. Its
  Derives degree is 5 or 6: the one-shot refutation at 6 is iteratively
  derivable, so the iterative closure refutes at 6 in principle; at 5
  our iterative run timed out inconclusively. (One nuance the issue
  does not state: this instance is not unrefutable at *every* degree —
  degree 6 gets it. The issue's "raising the degree will not save it"
  argument is the asymptotic one — Lauria–Nordström force the degree
  to grow with the family — and nothing measured here contradicts it.)

### The issue's family table — spot checks (repo engine)

- M₄(C₅): n = 21, m = 40 (issue's numbers exact) → degree-4 **refuted**,
  `solve_graph` UNSAT ("unconditioned constant refutation"). Matches
  the issue's "refuted" — and serves as a positive control: the engine
  does refute this family at n = 21, so M₃(C₇) at n = 22 is a genuine
  boundary case, not an engine-wide failure.
- M₃(C₉): n = 28, m = 54 (exact) → not refuted, `verify_closed` True,
  UNDECIDED with the same reason string. Matches the issue's
  "not refuted".

No discrepancy was found in any number the issue states that we
tested: sizes, colouring count, refuted flags, the verify_closed
certificate, the verdict, or its reason string.

### Bottom line

Issue #2 is correct and independently reproducible in full. A
22-vertex, triangle-free, 4-chromatic graph on which the shipped
degree-4 engine saturates (self-certified by its own `verify_closed`)
and the shipped solver answers UNDECIDED is a complete, minimal,
public refutation of the repo's completeness-at-degree-4 claim — the
exact statement the P = NP headline would need. This supersedes the
desk battery's indirect evidence on the completeness question: the
battery showed the solver failing to *terminate* with a verdict on
larger instances; issue #2 exhibits a small instance where it
terminates, certifiably saturated, with no verdict — the cleanest
possible form of the failure.

Artefacts: `~/workspace/tools-bin/pvsnp/desk-tests/prove-or-break/issue2/`
— `repro_issue.py` + `repro_issue_output.txt` (verbatim repro),
`repo_driver.py` + `repo_driver_m3c7.json` / `repo_driver_m4c5.json` /
`repo_driver_m3c9.json` (timed repo runs), `desk_verify.py`,
`desk_oneshot.py`, `properties.json`, `desk_closures.jsonl`,
`oneshot_run.log`.
