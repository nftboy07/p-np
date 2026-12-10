# The impossibility proof — why the GF(3) closure method cannot prove P = NP

**Status of every step: PROVED (own proof, given here), CITED (peer-reviewed
literature), or MEASURED (independently reproduced computation).**

Compiled 10 Dec 2026, independent desk. All measurements reproduced with an
independently written engine (`gf3ind.py`, zero code shared with
zizorobotics/pvsnp), cross-checked against the repo's own unmodified solver.

---

## 0. What "the claim" precisely is, and what killing it requires

The claim: graph 3-colourability is decidable in polynomial time by the
GF(3) degree-4 polynomial-closure solver — hence P = NP.

For the method to decide 3-colourability in polynomial time it needs:

- **(UNSAT side, completeness)** every non-3-colourable graph is refuted —
  the constant 1 is derived — within a *fixed constant* degree d₀
  independent of the graph. (Cost at fixed degree is polynomial, ~n^O(d₀)
  monomials — this half is fine and even proved in the Lean tree.)
- **(SAT side)** a witness for colourable graphs in polynomial time.

A precision that matters for what follows: the SAT side is *not* the
obstacle in principle. The repo's greedy no-backtracking extraction is
incomplete by design, but if a complete fixed-degree refuter existed, the
standard self-reducibility of 3-colourability (condition vertices one at a
time, at most 3n oracle calls, each polynomial) turns it into a complete
polynomial-time decision procedure. **The entire claim therefore stands or
falls on exactly one question: does a fixed constant refutation degree
exist?** Everything below is about that question.

---

## 1. MEASURED: degree 4 fails concretely — independently reproduced

