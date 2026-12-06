# PVSNP prove-or-break — literature lane: do published proof-complexity results already refute fixed-degree-4 completeness?

Date: 2026-12-06. Lane: published literature only (primary sources). Companion records: pvsnp-lean-audit-2026-12-05.md, pvsnp-counterexample-hunt-2026-12-05.md.

## The question

The pvsnp claim needs, as its missing piece, **completeness of the GF(3) polynomial closure at fixed total degree 4**: for every non-3-colourable graph G, the closure of the colouring axioms (per-vertex variables over GF(3), edge equations, multiplication by monomials up to total degree 4, exponents reduced by x³ = x) must derive the constant 1.

A "closure derives 1 at degree ≤ d" event is exactly a **Nullstellensatz (NS) certificate of degree ≤ d** for the same polynomial system, computed in the quotient ring GF(3)[x]/(x_v³ − x_v): the closure at degree d spans precisely the degree-≤ d part of the ideal, so 1 is in the closure iff an NS certificate Σ q_i f_i = 1 with deg(q_i f_i) ≤ d exists. NS is the static special case of polynomial calculus (PC): PC simulates NS at the same degree, so **every PC degree lower bound is also an NS degree lower bound** (both main papers below state this implication explicitly). The question is therefore: does the literature prove that NS/PC refutations of non-3-colourability require degree growing with n for some family of graphs?

## Verdict (summary)

**(a) — Yes. Published, peer-reviewed results already kill fixed-degree completeness.** Two independent theorems give **linear-in-n degree lower bounds** for refuting non-3-colourability, over **any field** (GF(3) included verbatim):

- **Worst case (explicit family):** Lauria & Nordström (CCC 2017) — explicit bounded-degree non-k-colourable graphs on O(n) vertices require PC degree Ω(n), regardless of the field.
- **Average case (random family):** Conneryd, de Rezende, Nordström, Pang & Risse (FOCS 2023) — sparse random graphs (random d-regular and Erdős–Rényi G(n, d/n), any constant d ≥ 6) require PC, and hence NS, degree Ω(n) almost surely, over any field. This family **directly overlaps the desk battery's random phase-transition instances** (same sparse random model, larger n).

One precision, developed in §4: the published transfer of these bounds to *single-variable-per-vertex* encodings (Lauria–Nordström Prop. 2.2) is stated for the Bayer root-of-unity encoding, which **cannot be formulated in characteristic 3** (x³ − 1 = (x − 1)³; there is no primitive cube root of unity in any characteristic-3 field). The pvsnp encoding (values = GF(3) itself, vertex polynomial x³ − x) is not literally the Bayer encoding. However, over GF(3) the pvsnp encoding and the standard indicator encoding are inter-reducible at **constant-factor degree cost** by an elementary substitution (§4.3), so the linear lower bounds transfer and degree 4 is refuted for all sufficiently large n in these families. Confidence: **high (~90%)** — the only non-published step is that elementary encoding equivalence; all hard content is published and peer-reviewed.

## 1. The killing results

### 1.1 Lauria & Nordström 2017 — worst case, explicit bounded-degree graphs, any field

Massimo Lauria, Jakob Nordström, *Graph Colouring Is Hard for Algorithms Based on Hilbert's Nullstellensatz and Gröbner Bases*, Proc. 32nd Computational Complexity Conference (CCC '17), 2017; full version arXiv:2306.00125 (June 2023).

> **Theorem 1.1 (informal).** "For any constant k ≥ 3 there are explicit families of graphs {G_n} of size O(n) and constant vertex degree, which are not k-colourable but for which the polynomial calculus proof system requires linear degree, and hence exponential size, to prove this fact, **regardless of the underlying field**."

> **Corollary 1.2.** "There are explicit families of non-3-colourable graphs such that the algorithms based on Hilbert's Nullstellensatz over GF(2) in [DLMM08, DLMM11] need to find certificates of **linear degree**, and hence must solve systems of linear equations of exponential size, in order to certify non-3-colourability."

Method: reduction from functional pigeonhole principle (FPHP) formulas on bounded-degree boundary-expander bipartite graphs, using the PC degree lower bound of Mikša & Nordström [MN15]; the reduction is derivable in PC in constant degree, so FPHP hardness transfers to colouring hardness. The graphs are gadget graphs built from FPHP instances — explicit, bounded-degree, and non-3-colourable. Since PC simulates NS degree-for-degree, the linear PC degree bound is a linear NS degree bound for the same (indicator) encoding.

