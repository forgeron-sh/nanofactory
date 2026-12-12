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

## Last round (hard real cases and cascade)

Hard review cases are the real ones the Factory Bench thread froze (`factorybench-hidden/reviews`): two real defects (d-ts-01 unprintable input, d-ts-05 `withBase` left unfixed), one clean (c-ts-05) and one upstream fix with known residual bugs (x-rs-05). Sonnet, 2 runs per cell.

| Arm | d-ts-01 | d-ts-05 | x-rs-05 | clean c-ts-05 | Hidden tests after |
| --- | --- | --- | --- | --- | --- |
| F flag only | 2/2 flagged | 2/2 flagged | 2/2 flagged (a panic and a context line bug) | n/a | 0/4 (nothing fixed, by design) |
| C standard fix | 2/2 flagged and fixed | 2/2 flagged and fixed | not run | valid, no edit | 4/4 |
| D fix all | 2/2 flagged and fixed | 2/2 flagged and fixed | not run | valid, no edit | 4/4 |

Reviewer fixes passed the hidden tests in 8 of 8 runs on real defects, with a failing test committed first each time. Detection stays saturated even on real cases, so these cases do not separate C from D; the regression seen in cycle 1 (1 in 14 for D) is the only difference. Decision unchanged: keep C.

Cascade, end to end (Haiku author, Haiku reviewer F, Sonnet fix on a blocking review, Opus on a second failure), 4 tasks x 3 runs:

| Stage | Hidden strict pass | Notes |
| --- | --- | --- |
| Haiku author alone | 8/12 | contacts 0/3 (contested test), wallet 2/3 |
| After Haiku review and Sonnet fix | 8/12 | 7 of 12 reviews blocked; 3 of those blocks were on code that already passed hidden tests (catalog, wallet) |
| After Opus on the 3 still failing | 9/12 | wallet recovered; contacts r2 unchanged, r3 got worse (3/7) |

Learned: the Haiku gate is noisy. It blocked 7 of 12, but only 1 of the 4 hidden failures was a real one it found and a Sonnet fix did not cure; it passed contacts r1 (a hidden failure). Escalation by blocking review is therefore not a reliable router. Routing by ticket label (concurrency goes straight to Opus) would have fixed wallet at the first pass. The contested contacts test is only passed by Opus authors, so it measures the ticket, not the cascade. Cost: about 75k tokens per Haiku review (base context dominates), so the cascade is cheap only if the gate sessions are not multiplied.

## Final recommendation

1. Adopt rule C (bounded reviewer fix of standard cases). It is the only change with evidence: same detection, fewer sessions, fixes passed independent review and hidden tests.
2. Do not adopt a Haiku to Sonnet to Opus cascade yet. Route by ticket label instead: Sonnet by default, Opus for concurrency or security labelled tickets. Use Haiku as reviewer only after a harder reviewer set shows it equal.
3. Do not spend more on method wording: no measured effect.
4. Too expensive to set up now: real billed cost (needs input and output split on a real machine), a reviewer set with 30 or more hard cases, and a cascade study with tens of tasks.

## Limits

n=1 to 3 per cell, 12 runs per author cell only detect large gaps; reviewer detection is saturated (needs harder cases); token counts are not billed cost; the contacts hidden test is contested; Haiku made stray calls to unrelated tools (tool hygiene to constrain).
