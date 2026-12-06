# Web harvest — pvsnp / zizorobotics P = NP claim, outside GitHub and Twitter/X

Harvest date: 2026-12-06 (IST). Scope: public web discussion of the zizorobotics
P = NP claim, EXCLUDING GitHub and Twitter/X (covered by other lanes).

## Headline finding

The claim has essentially **one** piece of substantive coverage outside GitHub/X,
and it is about the author's earlier repo **zizorobotics/pvsnp-lean**
(1-in-3 SAT / "Unified Algebraic Contraction", late Nov 2026) — not the newer
**zizorobotics/pvsnp** repo (GF(3) degree-4 polynomial closure deciding graph
3-colourability, ~23k lines of Lean 4, created ~5 Dec 2026). For the new
`pvsnp` repo specifically, **zero discussion was found anywhere checked**.

## Hits

| # | Venue | Item | Date | File |
|---|-------|------|------|------|
| 1 | Blog — ai.satyajit.si (Satyajit, "Nonce") | "P vs NP, November 2026: a claimed proof, an RSA rumour, and the lattice result behind CIRG" — reads and debunks Ziad Ramadan's claim; identifies code as zizorobotics/pvsnp-lean (Lean 4.31.0, 24 files, ~10,300 lines) and a Zenodo manuscript "A Proposed Proof of P = NP via Unified Algebraic Contraction". Verdict: solver falls back to exhaustive branching, polynomial bounds cover one contrived family + pre-branching work, the named 1-in-3-SAT theorem is not in the repo. | 2026-11-30 (state as of 1 Dec 2026) | [item-01](item-01-satyajit-p-vs-np-november-2026.md) — https://ai.satyajit.si/articles/p-vs-np-november-2026 |

That is the complete hit list: **1 item**.

## Author presence (outside GitHub/X)

- The claimant is named by the Satyajit article as **Ziad Ramadan (with ChatGPT and Claude credited)**. His announcement posts were on X (other lane). No personal website, blog, or other-platform presence for the author was found in search results.
- A Zenodo manuscript, "A Proposed Proof of P = NP via Unified Algebraic Contraction", is referenced by the Satyajit article as the claim's manuscript. The Zenodo record itself was **not directly located** via site:zenodo.org search (searches returned only unrelated P = NP records by other authors); recorded here as referenced-but-unverified.

## Venues checked — NIL results (absence is data)

| Venue | How checked | Result |
|-------|-------------|--------|
| Hacker News (news.ycombinator.com) | Web searches for pvsnp / zizorobotics on HN; HN results surfaced only generic P vs NP threads and an Oct 2025 thread about a DIFFERENT repo (comphomology/pvsnp-formal). Direct hn.algolia.com API check could NOT be completed — browser.open failed with a tool-level error (see Method gaps). | No pvsnp/zizorobotics submission or comment found |
| Reddit (r/math, r/compsci, r/theoreticalcs, r/lean, r/cryptography) | site:reddit.com searches for "pvsnp" and "zizorobotics" | No results |
| Lean Zulip (leanprover.zulipchat.com) | site-scoped searches for pvsnp / "P = NP" / colouring | No relevant discussion; only an unrelated 2023 Kevin Buzzard talk PDF mentioning P=NP in passing |
| MathOverflow | site:mathoverflow.net searches | No results |
| Math StackExchange / CS StackExchange | site-scoped searches | No results |
| Shtetl-Optimized (Scott Aaronson, scottaaronson.blog) | site-scoped searches + review of Nov–Dec 2026 posts (VP≠VNP, Riemann Hypothesis, ETH, lattice posts, incl. Dec 2 "Facts only") | Heavy P vs NP coverage in the period, but NO mention of zizorobotics, pvsnp, or Ramadan found |
| Computational Complexity blog (Lance Fortnow / Bill Gasarch) | site-scoped searches; Nov 2026 "VP ≠ VNP" post and archive reviewed | No mention of the claim |
| News / explainer coverage of the Nov–Dec 2026 P=NP rumour wave (Codanics, top5apps.ai, Byte Sized Cryptology, Medium, YouTube, candiddragon.com, i10x.ai, Substack) | General searches for the claim | These cover the OpenAI/Anthropic ETH and VP≠VNP results, pequalnp.com, and anonymous rumours — NONE mention zizorobotics or pvsnp |
| Zenodo | site:zenodo.org searches for the UAC manuscript title | Record not located (only unrelated P = NP manuscripts) |

## Near-misses (different claims, NOT this one — recorded to prevent confusion)

- **comphomology/pvsnp-formal** — an Oct 2025 arXiv claim ("A Homological Proof of P != NP") discussed on Hacker News (item 45677397); commenters (incl. John Carlos Baez) called it "a bunch of baloney". Different author, different repo, opposite claim direction (P != NP).
- **FibonacciAi/pnp-lean** — a separate GitHub Lean P = NP claim (polynomial certificates for 3-SAT). GitHub = other lane; noted only because it surfaced in searches.
- **Ziad Ramadan / pvsnp-lean** (the subject of Hit #1) is the same author/handle as pvsnp but an earlier, different repo and framing (1-in-3 SAT, ~10.3k lines) than the 5 Dec pvsnp repo (3-colourability GF(3) closure, ~23k lines).

## Method gaps (honest)

- browser.open failed on every attempt in this session (tool-level "query network grant" error), so no full-page fetches were completed; all quoted material comes from search-index excerpts, cross-checked across multiple queries for consistency. The direct Hacker News Algolia API query (hn.algolia.com/api/v1/search?query=pvsnp) is the one check that remains unexecuted for this reason; HN was instead covered via web search, which indexes HN content.
- Search queries used included: "pvsnp", "zizorobotics", "pvsnp-lean", "zizorobotics P=NP", "quartic bridge SAT" (no relevant hits — only unrelated SAT-prep/physics content), "Unified Algebraic Contraction", "Ziad Ramadan P = NP", plus site-scoped queries for news.ycombinator.com, reddit.com, mathoverflow.net, math/cs StackExchange, leanprover.zulipchat.com, scottaaronson.blog, blog.computationalcomplexity.org, zenodo.org.
