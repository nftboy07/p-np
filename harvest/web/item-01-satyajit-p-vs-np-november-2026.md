# Item 01 — Satyajit ("Nonce") long-form analysis of the zizorobotics claim (Nov 2026 wave)

- **Source:** ai.satyajit.si (personal blog of Satyajit; author signs as "Nonce")
- **URL:** https://ai.satyajit.si/articles/p-vs-np-november-2026
- **Title:** "P vs NP, November 2026: a claimed proof, an RSA rumour, and the lattice result behind CIRG"
- **Date:** Published 2026-11-30; article states its state of knowledge "as of 1 December 2026" (last updated ~2 Dec 2026 per search index)
- **Scope note:** This is the ONLY substantive off-GitHub/X analysis of the zizorobotics claim found anywhere in this harvest. IMPORTANT: it covers the author's EARLIER repo **zizorobotics/pvsnp-lean** (1-in-3 SAT / "Unified Algebraic Contraction" framing, counts as of 2026-11-30), not the newer zizorobotics/pvsnp repo (GF(3) degree-4 closure / 3-colourability, created ~5 Dec 2026). No coverage of the new pvsnp repo was found anywhere (see INDEX.md).

## What the article says about the claim

The article examines the P = NP claim posted by **Ziad Ramadan (with ChatGPT and Claude credited)**, whose announcement post it quotes (posted 09:12 UTC, ~30 Nov 2026, on X — X itself is another lane):

> "NEW UPDATES TO MY PROOF of P = NP. Another SAT-3 has reportedly just been verified, specifically the General 1-in-3 SAT which is proven NP Complete. All inputs are passed with lean, and the polynomial bound generalises across all arbitrary sizes. I believe polynomial worst-case runtime is solved for this family, which proves, again (carrying forward to earlier), that P = NP."
>
> "All findings and accompanying Lean code are publicly available: github.com/zizorobotics/p…"

The article identifies the code and manuscript:

> "The code is zizorobotics/pvsnp-lean (Lean 4.31.0, 24 files, about 10,300 lines of Lean), with a manuscript on Zenodo titled 'A Proposed Proof of P = NP via Unified Algebraic Contraction'."

## The article's verdict (debunk)

The author read the Lean source (did not build it) and concluded the claim does not hold:

> "The post says P equals NP, with one-in-three SAT verified in Lean. The code proves a correct solver that falls back to brute force, and fast runs on one easy family. The one-in-three theorem is not in it."

> "I read the Lean: every CNF is decided correctly because the solver falls back to exhaustive branching; the polynomial bounds cover one contrived family and the work counted before branching. The 1-in-3 theorem the README names is not in the repository. The manuscript itself says decision correctness 'does not establish unrestricted polynomial tractability'."

> "Universal decision correctness therefore does not establish unrestricted polynomial tractability."

Article's overall state-of-things line (1 Dec 2026):

> "nobody has proved P = NP and nobody has shown a break of RSA-2048."

## Method note (article's own)

> "I read the Lean code behind the P = NP claim, the git history of the MIT workshop page, the CIRG site, the primary posts on X with their timestamps, Scott Aaronson's and Lance Fortnow's blogs, and the papers behind the October refutation of the Exponential Time Hypothesis. I did not build any of the Lean projects; everything below about Lean is from reading the source."

## Harvest method note

Full-page fetch via browser.open failed in this session (tool-level "query network grant" error); all quotations above are from the search index's excerpts of the page, cross-confirmed across four independent search queries returning consistent text.
