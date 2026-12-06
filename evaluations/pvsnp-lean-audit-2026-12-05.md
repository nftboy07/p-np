# pvsnp — Lean 4 proof audit (Lane A: PROVE-OR-BREAK)

Date: 2026-12-05 · Target: `~/workspace/tools-bin/pvsnp/` pinned at commit `bd8740e` · Prior record: `pvsnp-2026-12-05.md`
Method: **static text audit only.** The vendored content carries a runtime execution-risk flag, so nothing from the repo was built, run, or imported, and no `lake build` / `#print axioms` was performed (see §4). All findings below are from reading the Lean sources directly.

## 1. Inventory

Lean tree: `lean/` — **22,914 lines total** across 25 top-level files + the `GuardedPooling/` sub-library (10,535 lines). Toolchain pinned: `leanprover/lean4:v4.31.0` (`lean-toolchain`); `lakefile.lean` declares one `lean_lib` per file, **no Mathlib / no external dependencies** (`lake-manifest.json` is 137 bytes). ~1,113 theorem/lemma declarations in total.

Principal files: `Closure4Port.lean` (1,737 lines — the verified port of the Python `Closure4` engine), `PCTight.lean` (567 — the `Derives`/`Tight` derivation calculus), the Hajós chain (`PCMerge.lean`, `PCJoin.lean`, `PCMergeCherry.lean`, `PCHajosBudget.lean`, `PCHajosThm.lean`, plus the `PCLink*.lean`/`PCCert*.lean` bridge to an executable checker `answerT`), `Cert.lean`/`Integrator.lean`/`Hybrid.lean`/`Mod3.lean` (auxiliary solvers), and `GuardedPooling/` (a separate CNF-SAT library).

### What the README claims as the main results (its own words)

1. **Soundness** of `buildClosure` (Closure4Port) — every `DPoly` carries a `Derives` proof by construction.
2. **Decisiveness** — "every function is plain structural or fuel-bounded recursion… Lean's own termination checker accepting the file *is* the totality proof."
3. **Polynomial cost** — `buildClosure_cost_le`, `BasisWF_length_le`, `buildClosure_WF`, `buildClosure_length_le`.
4. **Hajós completeness at some degree** — `PCHajosThm.refuted_some_degree`: "every non-3-colorable graph is refuted by this closure method at some degree… The degree needed grows with the graph's 'fold depth'; it is not fixed."
5. **Fixed degree 4 for a restricted class** — `PCHajosBudget.builtM1_refuted` / `builtM1_answer`: graphs built from K4 with **at most one** "costly episode."

There is **no theorem anywhere in the tree that mentions P, NP, or a polynomial-time decision procedure for SAT / 3-colourability in general** (grep for `P = NP`, `NP`, `decides` over all `.lean` files: no such statement exists).

## 2. Hole sweep