Instance: the generalised Mycielskian M₃(C₇) — three layers of the
7-cycle plus apex (GitHub issue #2 on zizorobotics/pvsnp, construction
verified edge-for-edge identical to the issue's own generator).

Independent measurements this desk, 10 Dec 2026:

| check | result |
|---|---|
| vertices / edges | n = 22, m = 42 ✓ matches issue |
| triangle-free | yes (direct check) |
| proper 3-colourings, exact backtracking count | **0** |
| proper 4-colouring | exists, verified edge-by-edge ⟹ **χ = 4 exactly** |
| independent engine, degree-4 closure | **saturated, NO refutation** — 9,338 basis rows, 19,866 multiplications, 1.6 s |
| independent `verify_closed` saturation certificate | passes — the missing 1 is not an unfinished computation |
| positive control M₂(C₅) (Grötzsch, n=11) | refuted at d=4 as expected — engine not broken |
| repo's own unmodified `Closure4` | refuted = False, verify_closed = True |
| repo's own `solve_graph` | **UNDECIDED — "greedy prefix cannot be extended; no backtracking"** |

This is now a five-way agreement (repo engine, repo solver, the prior
investigation's two independent engines, this desk's independent engine),
with bit-identical saturation dimension 9,338 across independent
implementations. The dimension of the saturated span is a scheduling-
independent mathematical invariant, so the agreement is not a coincidence
of implementations.

**Consequence: fixed-degree-4 completeness is false.** One counterexample
suffices for a universal claim; here the counterexample is small,
triangle-free, exactly 4-chromatic, and certifiably saturated.

### 1b. MEASURED: the minimum degree grows — d=4 saturates, d=5 refutes

Same graph, same independent engine, degree-priority scheduling
(fixpoint invariants are scheduling-independent; verified: d=4 saturates
identically under both FIFO and degree-priority order, 9,338 rows /
19,866 multiplications both ways):

| degree | result | rows | multiplications | wall |
|---|---|---|---|---|
| 4 | saturated — no refutation | 9,338 | 19,866 | 1.6–3.1 s |
| 5 | **REFUTED** | 20,103 | 44,989 | 6.0 s |

The minimum refutation degree of M₃(C₇) is exactly 5 — the graph is not
unrefutable, but degree 4 does not suffice, and the required degree grows
along the family. This independently reproduces the prior investigation's
degree-growth measurement (4 → 5 on M_r(C₇)) and its scheduling-artifact
correction (the multi-hour d=5 caps reported earlier were FIFO scheduling
artifacts; degree-priority completes in seconds even in pure Python).

Engine validation gates passed before any measurement was trusted
(`validate.py`): 20,000-product multiplication/reduction agreement vs
naive arithmetic; oracle vs brute force on all 64 four-vertex graphs plus
300 random graphs; closure soundness on all 64 four-vertex graphs at d=3
and d=4 (no colourable graph ever refuted); K4 refutes at d=3 exactly;
Mycielski M4 saturated at d=3, refuted at d=4; SAT controls (C5, even
wheel, Petersen) never refute.

---

## 2. PROVED: the iterative `Derives` system is exactly polynomial calculus
at the same degree (d ≥ 3)

The Lean judgment `Derives d S p` has four rules: `ax` (axioms), `lin`
(GF(3)-linear combinations), `mulv` (multiply by one variable y_v when
deg(p) < d), `congr` (substitute any pointwise-equal polynomial of degree
≤ d). Polynomial calculus (PC) at degree d over the same encoding —
including the field axioms x_v³ − x_v, which are standard in the encoding —
has ax/lin/mul but no congr. The claimed equivalence:

### 2.1 Key lemma (PROVED here): small-degree vanishing implies small-degree ideal membership

**Lemma.** Let f be a polynomial over GF(3) of written degree ≤ d that
vanishes on every point of GF(3)ⁿ. Then f = Σᵢ hᵢ·(xᵢ³ − xᵢ) where every
term has written degree ≤ d.

*Proof.* Reduce f monomial-wise. Any monomial x^α in which some variable
xᵢ has exponent ≥ 3 rewrites as

  xᵢ³m = xᵢm + (xᵢ³ − xᵢ)m

where the correction term (xᵢ³ − xᵢ)m has the same written degree as the
monomial it replaces, namely deg(m) + 3 ≤ d (since xᵢ³m itself occurs in f
with degree ≤ d). Each rewrite strictly lowers total degree by 2, so
iteration terminates at the reduced form red(f) (all exponents ≤ 2).
Reduced forms are unique function representatives on GF(3)ⁿ (a nonzero
reduced polynomial cannot vanish everywhere — induction on n), and f
vanishes everywhere, so red(f) = 0. Hence f equals the sum of the
correction terms, each of degree ≤ d. ∎

### 2.2 Derives ⊆ PC at the same degree (PROVED)

By induction on the Derives derivation. `ax`/`lin`/`mulv` are literally PC
rules at the same degree (mulv's premise deg(p) < d makes the written
product degree ≤ d, a legal PC multiplication). For `congr`: suppose p is
derived and q ≡ p pointwise with deg(q) ≤ d. Then f = p − q vanishes on
GF(3)ⁿ with written degree ≤ d. By the lemma, f = Σᵢ hᵢ(xᵢ³ − xᵢ) with all
terms of degree ≤ d. In PC each term is derivable within degree d: the
field axiom xᵢ³ − xᵢ (degree 3 ≤ d, in the encoding) multiplied by the
variables of hᵢ one at a time — intermediate degrees climb only to
deg(hᵢ) + 3 ≤ d. Then q = p − f is a linear combination of derived
degree-≤d polynomials. ∎

The one place where Derives *looks* stronger — normalisation lowering
degree after multiplication, buying further multiplication budget — is
exactly covered: the degree drop comes from congr, and the lemma certifies
congr inside PC at no degree cost. The cost is paid in *size*, not degree.

### 2.3 PC ⊆ Derives at the same degree, d ≥ 3 (PROVED)

PC multiplication/linear-combination steps are literally Derives rules.
The only extra PC axioms are the field axioms x_v³ − x_v, and each is
derivable in Derives at degree 3 ≤ d: the zero polynomial is derivable
(empty linear combination), x_v³ − x_v ≡ 0 pointwise, and `congr` with
deg(x³ − x) = 3 ≤ d yields it. ∎

**So Derives-degree(G) = PC-degree(G) at every degree d ≥ 3**, up to the
exact encoding, which is handled next.

---

## 3. PROVED: the encoding transfer costs at most a constant —
so linear lower bounds cross over

The published lower bounds are for the *indicator* encoding (variables
x_{v,c} ∈ {0,1}; axioms: boolean x² − x, exactly-one Σ_c x_{v,c} − 1,
at-most-one x_{v,c}x_{v,c′}, and edge constraints x_{u,c}x_{v,c} per edge).
The closure method uses the *single-variable* GF(3)-native encoding
(y_v ∈ GF(3); edge (y_u − y_v)² − 1; field axiom y³ − y). Required: a
degree-d₀ refutation in the y-encoding must yield a constant-degree
refutation in the x-encoding.

Apply the linear substitution σ: y_v ↦ Σ_c c·x_{v,c} to every line of the
y-refutation:

- Linearity preserves degree exactly (no blow-up).
- `lin` steps translate trivially. A multiplication step y_v·L translates
  to multiplication by the linear form σ(y_v): multiply by each x_{v,c}
  separately (each a legal PC multiplication, +1 degree as before) and
  recombine — same degree as the translated product line.
- Each translated *axiom* must be derived from x-encoding axioms. Two kinds:
  - translated edge polynomial T_e = (σ(y_u) − σ(y_v))² − 1, and
  - translated field axiom F_v = σ(y_v)³ − σ(y_v).
  Both vanish on every point of the x-encoding variety: T_e vanishes
  exactly when the colours differ, which is what the variety's points
  satisfy; F_v vanishes on all boolean points because every element of
  GF(3) satisfies t³ = t. The x-encoding ideal is *radical* — it is the
  ideal of a finite subset of {0,1}ⁿ, since the boolean axioms make
  evaluation faithful — so vanishing on the variety implies ideal
  membership (finite-field Nullstellensatz). Any membership certificate is
  a one-shot Nullstellensatz certificate of *some finite degree*, and
  every one-shot certificate is trivially a PC derivation at that degree.
  Crucially, each T_e, F_v involves the variables of at most 2 vertices —
  a finite local situation independent of G and n — so the certificate
  degree is an absolute constant c₀, uniform over all edges and graphs.
- The final line translates: σ(1) = 1.

Result: an x-encoding (indicator) PC refutation of degree ≤ max(d₀, c₀′)
for an absolute constant c₀′. **The transfer costs at most an additive
constant.** (The prior investigation rated this step ~90%; that is
over-cautious. Existence of the local certificates is forced by the
Nullstellensatz — no computation is needed, and the constant's value is
irrelevant to the asymptotic contradiction below.) ∎

---

## 4. CITED: the published linear degree lower bounds

- **Lauria & Nordström, CCC 2017** (*Graph Colouring Is Hard for
  Algorithms Based on Hilbert's Nullstellensatz and Gröbner Bases*,
  full version arXiv:2306.00125), Theorem 1.1: for any constant k ≥ 3
  there are explicit families of bounded-degree non-k-colourable graphs on
  O(n) vertices for which polynomial calculus requires degree **Ω(n)** —
  over **any field**.
- **Conneryd, de Rezende, Nordström, Pang & Risse, FOCS 2023** (*Graph
  Colouring Is Hard on Average for Polynomial Calculus and
  Nullstellensatz*, full version arXiv:2503.17022), Theorem 1.1: sparse
  random graphs (random d-regular and Erdős–Rényi G(n, d/n), constant
  d ≥ 6) require PC — and hence Nullstellensatz — degree **Ω(n)**
  asymptotically almost surely, over any field.

Both are for the indicator encoding (or transfer to it), both hold over
GF(3) verbatim, and both give *linear* growth — far more than the mere
unboundedness the argument needs.

---

## 5. The impossibility theorem

**Theorem.** There is no constant d₀ such that every non-3-colourable
graph has a Derives/PC refutation of degree ≤ d₀ in the GF(3)
single-variable encoding. Hence no polynomial-time bounded-degree closure
procedure of this form decides 3-colourability, and the method cannot
witness P = NP — at degree 4 or any other fixed degree, over GF(3) or any
other field.

*Proof.* Suppose such a d₀ existed. By §2 (PROVED), every non-3-colourable
graph then has a PC refutation of degree ≤ d₀ in the single-variable
encoding. By §3 (PROVED), it then has an indicator-encoding PC refutation
of degree ≤ max(d₀, c₀′) — a constant. By §4 (CITED), there are explicit
non-3-colourable graphs on O(n) vertices whose indicator PC refutation
degree is Ω(n) over any field. Choose n with Ω(n) > max(d₀, c₀′):
contradiction. ∎

The measured n = 22 counterexample of §1 is the concrete, small, certain
shadow of this asymptotic fact at degree 4 — and note what it does and
does not add: the theorem above stands on the proof chain alone; the
measurement removes any residual doubt that some encoding subtlety makes
the small cases behave differently, and settles degree 4 specifically with
a certificate checkable in seconds.

---

## 6. What this does NOT close — honestly

- **It closes every variant inside polynomial calculus / Nullstellensatz,
  at every fixed degree, over every field.** No re-encoding, re-fielding,
  or degree-raising rescues the approach: linear lower bounds beat any
  constant degree, and degree growing with n makes the basis n^{Ω(n)} —
  super-polynomial.
- It says nothing about methods outside PC (they would not be this claim).
- It does not contradict the honest positive residue: at *small* n the
  required degree is genuinely tiny (random sparse graphs refute at degree
  3 out to n = 80; the asymptotic lower bounds have small constants and
  only bite far above that regime). Small-scale algebraic refutation is
  fast and correct — it is a useful incomplete refuter, not a proof of
  P = NP.
- The treewidth structure result reported by the prior investigation
  (refutation degree O(w) for treewidth-w graphs) is consistent with
  everything above: bounded-treewidth graphs are linear-time decidable
  anyway, so a constant-ish degree there threatens nothing.

## 7. Where the original repo stands

Independently re-verified this desk in the vendored Lean tree
(zizorobotics/pvsnp @ bd8740e):

- zero `sorry`, zero custom axioms; one `native_decide` confined to the
  unrelated GuardedPooling SAT library (matches the prior audit);
- all `Derives 4 … const 1` theorems are over restricted classes
  (`Built`, `BuiltM 1`, `chain k`, `ER`) — confirmed verbatim in
  PCTight.lean / PCHajosBudget.lean / PCEdgeRes.lean;
- the strongest completeness theorem `PCHajosThm.refuted_some_degree` is
  existential in the degree: ∃ k, answerT G (3 + k) — confirmed verbatim;
- `hajos_rec` is a genuine formalisation of Hajós' theorem — real work;
- **the one statement P = NP needs — fixed-degree completeness over all
  graphs — is nowhere in the tree, and §5 proves it is not merely absent
  but false.**

The Lean development is a respectable piece of formalised mathematics
wrapped in a false headline. The mathematics itself — a sound,
polynomial-cost, incomplete algebraic refuter, complete at input-dependent
degree — was never in dispute. The headline was.
