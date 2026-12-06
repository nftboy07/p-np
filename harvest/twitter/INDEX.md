# Twitter/X Harvest — pvsnp P = NP Claim

Harvested 2026-12-06 ~00:44 IST. Structured data: [posts.json](posts.json) in this directory.

## Headline finding

The pvsnp claim has a **tiny, self-contained X footprint: the author's own posts and nothing else.**
There is no expert pile-on, no endorsement thread, no quote-post rebuttal of pvsnp itself anywhere
in the indexed record. `"pvsnp" site:x.com` returns **zero** indexed results, and a full-text
search of the Instagram/Facebook/Threads index returns **zero** mentions of pvsnp, zizorobotics,
or the author. The claim was not amplified — it was ignored by the very community (complexity
theory / Lean) that would have to certify it, while a much louder, unrelated P = NP rumour
complex ran in parallel and absorbed all expert attention.

## Who is talking

| Who | Role |
|---|---|
| Ziad Ramadan — @ImZiadRamadan (GitHub: zizorobotics) | The claimant. Author-promotion update series, 29–30 Nov 2026, crediting ChatGPT and Claude. Links repo `github.com/zizorobotics/pvsnp-lean` (Lean 4.31.0, 24 files, ~10,300 lines) and a Zenodo manuscript, *"A Proposed Proof of P = NP via Unified Algebraic Contraction"*. |
| "Nonce" (ai.satyajit.si) | The only detailed rebuttal found — a long-form web article (not an X thread) that read the Lean code and the primary X posts. Verdict: the solver decides correctly only because it falls back to exhaustive branching; the headline 1-in-3 SAT theorem is not in the repo; the manuscript itself concedes decision correctness "does not establish unrestricted polynomial tractability". |
| Everyone else in the record | Talking about *other* claims in the same news cycle (see sentiment split) — not pvsnp. |

**Identity note for the campaign:** the X posts (30 Nov) cite repo **pvsnp-lean**; the repo in the
campaign brief, **zizorobotics/pvsnp** (~22.9k lines, ~5 Dec), appears to be a later, expanded
successor. Same author, same claim lineage.

## Counts

- On-claim X posts recovered: **1** (one status URL from the author's 29–30 Nov update series; the rest of the series is referenced by coverage but not individually indexed).
- Expert rebuttals of pvsnp specifically on X: **0**.
- Endorsements by third parties on X: **0**.
- Adjacent X posts in the same rumour cycle (not about pvsnp): **7** captured.
- Cross-platform (IG/FB/Threads) mentions of pvsnp/zizorobotics/Ramadan: **0** of 50 returned results.

## Sentiment split

| Category | Count | Notes |
|---|---|---|
| Promotion (author) | 1 post / 1 series | Ramadan's own updates; no third-party promotion found. |
| Sceptical / expert rebuttal of pvsnp | 0 on X; 1 on the web | The ai.satyajit.si code read (brute-force fallback; named theorem absent from repo). |
| Expert rebuttal of the *wider* rumour complex | 4+ | Aaronson (blog, screenshotted to X, caveats usually cut), Fortnow, Alex Thorn's source-tracing, Kobeissi's dismissal — none mention pvsnp. |
| Neutral / context | 3 | afterpnp.com outage-theory tracker (self-debunking), Hoskinson briefing post, anonymous-rumour amplification chain. |
| Endorsement | 0 | None found from any researcher, Lean account, or institution. |

## The 3 most significant posts

**1. The claim itself — Ziad Ramadan, 30 Nov 2026, 09:12 UTC**
https://x.com/ImZiadRamadan/status/2127329980258394432

> "NEW UPDATES TO MY PROOF of P = NP. Another SAT-3 has reportedly just been verified, specifically the General 1-in-3 SAT which is proven NP Complete. All inputs are passed with lean, and the polynomial bound generalises across all arbitrary sizes."

(Remainder: asserts polynomial worst-case runtime is solved for this family, "which proves, again… that P = NP"; links the GitHub repo. Engagement figures were not present in the indexed sources retrieved.)

**2. The biggest P = NP post of the cycle — Justin Perry, 25 Nov 2026, 16:28 UTC** *(a different, unrelated claim — included because it is what most "P = NP on X" traffic actually was, and the two are easily conflated)*
https://cellcog.ai/blog/p-equals-np-proof-claim/ (post read via X API by CellCog)

> "We have done it. We've proven P = NP. We will post our AI-assisted 45,000 page proof, completely open and available to the public for scrutiny, as soon as possible."

1,856,920 views by 30 Nov. No proof was ever posted; on 27 Nov Perry reframed it as "an X post mocking the current AI zeitgeist" — that correction got 3,536 views.

**3. The expert centre of gravity — Scott Aaronson, 24–27 Nov 2026** *(blog posts, but they were the content X actually circulated, usually with his caveats stripped)*
https://scottaaronson.blog/?p=10379

Aaronson: "virtually certain" AI labs hold unpublished cryptography results, far less sure what they are; the rumoured factoring result unvouched-for (later struck through); and for the first time he feels a proof of **P ≠ NP** is close — the opposite conclusion to the rumour his words were used to fuel. His 27 Nov follow-up: the expected result "will not lead to imminent danger for any currently deployed cryptosystems."

## Interpretation

Absence is the data here. A genuine P = NP candidate draws immediate, named, public fire from
complexity theorists (compare: the Perry post drew 1.9M views in five days; the ETH/VP≠VNP lab
results drew Aaronson, Fortnow, CIRG and national-media coverage within 48 hours). The pvsnp
claim drew **none of that** — one author posting updates into a void, one independent web analyst
reading the code and finding the brute-force fallback, and zero engagement from any account whose
opinion would matter. On X, this claim was never under expert fire because it never registered.

## Queries tried

social.search (since 2026-11-29): "pvsnp P equals NP claim", "zizorobotics pvsnp", "P = NP proof
Lean 3-colourability polynomial closure". browser.search: "pvsnp zizorobotics P = NP twitter
x.com", `"pvsnp" site:x.com` (no results), `"zizorobotics" twitter`, `ImZiadRamadan "P = NP" proof
X post`, `"ImZiadRamadan"`, "afterpnp.com P vs NP", `"P = NP" Lean GF(3) 3-colourability
Nullstellensatz`, `"Unified Algebraic Contraction" Zenodo Ramadan`, "github.com/zizorobotics
pvsnp-lean". One long-form source (ai.satyajit.si) could not be opened directly (fetch blocked);
its content was captured via multiple independent search excerpts instead.

## Sources

- https://ai.satyajit.si/articles/p-vs-np-november-2026 — primary-post quotations, timestamps, Lean code read
- https://cellcog.ai/blog/p-equals-np-proof-claim/ — Perry posts with X API view counts
- https://www.datacamp.com/blog/p-vs-np-ai-rumor and https://medium.com/@margokholostova/what-a-p-vs-np-proof-would-mean-for-bitcoin-89a1b9a10c73 — rumour timeline, Thorn tracing
- http://quantumfrontier.substack.com/p/eight-days-of-telephone-how-ai-proved — Hoskinson / Kobeissi posts
- https://hasitbeenpwned.com/research/2026-11-26/ and https://inttel.io/blog/p-vs-np-encryption-rumors/ — cycle context