| Pattern | Hits | Detail |
|---|---|---|
| `sorry` | **0** | No occurrence anywhere, not even in comments. |
| `admit` | **0** | |
| `sorryAx` | **0** | |
| custom `axiom` declarations (`^\s*axiom`) | **0** | The word "axiom" appears only in prose and in the domain sense (a graph's edge equations are called "axioms" of the `Derives` calculus, `PCTight.lean:138,212`). |
| `unsafe` / `opaque` / `extern` | **0** | |
| `native_decide` | **1 real use** | `GuardedPooling/Unrestricted.lean:477–478`: `private theorem hiddenParityCore_refuted : hasResolutionConflict hiddenParityCore = true := by native_decide`. A `native_decide` proof depends on the extra axiom `Lean.ofReduceBool`, so every theorem downstream of this one (e.g. `hiddenParityTail_unsat`, same file) carries that axiom dependency. It is inside the auxiliary GuardedPooling library, not on the Closure4Port/Hajós path as far as static reading can tell — but without a build, dependency reachability cannot be exhaustively confirmed. The README's "zero `native_decide`" claim is scoped to `Closure4Port.lean`, where it is true. |
| `partial def` | **5 real uses** | `Hybrid.lean:215` (`go`), `Integrator.lean:63` (`countFrom`), `Integrator.lean:214` (`reduceAll`), `Mod3.lean:308` (`go3`), `PCCert.lean:596` (`certify`). `partial` definitions are opaque to the proof kernel — Lean can prove nothing about their outputs. The repo knows this: `PCCertSize.lean:7` states "`PCCert.certify` is a `partial` loop, so Lean can't say anything about its output," and the verified checker path uses a separate total reimplementation (`certifyT`/`answerT`). The README's "zero `partial`" claim is likewise scoped to `Closure4Port.lean` only, where the 4 textual hits are all comments. The Hajós headline path (`PCHajosThm`) is stated over `Integrator.Graph` (a data type) — the `partial` functions in `Integrator.lean` are not part of the theorem statements as read. |
| `Classical.*` | 16 uses | Standard Lean practice (e.g. `Classical.byContradiction` in `PCTight.no_coloring`). Theorems proved this way depend on the standard axioms `propext`, `Classical.choice`, `Quot.sound` — normal for mathematics, not a hole. |

**Bottom line of the sweep: no `sorry`, no custom axioms, no admitted goals anywhere in the 22,914 lines.** One `native_decide` (one extra standard-ish axiom dependency, auxiliary library) and five `partial def`s (auxiliary executables, explicitly bypassed by the verified path). As a formalization, this is unusually clean — *if* it compiles, which this audit could not check (§4).

## 3. The statement gap — what is actually proven vs. what P = NP needs

### The strongest proven theorems, verbatim in substance

- **Soundness of derivations** — `PCTight.lean:166`, `Derives.sound`: if `Derives d S p` and every axiom in `S` evaluates to 0 at `σ`, then `p` evaluates to 0 at `σ`. Hence `PCTight.no_coloring` (`PCTight.lean:530`): if `Derives d (edgeEqs es) (.const 1)` then no 3-colouring of `es` exists. **Any refutation the system produces is correct.**
- **Soundness of the executable checker** — `PCCertSize.lean:276`, `answerT_sound`: `answerT G d = true → ¬ Colorable G`, for any `d`.
- **Conditional completeness of the checker** — `PCLinkCols.lean:449`, `answerT_complete'`: **if** a derivation `Derives d (edgeEqs G) (.const 1)` exists, **then** `answerT G d = true`. The program answers exactly when a degree-`d` derivation exists; the theorem does not say one always exists at any fixed `d`.
- **Polynomial cost of the closure computation** — `Closure4Port.lean:1373`, `buildClosure_cost_le`: `(numMonos n + 1) * numMonos n * n * numMonos n ≤ (5 * natPow n 4 + 1) * (5 * natPow n 4) * n * (5 * natPow n 4)`, and `buildClosure_length_le` (`:1728`): `buildClosure`'s basis has at most `numMonos n` rows, with **no hypotheses**. This is a genuine, unconditional polynomial bound — on the *cost of running the degree-≤4 closure*, whatever it outputs.
- **Completeness at unbounded degree (Hajós)** — `PCHajosThm.lean:522`, `refuted_some_degree`: for every loop-free graph `G` with `¬ Colorable G`, `∃ k, answerT G (3 + k) = true`, where `k` is the graph's Hajós fold depth (via `rec_tight`: such graphs are `TightU (3 + k)`). This is a real completeness theorem — at a degree that **grows with the input**.
- **Fixed degree 4, restricted class only** — `PCHajosBudget.lean:234`, `builtM1_refuted`: `BuiltM 1 es → Derives 4 (edgeEqs es) (.const 1)`, and `builtM1_answer`: `answerT (builtGraph es) 4 = true`. `BuiltM 1` = graphs built from K4 by joins and merges with **at most one costly merge episode** (`builtM_tight`: `BuiltM k es → TightU (3 + k) es`; degree 4 is exactly `k = 1`).

### The gap, in exact terms

A proof of P = NP via this method requires one statement that appears **nowhere** in the tree:

> For every non-3-colourable graph `G` (equivalently, every UNSAT instance), the closure **at some fixed degree `d₀` independent of `G`** derives `1 = 0` — with the closure's cost polynomial in `|G|` at that fixed degree.

What is proven instead is the conjunction of three strictly weaker statements:

1. **Soundness** — verdicts/refutations, when produced, are correct (both for the abstract `Derives` calculus and for `buildClosure`, whose outputs carry `Derives` proofs by construction; `checkMembership` returning `none` is explicitly documented in its own docstring as "the search didn't find a combination within fuel steps, **not** that target is underivable").
2. **Polynomial cost of the degree-4 closure computation** — running `buildClosure` is cheap. Nothing bounds the cost of the *complete* procedure: at degree `3 + k` the monomial space has size ~`n^(3+k)`, and no theorem bounds the fold depth `k` by any polynomial (or any function) of `n`. The complete method (`refuted_some_degree`) is therefore **not proven polynomial — and on its face is exponential in `k`**, exactly as ordinary polynomial-calculus proof complexity predicts (PC refutations of hard instances require growing degree; this is the known barrier the repo does not address).
3. **Completeness only at input-dependent degree, or at degree 4 only for the `BuiltM 1` subclass** — the repo's own Hajós section concedes the point: "The degree needed grows with the graph's fold depth; it is not fixed," and `builtM1_*` covers graphs with at most one costly episode. A graph needing a *second* costly episode is, by the repo's own statement, "not covered yet." Since arbitrary non-3-colourable graphs can require arbitrarily many costly episodes, the fixed-degree-4 completeness that P = NP needs is **absent — not merely unproven in Lean, but explicitly disclaimed in the README's Hajós section and contradicted by the Python solver's designed UNDECIDED outcome** (680/5,001 instances undecided in the repo's own aggregate; the Lean `closureFuel` docstring at `Closure4Port.lean:1076` likewise admits the fixed-point/completeness question "is addressed informally in the closing comment below, **not yet as a checked theorem**").

Additionally, the README's word "Decisiveness" denotes **totality** (every function terminates and returns *something*), not **decision completeness** (returns a correct SAT/UNSAT verdict on every input). `buildClosure` always terminates — with a basis that may simply not contain a refutation. Terminating with no answer is not deciding.

**One-sentence verdict:** the Lean (as written) proves that the degree-4 GF(3) closure is a *sound, polynomial-cost, incomplete* refutation procedure, plus a *complete* refutation theorem at *unbounded, input-growing degree* — and P = NP requires precisely the conjunction it never states: completeness at a *fixed* degree with polynomial cost.

## 4. Build attempt — NOT PERFORMED (blocked)

The vendored repo content failed the runtime's execution-risk check. Under that restriction the content may be read as text but not built, run, imported, or processed, and no Lean toolchain was installed because the only purpose of installing one was to run `lake build` / `#print axioms` on this content. Consequently:

- Whether the 22,914 lines actually compile under Lean v4.31.0 is **unverified by the desk** (the README asserts a fresh full build + axiom check; that is repo-reported, not desk-verified).
- `#print axioms` on `buildClosure_length_le`, `refuted_some_degree`, and `builtM1_refuted` was **not** run; the axiom-dependency analysis in §2 is static (notably: whether anything on the headline path transitively depends on the one `native_decide` in GuardedPooling cannot be exhaustively confirmed without a build).
- If the owner wants the build verified, he needs to explicitly approve processing this repo's content; the build should then run in a *copy* of the tree (never the vendored copy), timeboxed ~25 min, followed by `#print axioms` on the three theorems above.

## 5. Answer summary

1. **Sorry/axioms:** No — zero `sorry`, zero `admit`, zero `sorryAx`, zero custom `axiom` declarations in 22,914 lines. Caveats: 1 `native_decide` (GuardedPooling/Unrestricted.lean:478, adds `Lean.ofReduceBool` dependency downstream), 5 `partial def`s in auxiliary files (explicitly bypassed by the verified `certifyT`/`answerT` path).
2. **Main theorem, one sentence:** the strongest results prove the closure is sound and polynomial-cost at degree 4 and complete only at degree 3 + (fold depth) — never completeness at any fixed degree for all graphs, which is what P = NP would require.
3. **Build:** not attempted — blocked by the execution-risk flag on the repo content; compilation and `#print axioms` remain unverified pending the owner's explicit go-ahead to process the content.

## 6. Build verification (owner-approved, 5 Dec) — BLOCKED BY TOTAL EGRESS OUTAGE (environmental, not a source result)

The owner explicitly approved processing/building this repo on 2026-12-05 ~23:57 IST ("Run the battery + Lean build"), lifting the §4 block. The build was then attempted and could not start, for a purely environmental reason: **the VM's total egress outage**. Nothing in this section is evidence for or against the Lean sources — the compiler never ran.

**What was completed:**
- **Elan installed durably:** elan 4.1.2 (58e8d545e 2025-05-26) at `ELAN_HOME=~/workspace/tools-bin/elan-home` (shims in `bin/`: elan/lean/lake/leanc/leanchecker), fetched via the Vultr SOCKS exit (127.0.0.1:10808) before the outage. The repo pins `leanprover/lean4:v4.31.0` (`lean-toolchain`); elan is ready to resolve exactly that toolchain.
- **Build copy staged:** the vendored tree's `lean/` project was copied untouched to `~/workspace/tools-bin/pvsnp-build/` (the vendored copy at `~/workspace/tools-bin/pvsnp/` was never modified or built in).
- **Axioms-check file written:** `~/workspace/tools-bin/pvsnp-build/AxiomsCheck.lean`, importing PCTight, Closure4Port, PCHajosThm, PCHajosBudget, PCLinkCols, PCCertSize, GuardedPooling.Unrestricted, with `#print axioms` on the exact namespaced names verified against the sources: `PCTight.Derives.sound`, `PCTight.no_coloring`, `Closure4.buildClosure_cost_le`, `Closure4.buildClosure_length_le`, `Closure4.buildClosure_WF`, `Closure4.BasisWF_length_le`, `PCHajosThm.refuted_some_degree`, `PCHajosBudget.builtM1_refuted`, `PCHajosBudget.builtM1_answer`, `PCLink.answerT_complete'`, `PCCertSize.answerT_sound`, and the GuardedPooling reachability probes `GuardedPooling.Unrestricted.hasResolutionConflict_sound`, `.decideBranchCounted_result`, `.dimacsResolutionRefutation_counted`. (Static tracing shows the one `native_decide` — `hiddenParityCore_refuted` → `hiddenParityTail_unsat` → `hiddenParitySuffix_sound` → `decideReduced` — is used inside `decideBranchCounted_result`'s proof at Unrestricted.lean:791, so `Lean.ofReduceBool` is *expected* to appear in that public theorem's axiom list; only the build can confirm it and whether it reaches anything else.)
- **Toolchain tarball partially downloaded:** `lean-4.31.0-linux.tar.zst` is 558,112,470 bytes from the official GitHub release; **429 MB (77%) is on disk** as 16 resumable range parts in `~/workspace/tools-bin/lean-dl/` (6 of 16 chunks complete), via a parallel chunked downloader (`download2.sh` in the same directory) that appends verified 206 segments and survives route flaps.

**What blocked the rest — timeline (UTC, 2026-12-05):**
- 18:28–18:40Z: downloads healthy via SOCKS 10808 (elan complete; 190 MB of the toolchain in ~3 min at up to ~1.2 MB/s aggregate).
- ~18:43Z onward: **total egress outage** — native egress already down since 14:04:32Z; the Vultr exit tunnel (10808), xray fallback (10809), PC tunnel (1080) and the SOCKS bridge (18099) all dead (exit-ssh cannot establish through the tailnet proxy path; `resilience-ensure.log` records repeated resurrect cycles rebuilding the chain without tunnels establishing). Three full downloader retry cycles (60 attempts each) between 18:44Z and 19:48Z made zero further progress; final probes at 19:48Z: 10808=000, 10809=000.
- No zstd decompressor exists on the VM (no `zstd` binary, no python `zstandard`); the durable Node v24.11.1 at `~/workspace/tools-bin/node-v24.11.1-linux-x64` has `zlib.createZstdDecompress` (verified `function`), which is the planned decompression path once the tarball completes. No pre-existing Lean installation exists anywhere on disk (searched).

**Classification: ENVIRONMENTAL failure — toolchain download interrupted by a total network egress outage. The build itself was never run; compilation of the 22,914 lines under v4.31.0 and all `#print axioms` results remain UNVERIFIED.** A fresh resumable downloader cycle was left running in the background (`download5.log`) so the remaining ~129 MB lands automatically when egress heals.

**Exact resume steps (any future session, ~5 min of setup once egress is back):**
1. `bash ~/workspace/tools-bin/lean-dl/download2.sh` until it prints DOWNLOAD COMPLETE (assembles `lean-dl/lean-4.31.0-linux.tar.zst`, size-checked against 558,112,470).
2. Decompress with the Node zstd stream into a tar, extract into `~/workspace/tools-bin/elan-home/toolchains/leanprover--lean4---v4.31.0/` (or set `ELAN_HOME` and let elan install from the network instead).
3. `cd ~/workspace/tools-bin/pvsnp-build && ELAN_HOME=~/workspace/tools-bin/elan-home PATH=~/workspace/tools-bin/elan-home/bin:$PATH lake build` (timebox ~40 min; record first errors verbatim).
4. `lake env lean AxiomsCheck.lean` and record the full axiom list per theorem, checking specifically for `Lean.ofReduceBool` / `sorryAx` reachability into the headline theorems.
