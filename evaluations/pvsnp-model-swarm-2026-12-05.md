# PVSNP model swarm — multi-model consultation on the P = NP claim

Run: night of 5–6 Dec 2026 (IST), under the owner's order "USE ALL OF OUR AI".
Lane result: **ZERO model answers obtained.** Every connected AI provider failed —
four on transport (the runtime egress proxy is down), one on provider-side credit.
No answers are invented below; each provider's attempts are logged exactly.
The consultation should be re-run when the runtime egress proxy recovers.

## The question sent (verbatim, to every provider)

> A claimed proof of P=NP rests on this: a GF(3) polynomial-closure procedure at FIXED degree 4 decides 3-colourability in polynomial time. The formalised (Lean) results actually proven are: (i) soundness of the refuter; (ii) polynomial cost of computing the closure; (iii) completeness only at degree 3+k, where k is a Hajós fold depth and NO bound on k in terms of n is proven (monomial space at degree d is ~n^d); (iv) fixed-degree-4 completeness only for graphs needing at most one costly Hajós merge. Questions: (1) Do (i)-(iv) imply P=NP? (2) What is the exact missing statement? (3) Do known proof-complexity results (Nullstellensatz / polynomial-calculus degree lower bounds for graph colouring) already refute fixed-degree completeness for some graph families — which families and what degree do they force? (4) Your verdict on the claim, with your confidence and the single strongest reason.
>
> (Plus an instruction to answer all four questions directly and technically, naming theorems, papers and graph families.)

## Route diagnostics (measured this run)

| Route | Probe | Result |
|---|---|---|
| Runtime egress proxy (`hatch-egress-proxy:3128`, default env) | `curl https://example.com` | **000, timed out at 20s — DOWN** |
| HTTP→SOCKS bridge `127.0.0.1:18099` → Vultr exit | `curl https://example.com` | 200 in 17.7s |
| Vultr SOCKS exit `127.0.0.1:10808` | `curl https://example.com` | 200 in 1.9s |

Why this decides everything: for Fireworks, OpenRouter, AMD TokenLab and Maritaca,
the API credential reaches a request only through the surrogate→real-key swap,
which happens **only** on the runtime egress proxy route (per each connector's
CONNECTOR.md). The working Vultr/bridge routes do not swap, so requests sent
that way would carry the surrogate and be rejected — they were not used for
those four providers. 50X AI is the exception (real key in a locked local
file), so it was also tried over the working bridge route.

## Per-provider attempts

### Fireworks — FAILED (transport + 403)
- Model attempted: `accounts/fireworks/models/glm-5p3` (strongest confirmed-deployed reasoning slug), fallback `accounts/fireworks/models/deepseek-v4p1-flash`.
- `models` proof: timed out at 90s, empty output.
- Chat attempts (5): urlopen/read timeouts ×3; **HTTP 403 Forbidden ×2** on the attempts that got through the proxy (helper captures no response body, so a proxy-side 403 cannot be distinguished from a provider-side 403; the credential was already documented as unverified in the Fireworks CONNECTOR.md because of this same outage).
- Long-timeout (600s) caller using the identical surrogate mechanism: `Remote end closed connection without response`.
- **No answer.**

### OpenRouter — FAILED (transport)
- Model attempted: `google/gemma-4-31b-it:free` (free tier only; account balance $0, 50 free-model requests/day on the key).
- `key` proof: timed out at 90s, empty output.
- Chat attempts (4, incl. a 600s-timeout caller): all transport — `RemoteDisconnected: Remote end closed connection without response` / `URLError: <urlopen error timed out>`.
- **No answer.** (The key itself was verified working on 12 Nov 2026 per the connector doc; this is the documented egress failure mode, not a key verdict.)

### 50X AI — FAILED (provider-side: no usable API credit)
- Model attempted: `deepseek-ai/DeepSeek-V4.1-Flash-1017`.
- Default route: `{"transport_error": "timed out"}` (models and chat).
- Via the working 18099 bridge (legitimate here — real key, no swap): reached the API in ~8s and returned **HTTP 402 `insufficient_credits`: "no prepaid credits left: top up at https://ai.50x.energy"**.
- This matches the previously recorded 50X issue (API returns 402 despite the reported $100 welcome credit). The task forbids topping up, so no further attempt was made.
- **No answer.**

### AMD TokenLab — FAILED (transport)
- Model attempted: `DeepSeek-V4.1-Flash`.
- `models` proof: timed out at 90s, empty output.
- Chat attempts (4, incl. a 600s-timeout caller): all transport — urllib traceback ending in `RemoteDisconnected` / `URLError: <urlopen error timed out>`.
- **No answer.** (The key was verified live on 13 Nov 2026; transport never got far enough tonight to test it. Its 30-day access window from 13 Nov ends ~13 Dec 2026 regardless.)

### Maritaca — FAILED (transport)
- Model attempted: `S5-free` (free tier; the paid S5/sabia models were not called, per the connector doc's rule against paid calls without the user's go-ahead).
- `models` proof: timed out at 90s, empty output.
- Chat attempts (4, incl. a 600s-timeout caller): all transport — killed at the 280s shell timeout once; `RemoteDisconnected` on the long-timeout caller; tracebacks otherwise.
- **No answer.**

## Synthesis

- **Models answered: 0 of 5 providers.** There is no model consensus, agreement or disagreement to synthesise, and none is fabricated here.
- **Consensus on (1) and (2): not obtainable this run.** The only completed analyses of the claim remain the desk's own: Lane A (Lean audit — soundness + polynomial cost proven, completeness only at degree 3+k with k unbounded, so the proven statements do not imply P = NP; the missing statement is exactly fixed-degree completeness with polynomial cost) and Lane B (static completeness break — the solver's UNDECIDED is a terminating verdict, so it is not a decision procedure).
- **Disagreement on (3): none recorded** — no model reached question (3).
- **Strongest single argument produced by any model: none** — no model produced an argument.
- **Re-run instructions:** repeat this exact consultation once the runtime egress proxy answers again (probe: `curl https://example.com` under the default env returns 200). Payloads used tonight are preserved in the run's scratch (`/tmp/p_*.json`, question at `/tmp/pvsnp_question.txt`); the long-timeout caller is `/tmp/swarm/longchat.py`. Fireworks' two 403s should be investigated first on the re-run (read the response body) to separate a proxy-side refusal from a provider-side one.
