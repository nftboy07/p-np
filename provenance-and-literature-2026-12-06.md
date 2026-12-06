# ECDLP-PROOF-V01 (P-256) — Provenance & Literature Dossier

Compiled 6 Dec 2026. Desk verification (done before this dossier): Q below is
exactly the RFC 9380 `hash_to_curve` output for the stated inputs — the
challenge point is a genuine nothing-up-my-sleeve point.

- Message: `p-256 is broken`
- Suite: `P256_XMD:SHA-256_SSWU_RO_` (RFC 9380)
- DST: `ECDLP-PROOF-V01-with-P256_XMD:SHA-256_SSWU_RO_`
- Q (compressed): `03d5ee5ee853eac4401a210b2f451ef59d61f769ffa89957c4e978286b24e26e39`
- Win condition: publish k with k·G = Q on NIST P-256; anyone can verify.

Status labels used below: **[VERIFIED]** = primary/credible published source;
**[REPORTED]** = credible secondary reporting; **[RUMOUR]** = unverified.

---

## 1. Provenance of this specific challenge

**Finding: no indexed public origin found.** Exact-string searches run
6 Dec 2026 for `"ECDLP-PROOF-V01"`, `"ECDLP-PROOF-V01-with-P256"`, the full
Q hex, and `"p-256 is broken" hash_to_curve` returned **zero hits naming this
challenge** — no issuer, no claim page, no bounty listing, no deadline, no
GitHub repository, and no claimed solution or partial progress. (One
social-platform search attempt timed out and was not retried; the web/GitHub
indexes are negative, which for a string this distinctive is strong evidence
the challenge has not been published on an indexed page as of today.)

The most plausible origin is the **2–5 Dec 2026 "P-256 is broken" rumour
wave**, in which a proof-demand of exactly this shape (publish a discrete log
of a verifiably random point, or withdraw the claim) is the natural response.
The documented elements of that wave:

- **[VERIFIED]** 2 Dec 2026: NSA advisory *Immediate Actions to Push Toward
  Post-Quantum* (PP-26-4956, with ONCD/CISA joint statement) urges NSS
  operators to accelerate PQC migration and inventory "ECDH/ECDSA curves
  other than P-384 and P-521" plus EdDSA. It names no attack and does not
  name P-256. NSA's press material says "Frontier SI companies" privately
  disclosed discoveries to the US government.
  (dev.to/dr_delta234 analysis, 5 Dec 2026; sobolewski.pro blog, Dec 2026)
- **[VERIFIED]** 3 Dec 2026: Chrome announced intent to stop trusting ECDSA
  P-256 **CA keys** from 15 Mar 2027; Mozilla said Firefox will favour P-384.
  (bitsight.com blog; dev.to/dr_delta234)
- **[REPORTED]** Filippo Valsorda's 2 Dec analysis reads the advisory's
  asymmetry (256-bit curves flagged, 384/521 not) as implying the 256-bit
  curves are "likely broken or significantly weaker", probably via classical
  cryptanalysis; he states explicitly that this is inference — no attack,
  algorithm, or bound is named. He stood by the reading on 4 Dec.
  (sobolewski.pro; vpetersson.com, 5 Dec 2026)
- **[RUMOUR]** Bruce Schneier, 3 Dec post on the advisory, added: he "heard
  from a reliable source that P-256 was broken", while saying he does not
  know the details and that panic is not warranted. Nadim Kobeissi told
  Reuters: "None of this indicates that they believe there's a practical
  break of P-256 today." (cryptobriefing.com; schneier.com blog, 3 Dec 2026)
- **[RUMOUR]** One outside analysis speculated a new classical algorithm
  might cut work on 256-bit curves from ~2^128 to "somewhere between 2^64
  and 2^85" operations. No paper, algorithm, or evidence accompanies this
  figure. (vpetersson.com, 5 Dec 2026)
- **[RUMOUR]** A 4 Dec Hacker News item alleged an AI found an improved
  classical attack on secp256k1; commenters dismissed it as speculation; no
  corroborating source exists. (ainews.leverageai.com.au radar)

**Adjacent but distinct challenges (do not confuse with this one):**

- **[REPORTED]** A "$250M Bitcoin challenge" publicised the same week asks
  for a secp256k1 key recovery "using AI or quantum computing". Different
  curve, different instance, no connection to ECDLP-PROOF-V01 found.
  (dev.to/correctover, ~5 Dec 2026)