### 1.2 Conneryd, de Rezende, Nordström, Pang & Risse 2023 — average case, sparse random graphs, any field

Jonas Conneryd, Susanna F. de Rezende, Jakob Nordström, Shuo Pang, Kilian Risse, *Graph Colouring Is Hard on Average for Polynomial Calculus and Nullstellensatz*, Proc. 64th IEEE Symposium on Foundations of Computer Science (FOCS '23), DOI 10.1109/FOCS57990.2023.00007; full version arXiv:2503.17022 (March 24, 2025).

> **Abstract.** "We prove that polynomial calculus (and hence also Nullstellensatz) **over any field** requires **linear degree** to refute that sparse random regular graphs, as well as sparse Erdős–Rényi random graphs, are 3-colourable. Using the known relation between size and degree for polynomial calculus proofs, this implies strongly exponential lower bounds on proof size."

> **Theorem 1.1 (informal).** "For any d ≥ 6, polynomial calculus (and hence also Nullstellensatz) requires asymptotically almost surely linear degree to refute that random d-regular graphs, as well as Erdős–Rényi random graphs, are 3-colourable. These degree lower bounds hold over any field, and also imply exponential lower bounds on proof size."

The graphs are genuinely non-3-colourable: for d ≥ 6, χ(G) ≥ 4 a.a.s. in both models (their Lemma 2.8). The degree bound is linear in the number of vertices n, with a constant depending only on d (via the sparsity scale ℓ = n/(4d)^{O(1)} of their Lemma 2.7). The proof adapts the girth-based design/pseudo-reduction method of Romero–Tunçel [RT22] from the root-of-unity encoding to the indicator encoding, strengthened with random-graph sparsity.

**This is the strongest single citation for the campaign**: the family is the same sparse random family the desk battery samples (the battery's n = 20–40 phase-transition instances are G(n, d/n)-type graphs at small n), the statement is about 3-colourability specifically, the system is PC/NS, and the field is arbitrary — GF(3) is not an exception.

### 1.3 Romero & Tunçel 2022 — girth-based NS degree lower bound (single-variable encoding)

Julián Romero, Levent Tunçel, *Graphs with Large Girth and Chromatic Number Are Hard for Nullstellensatz*, arXiv:2212.05365 (December 2022; revised February 12, 2024).

> **Abstract.** "We show that for every non-k-colorable graph with n vertices and girth g > 4k, the [Nullstellensatz] algorithm is required to solve systems of size at least n^{Ω(g)} in order to detect its non-k-colorability."

The authors' own summary of the degree content: a non-k-colourable graph of girth g needs a Nullstellensatz certificate of **degree Ω(g)** (their talk abstract states "at least g/2k levels of the Nullstellensatz hierarchy"). This result is proved for the Bayer/De Loera single-variable (root-of-unity) encoding — historically the first super-constant NS degree lower bound for colouring in that encoding — and is the technique the FOCS '23 paper builds on. On its own it gives only Ω(log n) for sparse random graphs (their girth is O(log n)); the FOCS paper's contribution is exactly the strengthening to Ω(n).

### 1.4 Earlier/weaker bounds (context)

- **[DMP+15]** (De Loera et al., as reported in [CDRNPR25, §1.1]): NS degree lower bound **k + 1** for k colours. For k = 3 this says degree ≥ 4 is sometimes necessary — i.e., degree 3 does not suffice in general — but it does not by itself refute degree-4 completeness; it is exactly the boundary the claim sits on, and it stood as the best known bound until 2017.
- **De Loera, Lee, Margulies & Onn (and Margulies' thesis/poster work)**: conditional observation — if NS degree for non-k-colourability were bounded by a constant over all graphs, non-colourability would have polynomial-size, polynomially checkable certificates for every instance (NP = coNP consequence); hence, unless NP = coNP, *some* infinite family must have growing NS degree. The 2017/2023 theorems above make this unconditional and linear.
- **Engine results used above**: Mikša & Nordström, *A Generalized Method for Proving Polynomial Calculus Degree Lower Bounds*, CCC '15; J. ACM 71(6), Article 37 (2024), DOI 10.1145/3675668 (FPHP on expanders requires linear PC/PCR degree); Alekhnovich & Razborov, *Lower bounds for polynomial calculus: non-binomial case*, Proc. Steklov Inst. Math. 242 (2003), 18–35 (the expansion-based degree-lower-bound method); Impagliazzo, Pudlák & Sgall (1999) for degree⇒size. Buss's "design" method (1998) is the NS-side functional technique used by RT22/CDRNPR25. No colouring-specific NS/PC degree bound was found under the names Buss–Gimpel or DeMillo–Lipton–Schwartz–Zippel; the DLSZ polynomial method underlies counting arguments but is not itself a colouring degree bound.

## 2. Which families have PROVEN growing degree, and how fast?

| Family | System | Bound | Source |
|---|---|---|---|
| Explicit bounded-degree graphs from FPHP on expanders (gadget graphs), any fixed k ≥ 3 | PC (hence NS), indicator encoding, **any field** | degree **Ω(n)** (linear); size exp(Ω(n)) | Lauria–Nordström, CCC '17, Thm 1.1 |
| Same family, root-of-unity (Bayer/De Loera) encoding | NS, over GF(2) stated concretely | certificate degree **Ω(n)** | Lauria–Nordström, Cor. 1.2 |
| Sparse random d-regular graphs, any constant d ≥ 6 | PC (hence NS), indicator encoding, **any field** | degree **Ω(n)** a.a.s. | Conneryd et al., FOCS '23, Thm 1.1 |
| Sparse Erdős–Rényi G(n, d/n), any constant d ≥ 6 | PC (hence NS), indicator encoding, **any field** | degree **Ω(n)** a.a.s. | Conneryd et al., FOCS '23, Thm 1.1 |
| Any non-k-colourable graph with girth g > 4k | NS, Bayer/De Loera encoding | degree **Ω(g)** (systems of size n^{Ω(g)}) | Romero–Tunçel, arXiv:2212.05365 |

So the growth is **linear in n** (not merely n^ε) in both the worst-case and average-case results.

## 3. Overlap with the families the claim must handle

Completeness at degree 4 is a **for-all-graphs** statement: a single infinite family with unbounded required degree refutes it. Overlap assessment per family named in the brief:

- **Random phase-transition graphs — DIRECT OVERLAP.** The FOCS '23 family is sparse random graphs at constant average degree d ≥ 6, above the 3-colourability threshold (d_c ≈ 4.7 for G(n, d/n)); the desk battery's 15 random instances (n = 20–40, 14 UNSAT) are the same distribution at small n. The published bound is asymptotic (hidden constant depends on d), so it does not by itself name a small n where degree 5 is forced — but it refutes the universal claim, which is what a P = NP proof needs. The battery's job is to find where the growth starts showing at concrete sizes; the theorem guarantees it must.
- **Mycielski graphs — NO published bound found.** No paper was found proving an NS/PC degree lower bound specifically for Mycielski graphs. The girth route cannot supply one: Mycielski graphs have girth 4 (M_3 = C_5 has girth 5), while Romero–Tunçel requires g > 4k = 12 and would give only Ω(g) = O(1) anyway. The De Loera–Margulies experimental literature *computed* NS degrees for small Mycielski graphs and found small degrees at small sizes — consistent with the desk's own finding that Mycielski(C5) (11 vertices) is refuted at degree 4. Whether the required degree grows along the Mycielski sequence is, as far as the published record goes, an open empirical question — it is precisely what the desk battery / independent-implementation lanes measure. This does not help the claim: the kill comes from the random and FPHP families.
- **Hajós constructions — no published degree connection found.** No proof-complexity result was found tying Hajós depth to NS/PC degree. The repo's own theorem (completeness at degree 3 + k, k = Hajós fold depth) appears to be the only degree-vs-Hajós-depth statement anywhere. Note the consistency: the hard families above have Hajós depth growing with n, so the published lower bounds are *compatible* with the repo's proven 3 + k completeness and refute exactly the extra assertion the proof of P = NP would need — that k (equivalently, the degree) can be capped at a constant (degree 4 = 3 + 1) for all graphs.

## 4. The GF(3) specifics

### 4.1 The field choice does not rescue the claim

Both killing theorems are stated **over any field**: Lauria–Nordström Thm 1.1 "regardless of the underlying field"; Conneryd et al. abstract/Thm 1.1 "over any field". For the standard indicator encoding (variables x_{v,c} ∈ {0,1}, axioms x_{v,c}² − x_{v,c}, Σ_c x_{v,c} − 1, x_{v,c}x_{v,c′}, x_{u,c}x_{v,c}), GF(3) is explicitly inside the scope of the published bounds.

### 4.2 The one real difference: the root-of-unity encoding does not exist in characteristic 3

The literature's transfer of indicator-encoding bounds to single-variable encodings is:

> Lauria–Nordström, Proposition 2.2 (as quoted in [CDRNPR25, §2]): "If the field F we are working over contains, or can be extended to contain, a primitive kth root of unity, then … a polynomial calculus degree lower bound for Col(G, k) also applies to Bayer's formulation [Bay82] of k-colourability, where each colour corresponds to a kth root of unity." The transfer is a linear variable substitution (Lauria–Nordström §1.3).

For k = 3 in characteristic 3 this hypothesis can never hold: x³ − 1 = (x − 1)³ over any field of characteristic 3, so 1 is the *only* cube root of unity in any extension; there is no primitive cube root of unity to adjoin. The Bayer/De Loera encoding (vertex polynomial x_v³ − 1, colours = {1, ω, ω²}) is therefore **not formulable over GF(3)**, and Proposition 2.2 does not literally cover the pvsnp system. This is presumably why pvsnp uses the characteristic-3-native encoding instead: colours = the three elements of GF(3) itself, vertex polynomial x_v³ − x_v (which is separable in char 3: derivative −1 ≠ 0, roots exactly 0, 1, 2), edge polynomial forcing x_u ≠ x_v (e.g. (x_u − x_v)² − 1, using that nonzero elements of GF(3) square to 1).

### 4.3 …but the GF(3)-native encoding is equivalent to the indicator encoding at constant-factor cost (desk derivation)

Over GF(3), define for each vertex v and colour c ∈ {0, 1, 2} the polynomial e_{v,c} = 1 − (x_v − c)². On GF(3)-points, e_{v,c} is exactly the indicator of "x_v = c" (because t ≠ c in GF(3) ⇒ (t − c)² = 1). Conversely x_v = Σ_c c · x_{v,c} expresses the single variable as a *linear* form in indicator variables. Under these two substitutions:

- each pvsnp axiom (vertex polynomial x_v³ − x_v; edge polynomial in x_u, x_v) maps to a polynomial in the indicator variables that vanishes on every proper colouring and lies in the indicator ideal via a **constant-degree certificate involving at most the 1–2 vertices of the axiom** (a finite local ideal-membership fact, independent of G and n);
- each indicator axiom maps back to a polynomial in the x_v of at most twice its degree lying in the pvsnp ideal, again via constant-degree local certificates (this is where e_{v,c} = 1 − (x_v − c)² being degree 2 is used).

Consequently NS (and PC) refutation degrees for a graph G in the two encodings over GF(3) differ by at most a constant factor and an additive constant. An Ω(n) lower bound for the indicator encoding therefore yields an Ω(n) lower bound for the pvsnp encoding: **degree-4 completeness for all non-3-colourable graphs is false**; the required degree exceeds 4 for all sufficiently large graphs in the Lauria–Nordström and random families. (This is the same style of substitution argument as LN17 Prop. 2.2, adapted to the characteristic-3 encoding; it is a desk derivation, not a quoted theorem — the only step in this record not taken verbatim from a published source, and it is elementary.)

### 4.4 The exponent cap x³ = x changes nothing

Working modulo the field equations x_v³ − x_v is the standard finite-field setup, exactly analogous to the Boolean axioms x² − x built into PC/NS over the indicator encoding (Conneryd et al. work "tacitly over F[x₁,…,xₙ]/⟨x₁² − x₁, …, xₙ² − xₙ⟩"). Adding these axioms is already accounted for in the lower bounds and in the transfer of §4.3. The cap makes the closure finite and the per-degree linear algebra well-defined; it does not lower the required degree below the published bounds.

### 4.5 Consequence for the closure's running time

At degree d the closure manipulates up to ~n^{d} monomials (basis ≤ numMonos n at the capped degree, per the repo's own cost theorem shape). With d = Ω(n) forced on the hard families, the closure computation is exponential-time there — so the polynomial-cost half of the claim also fails on exactly the instances where completeness fails, independent of the solver's SAT-side greedy witness search (which the desk's Lane B already showed is a partial, non-backtracking pass).

## 5. Verdict

**(a) Published results already kill fixed-degree completeness.**

- **Theorem + family (average case):** Conneryd, de Rezende, Nordström, Pang & Risse, FOCS 2023 (full version arXiv:2503.17022), Theorem 1.1 — PC and NS over any field require linear degree Ω(n) to refute 3-colourability of sparse random d-regular and Erdős–Rényi random graphs (any constant d ≥ 6), a.a.s.
- **Theorem + family (worst case):** Lauria & Nordström, CCC 2017 (full version arXiv:2306.00125), Theorem 1.1 — explicit bounded-degree non-k-colourable graphs require PC degree Ω(n) over any field; Corollary 1.2 — the same, as linear-degree NS certificates, for the De Loera et al. Nullstellensatz algorithm.
- **Caveat, precisely named:** the published single-variable-encoding transfer (LN17 Prop. 2.2) covers the root-of-unity encoding, which does not exist in characteristic 3; applying the kill to pvsnp's exact GF(3) encoding uses the constant-factor encoding equivalence of §4.3 (desk derivation, elementary). The difference between the systems is therefore real but inessential — it changes constants, not the linear growth.
- **Not covered by any published bound:** Mycielski graphs specifically (girth route inapplicable, no family-specific bound found) and Hajós depth as a parameter (no literature). Neither gap helps the claim, since completeness is universal and two other families already falsify it.
- **Confidence: high (~90%).** The residual uncertainty is concentrated entirely in the §4.3 local-membership step, which is a finite check, not a research question.

**Strongest single citation:** Jonas Conneryd, Susanna F. de Rezende, Jakob Nordström, Shuo Pang, Kilian Risse, "Graph Colouring Is Hard on Average for Polynomial Calculus and Nullstellensatz," FOCS 2023, DOI 10.1109/FOCS57990.2023.00007; full version arXiv:2503.17022 — Theorem 1.1: linear NS/PC degree, over any field, for sparse random graphs refuting 3-colourability.

## References

1. Jonas Conneryd, Susanna F. de Rezende, Jakob Nordström, Shuo Pang, Kilian Risse. *Graph Colouring Is Hard on Average for Polynomial Calculus and Nullstellensatz.* Proc. 64th IEEE FOCS, 2023. DOI 10.1109/FOCS57990.2023.00007. Full version: arXiv:2503.17022 (March 24, 2025).
2. Massimo Lauria, Jakob Nordström. *Graph Colouring Is Hard for Algorithms Based on Hilbert's Nullstellensatz and Gröbner Bases.* Proc. 32nd CCC, 2017. Full version: arXiv:2306.00125 (June 2, 2023). (Theorem 1.1; Corollary 1.2; Proposition 2.2 encoding transfer.)
3. Julián Romero, Levent Tunçel. *Graphs with Large Girth and Chromatic Number Are Hard for Nullstellensatz.* arXiv:2212.05365 (December 2022; revised February 12, 2024). DOI 10.48550/arXiv.2212.05365.
4. Mladen Mikša, Jakob Nordström. *A Generalized Method for Proving Polynomial Calculus Degree Lower Bounds.* Proc. CCC '15; J. ACM 71(6), Article 37 (2024). DOI 10.1145/3675668.
5. Mikhail Alekhnovich, Alexander A. Razborov. *Lower Bounds for Polynomial Calculus: Non-Binomial Case.* Proc. Steklov Inst. Math. 242 (2003), 18–35.
6. Jesús A. De Loera, Jon Lee, Peter Malkin, Susan Margulies. *Hilbert's Nullstellensatz and an Algorithm for Proving Combinatorial Infeasibility.* Proc. ISSAC 2008; arXiv:0801.3788. (The NS algorithm/encoding line [DLMM08, DLMO09, DLMM11, DMP+15]; the k + 1 degree lower bound is [DMP+15] as reported in ref. 1, §1.1.)
7. Paul Beame, Russell Impagliazzo, Jan Krajíček, Toniann Pitassi, Pavel Pudlák. *Lower Bounds on Hilbert's Nullstellensatz and Propositional Proofs.* Proc. 35th IEEE FOCS, 1994. [BIK+94 — the Nullstellensatz proof system.]
8. Michael Clegg, Jeff Edmonds, Russell Impagliazzo. *Using the Groebner Basis Algorithm to Find Proofs of Unsatisfiability.* Proc. 28th ACM STOC, 1996. [CEI96 — polynomial calculus.]
