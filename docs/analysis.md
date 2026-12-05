# Analysis: how the three repositories were built

A read-only study of `forgeron-sh/codebase`, `forgeron-sh/minifactory` and `forgeron-sh/stackforge`, made on 2026-12-05 to design Nanofactory. Figures come from the files and git history of each repository on that date; the clones were shallow, so git cadence covers only the visible history (Codebase from 2026-11-26, Stackforge from 2026-11-12). Minutes come from each `work/flow-log.md` and are session time declared by the orchestrator, not measurements.

> **Correction, 2026-12-05 (DEC-0005, proposed).** The Minifactory part of this study was made on a local copy 1 741 commits behind `main`. On `main` (commit a53bcde4): 107 decisions (97 accepted, 10 superseded) and 219 missions; lanes were carried by Minifactory DEC-0029 and removed by DEC-0085; the notebook is sorted (60 of 322 notes open); 37.1 % of non-merge commits touch only `work/` (decisions and missions included); the flow log stops at MIS-0122 and statuses drift after it. "Bench" (DEC-0075) and the chain Initiative > Pitch > Delivery > Mission > Ticket (DEC-0063) are accepted concepts of the model. The Codebase and Stackforge parts were made on up-to-date copies.

Legend: **fact** is sourced, **deduction** is reasoned from facts.

## 1. The three methods

| | Codebase | Minifactory | Stackforge |
| --- | --- | --- | --- |
| Artefacts | `work/`: 74 decisions, 16 initiatives, 74 missions, `runs/`, `notebook/`, `flow-log.md` | `work/`: 10 decisions, 10 missions (one folder each), `notebook/`, `flow-log.md` | `docs/DECISIONS.md` (166 entries), roadmap in `docs/reframing.md`, `docs/handoff/`, `docs/spikes/` |
| Roles | coder, then a fresh reviewer | author, coder, reviewer, fixer | one person, agents per slice |
| Gate | CI (since DEC-0065) | CI + reviewer | `bun run check`, same in hook and CI |
| Review | lanes `light`/`full` (DEC-0052), replaced on 2026-12-05 by one review and one fix round (DEC-0065) | lanes in `FLOW.md`, no decision behind them | required by `CONTRIBUTING.md`, never applied (0 reviews on the PRs sampled) |

Stackforge's declared GitHub model (issues, Feature projects, Task slices, AFK/HITL labels) was merged on 2026-11-21 and never used: 0 issues, 0 milestones, none of its labels created (fact, `gh api`).

## 2. What worked

- **Throughput.** Codebase: 70 of 74 missions `done` and 7 initiatives `done` within about two weeks of the design study (fact, front matter). Minifactory: 10 missions in about 24 hours of clock time (fact, git).
- **Independent review on risky surfaces.** It found defects the author's tests missed: a path escaping the home (Codebase MIS-0021), credentials printed by `doctor` (MIS-0023), a token printed through `GITHUB_API_URL` (MIS-0040), data loss in the cache (MIS-0055), a git option injection (Minifactory MIS-0003), a bypassable gate (NB-0014) (fact, `flow-log.md`, reviews).
- **Light review where risk was low.** Codebase lane `light`: 27 missions, 6 with a blocking finding, 7 in total; lane `full`: 18 missions, 13 with a blocking finding, 42 in total (fact, `flow-log.md`).
- **The contract as the unit of work, and its lint.** Ten lines of 61 in Codebase's `flow-log.md` blame a defect of the contract or the orchestrator; the checklist of `work/prompts/contract.md` was written from that count (fact).
- **Tests first by commit convention** ("tests for…", then the code), visible throughout Minifactory's log (fact).
- **The flow log as telemetry.** It is what justified DEC-0065 (fact).
- **Stackforge's decision log**, append-only, with what was set aside and where it applies; 37 commit subjects cite a `D-nnn` (fact).
- **One check, identical locally and in CI**, with documentation-only pushes exempted (Stackforge, fact).
- **AFK/HITL modes** and a closed list of "stop and ask" cases (Stackforge, `CLAUDE.md`).

## 3. What cost time

- **Review loops on hostile surfaces.** Codebase MIS-0055: 5 reviews, 4 fix rounds, about 50 min of code for 48 min of fixes and 75 min of reviews; MIS-0054: 4 and 4; MIS-0020: 4 reviews, 5 coder rounds. The round limit was exceeded "by owner delegation" three times. Fixes opened new defects (MIS-0054 review 2, MIS-0050 review 2) (fact). Minifactory MIS-0005: 270 min, 4 reviews, closed by a human decision (NB-0021) (fact).
- **Contract defects**: a path missing from `touches`, a command that does not exist, a check impossible before merge (Codebase, 10 of 61 lines, fact). Treating `touches` as a prohibition added round trips (MIS-0046, fact).
- **Infrastructure**: full disks, killed sessions, rate limits, identifier collisions between parallel threads (12 lines, fact).
- **Bookkeeping**: 30.5 % of Codebase commits and 25 % of Minifactory's touch only `work/` (fact, git).
- **Notebooks never sorted**: 97 of 103 notes open in Codebase, 52 of 54 in Minifactory (fact).
- **Three tracking systems in a month** in Stackforge: external `FOR-nnn` tickets, then roadmap ids, then the unused GitHub model (fact).
- **Scope drift**: Codebase built a local and a remote cache before the fleet (INI-0009 still `planned`), against `design/12-roadmap.md` §1; 12 of 74 missions are leftovers or hardening (fact). Deduction: this cost more than the process, and a lighter process does not prevent it.

## 4. Corrections to the starting assumptions

1. Lanes did not cause the rabbit holes: they were added to lighten the flow after Minifactory MIS-0005 (fact). They are gone anyway (Codebase DEC-0065).
2. Strict reviews mostly found real defects; the cost came from open-ended attacks on hostile surfaces, patched one hole at a time (fact, deduction).
3. Since DEC-0065, 16 reviews, all `valid`, 2 to 13 minutes (fact). The data cannot tell better code from laxer review (deduction).
4. "Bench" and "initiative" are not concepts of the Minifactory model (`EntityKind`: Mission, Milestone, Fix, Decision, Drive). Initiatives exist only as files in Codebase (fact).

## 5. What Nanofactory takes from this

| Finding | Nanofactory |
| --- | --- |
| Light review held on low-risk work | one agent by default, CI and a checklist |
| Review found real defects on risky surfaces | a targeted review on a closed list of triggers, one pass, one fix round, then a human |
| Contract defects were the first cause of blocking | contract lint before `ready` |
| `touches` as prohibition cost round trips | `touches` indicative, deviations named in the report |
| Bookkeeping was a quarter of commits | tracking travels in the mission's pull request |
| Notebooks were never sorted | one inbox, sorted at each initiative's end |
| Scope drift | each mission must serve the active initiative |
| Identifier collisions | numbers assigned by the person who starts parallel sessions |
| The flow log justified changes | `log.md`, read every ten missions |
| Future import into Minifactory | same ids, fields and states for decisions and missions |