- **[VERIFIED]** CurveSmash (Eigen Labs' Yukon team, live since 22 Oct 2026)
  pays weekly awards ($3,000/week across 8 tracks incl. a P-256 track) for
  cheaper *scored attack-cost estimates*, not for a solved discrete log. Best
  accepted P-256 cost on 20 Nov 2026: **127.2 bits** (vs 127.9 theoretical
  rho-with-negation baseline scale) — i.e. incremental constant-factor
  improvements only. (initiatives.thedao.fund; yukon.org/curvesmash)

**Bounty/deadline status for ECDLP-PROOF-V01 itself: none found.** No prize,
escrow, deadline, or submission channel is attached to the challenge in any
indexed source. It reads as a *put-up-or-shut-up proof demand* issued into
the rumour wave, not a funded bounty.

---

## 2. Published P-256 ECDLP research — state of the art

### 2.1 Classical: generic rho is still the best attack on P-256

- **[VERIFIED]** For a prime-order group, Shoup/Nechaev prove any *generic*
  algorithm needs Ω(√n) group operations. Parallel Pollard rho with the
  negation map attains √(πn/4): for P-256 (n ≈ 2^256) the expected cost is
  **≈ 2^127.8 group operations**. No published algorithm improves on this for
  P-256 or any standard prime-field curve.
  (isogenylabs.io/notes/ecdlp; MIT OCW 18.783 notes)
- **[VERIFIED]** CurveSmash's public leaderboard corroborates this from the
  optimisation side: after six weeks of open AI/agent competition, the best
  *accepted* P-256 attack cost is 127.2 bits — a ~0.8-bit constant-factor
  gain over the naive baseline, not an asymptotic improvement.
  (initiatives.thedao.fund)

### 2.2 Summation-polynomial index calculus: works on extension fields, dead on prime fields

- **[VERIFIED]** Semaev's summation polynomials (2004) give index calculus
  over F_{q^n}: Gaudry (2009) Õ(q^{2−2/n}) for fixed n ≥ 2; Diem (2011)
  proves subexponential complexity for suitable families with n growing.
  These results **require an extension field with a usable subfield** — the
  factor base is the set of points with x-coordinate in the subfield.
- **[VERIFIED]** Over prime fields there is no subfield, hence no factor
  base; twenty years of work (incl. Amadori–Pintore–Sala 2017, ePrint
  2017/609, which optimises the prime-field summation-polynomial approach)
  has produced **no complexity below generic rho** at any cryptographic size.
  The bottleneck is Gröbner-basis solving of the point-decomposition system,
  whose degree of regularity is not controlled by generic heuristics.
  (isogenylabs.io/cryptanalysis/summation-polynomials; ePrint 2017/609)
- Consequence for this challenge: index calculus offers **no avenue** at
  P-256's parameters. This is the single most important structural fact.

### 2.3 The two 2026 "subexponential" claims — conditional, not applicable

- **[REPORTED]** Oct–Nov 2026: Akshima, Bacho, Huang, Kiltz, Nishaburi,
  Nooripoor, Tittelbach, Wiedijk, "A Deterministic Subexponential-time
  Algorithm for the Discrete Logarithm Problem" (posted to the bochum-crypto
  GitHub repo 28 Oct 2026; IACR ePrint 2026/3020, 24 Nov 2026). Steven
  Galbraith's ellipticnews assessment: the result is **asymptotic and
  conditional, and does not apply to curves such as P-256 or Ed25519**.
  No independent technical validation and no concrete cost at P-256
  parameters has been published. (ainews.leverageai.com.au radar)
- **[REPORTED]** Liu, Zhang & Ren claim a below-square-root bound for
  prime-order prime-field curves that **depends on OpenAI's October Boolean
  tensor-contraction theorem**; no concrete comparison at P-256's actual
  parameters exists. Conditional on an unproven premise; not an attack.
  (hasitbeenpwned.com/ecc)

Neither claim changes the operative complexity for Q: **~2^128**.

### 2.4 Quantum: Shor resource estimates (the only real long-term threat)

- **[VERIFIED]** Roetteler, Naehrig, Svore, Lauter (ASIACRYPT 2017,
  arXiv:1706.06752): P-256 needs **2,330 logical qubits** and
  **≈ 1.26 × 10^11 Toffoli gates** for the full Shor algorithm.
