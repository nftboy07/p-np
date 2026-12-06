# GitHub harvest — pvsnp P=NP claim (zizorobotics)

Harvested 2026-12-06 (IST) via the GitHub read path only (`/opt/hatch/bin/github call-read-tool`).
Raw tool outputs are in `raw/`. Times below are UTC as returned by GitHub.

## Headline findings

1. **A complete public refutation already sits on the repo.** Open issue #2 by **adamghaida**
   (2026-12-05T18:38:02Z, 0 comments): *"This is not a proof of P = NP: 22-vertex counterexample
   to the degree-4 closure"* — a generalised Mycielskian M₃(C₇) (22 vertices, 42 edges,
   non-3-colourable) on which the unmodified degree-4 engine saturates, fails to derive 1, and
   `solve_graph` returns UNDECIDED, with a full reproduction script. It cites the same
   Lauria & Nordström CCC 2017 linear-degree lower bound the desk's literature lane found
   independently, and asks for "P = NP" to be taken off the README. Full text:
   `pvsnp_issue_2_counterexample.md`.
2. **The author was already retreating on the same day.** HEAD commit bd8740e (2026-12-05T14:15:21Z):
   *"Remove disputed completeness statement from implementation table"*; earlier commits include
   *"Document that the joins/merges fixed-degree result is degree-specific by design"* and
   *"Add the Hajos-construction chain, clean out dormant conjectures, annotate verification status"*.
   All 14 commits are by the author alone, all on 2026-12-05 between 03:54Z and 14:15Z.
3. **Zero external engagement in code.** GitHub-wide code search: `quartic_bridge_SAT` → 57 hits,
   **all inside zizorobotics/pvsnp itself**; `Closure4Port` → 3 hits, all in the same repo;
   `zizorobotics` → 3 hits (2 self-references in pvsnp-lean, 1 unrelated false positive in
   eliottcassidy2000/math). Nobody else's code references the solver or the Lean files.

## Inventory

### zizorobotics/pvsnp (the claim repo)
- Created 2026-12-05T03:24:27Z; last updated 2026-12-05T18:54:59Z (per repo search).
- Stars 3 · forks 1 · watchers: not exposed by the read tools · open issues 1 · default branch `main`.
- Description: none. Topics: none. Language: Lean. License: **Apache License 2.0** (file verified,
  `pvsnp_LICENSE.txt`; added in commit bdce384 "Add Apache 2.0 license from pvsnp-lean").
- HEAD commit bd8740e2c2723a465e01706efa9f41aec5ef0aeb — matches the desk's pinned commit.
- Root contents: LICENSE, README.md, UACD_Technical_Breakdown.md (11,882 B), `experiments/`, `lean/`
  (`raw/pvsnp_root_listing.json`).
- README saved verbatim: `pvsnp_README.md` (9,509 chars). Title "# P = NP"; claims 10 NP-complete
  families, 5,001 instances, 0 wrong verdicts, 667 UNDECIDED + 13 TIMEOUT in its own aggregate table;
  signed *"Authored by Ziad Ramadan. Assisted with Claude Opus 5.5 & GPT 6.2."* and *"— Confirmed by Claude 5"*.
- Commits: **14** (`pvsnp_commits.txt`, raw `raw/pvsnp_commits.json`), single author
  Ziad Ramadan <zizorobotics@gmail.com>.
- Issues: **2 total, 0 PRs ever** (`list_pull_requests` state=all → `[]`).
  - #2 OPEN, adamghaida, 2026-12-05T18:38:02Z — the counterexample refutation above; comments: **0**
    (verified via issue_read get_comments → `[]`).
  - #1 CLOSED, adamgh-persona, created 2026-12-05T18:36:57Z, closed by its own author 64 s later as
    "not planned"; body in full: *"Posted in error."* The near-identical usernames and the 1-second
    gap between #1's close (18:38:01Z) and #2's posting (18:38:02Z) indicate the same person
    reposting from a second account. Raw: `raw/pvsnp_issue_1.json`.
  - No issue or comment by the repo author anywhere; the author has not replied to #2 as of harvest.
