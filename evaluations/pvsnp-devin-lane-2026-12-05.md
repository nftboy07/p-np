# pvsnp prove-or-break — Devin lane record

Date: 5 Dec 2026 (run ~23:57–00:35 IST, 5–6 Dec). Owner order: "USE ALL OF OUR AI".
Coordinator: subagent 133e354c. Task: start ONE Devin session via `custom.devin` to run an
independent degree analysis of the pvsnp fixed-degree-4 GF(3) closure claim, monitor it to
completion, report findings.

## Outcome

**Session started: NO — not confirmed, and no session id exists to report.**
One create attempt was made; its outcome is unknown and could not be verified, because every
read path to api.devin.ai failed afterwards. No Devin findings, no degree table, no verdict
from this lane. Zero ACUs knowingly burned (a 403/failed create consumes none; if the single
create POST did land before the connection dropped, its `max_acu_limit` was capped at 25).

## What was tried, in order (all times UTC, 5 Dec 2026)

1. `devin_api.py health` (helper, default runtime-proxy route, 60s timeout) — timed out.
   Repeated: 2 direct calls + 4 loop attempts (18:32:26–18:37:44) — **all six timed out**.
2. Same health call via the local bridge route (127.0.0.1:18099 → Vultr exit) — answered in
   4.6s with **HTTP 403 "Unauthorized"**. Expected on that route: the credential surrogate is
   never swapped there (verified for Fireworks the same day; see the Fireworks CONNECTOR.md
   Routes section). Proves transport only, not auth.
3. Long-timeout health probe (240s, default route, helper's exact auth path) — after ~244s
   Devin answered **HTTP 403 "Unauthorized"**. This is the only response ever received on the
   swapping route, and it is an auth rejection. Whether the surrogate went out unswapped or
   the registered key itself was rejected cannot be distinguished from here. Permissions
   history showed no approval entry for that window and no card was pending.
4. **Session create attempt** (POST /v1/sessions, title `pvsnp-degree-analysis`, tags
   pvsnp/prove-or-break, `max_acu_limit` 25, 900s timeout) — proxy closed the connection at
   ~162s with no response. Outcome unknown.
5. Verification list probe (GET /v1/sessions?limit=20, 600s timeout), per the connector
   recovery rule "check state with a read before retrying" — proxy closed the connection at
   ~381s, no response. Create outcome remains indeterminate.

No second create was attempted: with the first create's outcome unknown and no working read
to check for a duplicate, a re-ask would risk running two sessions, against the one-session
brief.

## Root cause

The credential swap for every custom connector happens only on the runtime egress proxy
route (hatch-egress-proxy:3128, the default env). That route was down in transport for every
host on 5 Dec 2026 (documented in the Fireworks CONNECTOR.md after a full day of identical
failures; a plain unauthenticated curl to api.devin.ai through it also timed out at 100s).
The Devin credential is therefore **still unverified end to end** — the same state as the
Fireworks credential. This is an egress outage, not evidence the Devin key is wrong.

## Prepared work, ready to fire when egress recovers

The full session prompt is preserved in Appendix A below (also at /tmp/devin_prompt.txt,
which is ephemeral). One `devin_api.py create --prompt ... --title pvsnp-degree-analysis`
call on a healthy route starts the lane; the session was designed to be self-contained
(Devin's own GF(3) closure implementation from the mathematical description only — the
vendored repo was never handed over, per its execution-risk flag).

## Appendix A — Devin session prompt (as sent in the create attempt)

Independent mathematical attack on a claimed P = NP proof. Work entirely from the
mathematical description below. Write and run your own code in the session. Do not look for
or use any existing solver implementation of this claim.

THE CLAIM: 3-colourability of graphs is decidable in polynomial time by a GF(3)
polynomial-closure procedure at fixed degree 4. Setup: one variable per vertex (or an
equivalent standard encoding) over GF(3), polynomial equations encoding "adjacent vertices
get different colours", a monomial basis over GF(3) truncated at a degree bound, and a
closure procedure under derivation-like combination rules. SAT means a colouring witness is
extracted from the closure; UNSAT means the closure derives the constant polynomial 1
(a refutation).

DESK AUDIT FINDINGS (from the claimants' own Lean formalisation): soundness is proven, the
closure computation is polynomial-cost, but completeness is proven ONLY at degree 3 + k,
where k is a Hajós fold depth with NO bound in terms of n. At fixed degree 4, completeness
holds only for graphs needing at most 1 costly Hajós merge. So the open empirical question
is: how does the minimum refutation degree actually grow with graph size?

JOB 1 — DEGREE ANALYSIS. Write your OWN small implementation of GF(3) polynomial closure
for graph 3-colouring from the description above (your own code, written by you in this
session; a linear-algebra-over-GF(3) closure in the monomial basis, degree by degree, is
the expected shape). Test these non-3-colourable instances:
- Mycielski family: M4 (11 vertices, chi = 4), M5 (23 vertices, chi = 5), M6 (47 vertices,
  chi = 6). Also include M3 = C5 (5 vertices, chi = 3) as a 3-colourable control that must
  NOT be refuted.
- Odd wheels: W5 (6 vertices, chi = 4) and W7 (8 vertices, chi = 4).
For each non-3-colourable instance, determine the MINIMUM closure degree at which a
refutation (derivation of 1) first appears. Report a table: instance, number of vertices n,
chromatic number, minimum refutation degree. If a degree gets computationally infeasible at
the larger sizes, say so explicitly and report the largest degree you actually completed for
that instance.

JOB 2 — VERDICT. Based on your table: if the required refutation degree grows with the
family (for example with n or with chromatic number / Hajós fold depth), state the growth
pattern you observed and spell out what it does to the fixed-degree-4 claim — specifically,
what it implies for the size of the monomial basis and therefore for the polynomial-time
claim. If degree 4 refutes everything you tested, say exactly what you tested and at what
sizes, with no generalisation beyond the evidence.

GROUND TRUTH: colourability of every test graph must be confirmed by an independent exact
check (simple backtracking is fine at these sizes), not assumed from the family name.

DELIVERABLE: end with (a) the degree-vs-size table, (b) your verdict in plain language,
(c) a note of any instance where computation was infeasible and where you stopped.