- **[VERIFIED]** Google Quantum AI / Ethereum Foundation / Stanford, Mar
  2026 ("Securing Elliptic Curve Cryptocurrencies against Quantum
  Vulnerabilities", arXiv:2603.28846): two optimised circuits for the
  256-bit ECDLP (secp256k1; same size class as P-256) at **≤ 1,200 logical
  qubits / ≤ 90M Toffolis** (low-qubit) and **≤ 1,450 logical qubits /
  ≤ 70M Toffolis** (low-gate); compiled to < 500,000 physical qubits at
  10^-3 error rate, running in minutes. Circuits were withheld and disclosed
  via a zero-knowledge proof of the resource bounds; Schrottenloher
  independently reproduced comparable operating points (~1,192 / ~1,446
  logical qubits) two months later. Litinski (2023) had earlier estimated
  ~50M Toffolis on an active-volume architecture.
  (jos-quantum.de; postquantum.com; fieldguide.lamarrlabs.com)
- **[VERIFIED]** Hardware reality check: as of 2026 the largest devices have
  ~1,000–1,200 *physical* qubits and demonstrated logical-qubit counts in
  the tens to ~96 — roughly an order of magnitude below the ~1,200 logical
  qubits required, before fault-tolerance overheads. No existing machine can
  run this attack. (jos-quantum.de)

---

## 3. ECDLP size records (calibration)

All records are Pollard-rho computations; none uses a subexponential method.

| Instance | Size | Field | Year | Team / compute |
|---|---|---|---|---|
| secp112r1 (standard curve) | 112-bit group | prime | 2009 | Bos, Kaihara, Kleinjung, Lenstra, Montgomery — ~200 PlayStation 3s, ~6 months |
| Barreto–Naehrig curve | 114-bit group | prime | 2017 | Kusaka et al. — ~2,000 CPU cores, ~6 months; exploited the curve's extra automorphisms |
| sect113r1 / sect113r2 | 113-bit | binary | 2015 / 2016 | Wenger–Wolfger (FPGA cluster); Bernstein et al. (64–576 FPGAs, ~6 months) |
| E(F_{2^127}) curve | 117-bit group | binary | 2016 | Bernstein et al. — 576 FPGAs, ~200 days; largest ECDLP of any kind |
| ECC2K-130 (Certicom) | ~129-bit subgroup | binary Koblitz | — | **Unsolved**; expected ~2^60.9 iterations (Bailey et al.) |
| Bitcoin puzzle #135 | 134-bit *interval* | prime (secp256k1) | Jul 2026 | RetiredCoder — ~200 GPUs, ~5 months, ~2^67 ops |

(MIT OCW 18.783 notes; isogenylabs.io; hasitbeenpwned.com/ecc)

Two calibration warnings:

1. The **prime-field full-curve record is 114 bits** (2017), and that curve
   had extra automorphisms shortening the walk. The largest *standard-curve*
   prime-field solve is 112 bits (2009). P-256 is 256 bits: the gap is a
   factor of ~2^71 in expected group operations over the 114-bit record.
2. The Bitcoin-puzzle solves (109–134 "bits") are **interval** problems —
   the key is known to lie in a 2^n range, so kangaroo costs ~2^(n/2).
   Puzzle #135's ~2^67 operations say nothing about full 256-bit keys.
   ECDLP-PROOF-V01's k is a full-range secret: no interval structure exists
   to exploit.

---

## 4. Trapdoor / weak-class risk in P-256's parameters

### 4.1 The historical concern

- **[VERIFIED]** P-256's b coefficient is derived as b² ≡ SHA-1(SEED)/… per
  ANSI X9.62 from a 160-bit seed whose origin NIST/NSA never explained.
  Koblitz & Menezes documented the resulting suspicion ("A Riddle Wrapped
  in an Enigma", 2015); after Dual_EC_DRBG (a real, exploited NIST
  trapdoor — withdrawn 2014) the suspicion was rational.
- **[VERIFIED]** BADA55 (Bernstein, Chou, Chuengsatiansup, Hülsing,
  Lambooij, Lange, Niederhagen, van Vredendaal, "How to Manipulate Curve
  Standards", SSR 2015): a standard-setter with enough *freedom* in the
  generation procedure can search seeds/constants until the resulting curve
  lands in a weak class only they know — they demonstrated the method by
  generating fully "verifiably random" curves whose b begins with the bytes
  BADA55, passing all standard security checks. Bernstein–Lange estimated
  the NIST seed process offered ~70 bits of freedom — enough, *if* a
  suitable weak class existed and was known to the designer.
  (safecurves.cr.yp.to/bada55; ePrint, SSR 2015 paper)

### 4.2 The October 2026 seed resolution — the seed-trapdoor theory is now largely closed

- **[VERIFIED]** 16 Oct 2026: Anthropic's Frontier Red Team published that
  the NIST prime-curve seeds are **raw `lrand48` output** (the 1990s C
  library LCG) seeded from Unix timestamps in 1997–98. P-256's seed is
  candidate **#1,842** of a run started 16 Aug 1997, 01:52:34 UTC.
  Filippo Valsorda (who ran the public seed bounty) independently
  reimplemented and confirmed; reproduction code is public (CC0).
  (blog.satosh.ie; pickuma.com; 9to5ai.tech — all reporting Anthropic's post
  and Valsorda's verification)
- **[VERIFIED]** Anthropic's own framing: "This is not a cryptographic
  break, new attack, or weakness in the ECDSA curves." Valsorda: the
  lrand48 process left "barely 30 bits of freedom" — far below the ~70 bits
  the BADA55-style seed search would have needed. The curves are
  reproducible from scratch from the published timestamps.
- **[REPORTED]** Residual open items (none is a known weakness): the
  selection rule that picked candidate 1,842 over other valid candidates
  (e.g. #876 also yields a usable curve) is undocumented; the base-point
  (generator) derivations for P-224/256/384/521 remain unexplained; one
  binary-curve seed (B-163) still fits nothing. A Dec 2026 analysis
  (Rick Mark-Penwell) notes the generator is a free choice in the r1 family
  but also that in a prime-order group a chosen generator is **not by
  itself a discrete-log trapdoor** — all generators are equivalent under
  the group law — and a scan found no structured/small generator for the
  NIST curves. (blog.satosh.ie; rickmark.me)

### 4.3 Is there a test for membership in a weak class?

- **[VERIFIED]** For every *known* weak class there is a cheap, decisive
  test, and P-256 passes all of them (this is the SafeCurves checklist):
  group order is prime (cofactor 1, so no Pohlig–Hellman/small-subgroup
  route); trace ≠ 1 (not anomalous — no Semaev/Smart/Satoh–Araki p-adic
  lift); embedding degree is enormous (no MOV/Frey–Rück pairing transfer);
  CM discriminant is large in absolute value (no small-discriminant
  endomorphism shortcut beyond the known ones); the twist has prime-order
  subgroup too (twist-secure enough for ECDH ladders per SafeCurves
  criteria for P-256's twist, unlike P-224).
- **[VERIFIED]** For an *unknown* weak class there is, by definition, **no
  test** — that was the entire BADA55 point. The defence is not a test but
  *rigidity of generation*: minimise the designer's freedom so there is no
  room to search for a weak instance. Post-Oct-2026, P-256's seed freedom
  is measured at ~30 bits and the generation is reproducible, which is why
  the seed-trapdoor theory is now considered mostly closed — but the
  generator's provenance remains a documented gap, and no test can certify
  a curve against a weak class nobody has published.

---

## 5. Bottom line for the campaign

1. **Origin:** unidentifiable from indexed public sources as of 6 Dec 2026;
   no bounty, deadline, or claim page is attached. It emerged inside the
   2–5 Dec 2026 rumour wave (NSA advisory → Valsorda inference → Schneier
   hearsay) as a proof-demand. No solution has been claimed anywhere we can
   see.
2. **Strongest published attack avenue:** there isn't one below generic
   Pollard rho. Summation-polynomial index calculus is structurally dead
   over prime fields; both 2026 subexponential claims are conditional and
   explicitly non-applicable to P-256. Real complexity stands at
   **≈ 2^127.8 group operations** (CurveSmash's best accepted optimised
   cost: 127.2 bits). The only polynomial-time route is Shor on a
   fault-tolerant quantum computer (~1,200–2,330 logical qubits depending
   on circuit generation) — at least an order of magnitude beyond any
   demonstrated logical-qubit count.
3. **Records:** largest full ECDLP ever solved is 117 bits (binary field,
   2016); largest prime-field is 114 bits (2017, automorphism-assisted);
   largest standard prime-field curve is 112 bits (2009). P-256 sits ~2^71
   times beyond the prime-field record in expected work.
4. **Trapdoor risk:** the seed-based BADA55 scenario was substantially
   defused in Oct 2026 (lrand48 origin, ~30 bits of freedom, independently
   reproduced). Known-weak-class tests all pass for P-256; unknown-class
   membership is untestable in principle — the residual risk is
   epistemic, not computational.

*Sources are cited inline per claim. Search coverage note: exact-string web
and GitHub-index searches were run 6 Dec 2026; one social-platform search
timed out and was not retried, so X/Twitter coverage rests on web-index
results rather than a native X search.*