- Forks: forks_count = **1**. The fork owner's identity is **not retrievable** — no forks-listing
  tool exists in the reviewed read set, and repo search's `fork:true` qualifier returned
  non-fork results through this connector. Recorded as an absence, not a zero.
- Releases/discussions: no release tools in the reviewed read set; nothing in the repo payload
  indicates any release. Not verified — noted as a gap.

### Author: zizorobotics
- User id 187817669; exactly 1 match in user search. Account creation date and follower count are
  **not exposed** by the reviewed read tools (search_users returns login/id/avatar only).
- Display identity from commits/README: **Ziad Ramadan**, email zizorobotics@gmail.com.
- **7 public repos** (`raw/search_repos_user_zizorobotics.json`):
  - `pvsnp` (2026-12-05) — the claim repo above.
  - `pvsnp-lean` (2026-11-29) — **predecessor claim repo**: "One Guarded NP Family Verified - 75/75 SAT PASS",
    Lean, 3 stars, 1 fork, 0 open issues. This is where the Apache-2.0 LICENSE was copied from.
  - `priceshooters` (2025-09-27, JavaScript, 2 open issues), `daleel-paddleocr` (2026-02-17),
    `wordplay-arena-master` (2025-06-29, TypeScript), `daleel` (2025-02-26, C++), `ui-max` (2026-11-03) —
    unrelated app projects; no other proof/claim repos.

### GitHub-wide searches (`raw/search_*`)
- Repos "pvsnp": total_count 325 (first 50 saved). **Name collision, not a relation:**
  `makedotfun/pvsnp` (created 2026-11-24, "Results around P vs NP, stated and checked in Lean 4",
  27 forks) is the hub of an unrelated make.fun "P vs NP desk round" bounty campaign — the many
  `desk-pvsnp-20261127` repos are its entries. It is **not** connected to zizorobotics' claim.
  Other noise: smu160/PvsNP (neuroscience toolbox), comphomology/pvsnp-formal (refuting a different
  author's P≠NP paper), adamchalmers/pvsnp (joke site).
- Code "pvsnp": total_count 19,264 — substring noise (e.g. GNOME/evince); first 100 items saved,
  none referencing zizorobotics' claim.
- Code "quartic_bridge_SAT": 57 hits, all in zizorobotics/pvsnp. Code "Closure4Port": 3 hits, all in
  zizorobotics/pvsnp. Code "zizorobotics": 3 hits (see headline 3).
- Issues repo-scoped (`repo:zizorobotics/pvsnp`): total_count 2 — exactly issues #1 and #2 above.
- Issues GitHub-wide "pvsnp": **failed** — connector returned "Error: query day connector grant"
  (see gaps).

## Gaps / absences (explicit)
- **Connector grant errors stopped the tail of the harvest.** Late calls returned
  "Error: query connector grant" (pvsnp-lean README, global issue search); per the rate-limit
  hard-stop rule, GitHub calls were stopped rather than retried through other routes. Missing:
  pvsnp-lean README/commits/issues detail (its search metadata above is complete), the
  UACD_Technical_Breakdown.md body (listing + SHA captured), GitHub-wide issue search for "pvsnp".
- Watchers count, author followers, author account creation date: not exposed by the reviewed
  read tools.
- Fork owner identities (1 fork each on pvsnp and pvsnp-lean): not retrievable via the read set.
- Raw stubs documenting the failures: `raw/pvsnp_issues_all.json` (state enum validation error —
  superseded by OPEN/CLOSED + search), `raw/pvsnp_issues_closed.json` (empty; the CLOSED call hung
  and was killed — closed-issue truth was recovered via search_issues + issue_read),
  `raw/search_issues_pvsnp_global.json` and `raw/pvsnp_lean_README_raw.json` (grant-error/empty).

## File map
- `pvsnp_README.md` — README verbatim · `pvsnp_LICENSE.txt` — license verbatim
- `pvsnp_commits.txt` — readable commit list · `pvsnp_issue_2_counterexample.md` — issue #2 full text
- `raw/` — every tool response exactly as returned (search results, listings, issues, PRs, code searches)
