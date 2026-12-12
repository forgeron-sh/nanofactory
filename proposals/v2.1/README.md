# NanoFactory V2.1 (proposal, not wired into plugin/)

Result of three autonomous improvement cycles on the V2 method. Nothing here is validated: the owner decides.
All data are Sonnet runs unless stated, small n, on the v2lab cases (4 author tasks, 10 frozen review cases). Token counts are subagent totals and include about 70k of fixed base context per session, so cost is driven by the number of sessions.

## Cycle log

| Cycle | Hypothesis | Result | Decision |
| --- | --- | --- | --- |
| 1 reviewer fix policy | A reviewer that fixes standard findings saves a round trip | Detection 8/8 in all arms (flag F, patch P, standard fix C, fix all D), 0 false block on 2 clean cases. Tokens per defect case with an independent round 2: F 224k, P 227k, C 170k, D 153k. D produced 1 regression in 14 fixes (caught only by the fresh round 2). C produced 0 in 13 and refused the race task twice (design choice). | Keep C. Drop P (dominated). Drop D (cheapest but unsafe). |
| 2 coder wording | Contract/TODO and proof lines improve the author | Strict hidden tests: raw one-liner 9/12, lean 9/12, V2 nf-run 9/12, same failures (one contested contacts test); tokens 79.9k/81.8k/82.7k. Haiku raw 8/12, V2 8/12. | No measurable gain from wording. Keep V2 nf-run for its process value (messages, Report line), do not expect quality from it. |
| 3 model choice | Cheaper models suffice for some roles | Coder (V2 method, 4 tasks x 3): Opus 12/12, Sonnet 9/12, Haiku 8/12. Haiku fails only the concurrency task (2/6). Reviewer (flag only, 10 cases): Haiku, Sonnet and Opus all 8/8 detection, 0 false block. | Cascade proposal below, to validate. |

Raw data: `data/` (log.csv, coder.csv, scripts, method arms). The French research notes with sources are in the project files, not in this repository (it is English only).

## Answers

1. Should the reviewer fix the code? Yes, only standard fixes (rule C below). Industry converges on flag by default, suggestion, autonomous commit opt-in with a separate agent, max 3 attempts. On the bench C saved about 25 to 32 percent of tokens versus a separate fix session, and its fixes passed an independent review.
2. Quality levers: wording of the coder method has no effect on this bench (ceiling); what changed outcomes was the model and the ticket quality (the contested contacts test is fixed by Opus only). Test-first happens spontaneously in every arm.
3. Model choice: choose the cheapest model whose paired result is within a margin of the best, with guardrails (security invariants, flaky pass^K) and escalation on failure.

## Proposed rule C (reviewer addendum)

See `data/methods/C.txt`, section "Addendum (arm C)". Bounds: one fix attempt per finding, never re-review your own fix (an independent delta review reads only the fix diff), a design choice goes back to the author, a second round at most, then a person.

## Proposed model routing (to validate)

- Reviewer: Haiku by default on small diffs, Sonnet when the diff touches a trust boundary or is large; same detection on this set at about 1/20 the price.
- Coder: Sonnet by default; Haiku for mechanical tickets with no concurrency or contested contract; Opus for tickets labelled concurrency or on retry after a blocking review.
- Score per (model, task type): `V * p_pass - cost_per_resolved - lambda * time - L * escalation_rate`; reconcile with the Factory Bench formula when published.

## Limits

n=1 to 3 per cell, 12 runs per author cell only detect large gaps; reviewer detection is saturated (needs harder cases); token counts are not billed cost; the contacts hidden test is contested; Haiku made stray calls to unrelated tools (tool hygiene to constrain).
