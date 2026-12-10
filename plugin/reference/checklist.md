# Checklists

Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`.

## A. Before a ticket is `Todo`

Most blocked work in the repositories this method comes from was blocked by a defect of the contract, not of the code. Check each line; fix the ticket before it is worked.

- [ ] Its title states what will be true, in a short sentence, with no "and" and no colon followed by a list (`writing.md` section 1).
- [ ] It says what is wrong or wanted so that someone else could tell whether it is done, and how it serves the delivery.
- [ ] It is one concern: no reviewer could accept one part of its pull request and refuse another (the split test, `writing.md` section 2), and it is not smaller than what a reviewer can judge alone.
- [ ] It holds no open question: each one is a `Question` ticket that *blocks* it, or a decision.
- [ ] It says what and why, not a step-by-step plan.
- [ ] It is in the team's active delivery, the `Foundation` or `Feature` project `In Progress`.
- [ ] Its acceptance has one to six checks, each passing or failing, and every check is a command or an observation that exists today in this repository (no command to be invented, no check that only works after the merge).
- [ ] It fits in one pull request that a person reads in a few minutes; otherwise it is split into sub-issues, and those are the tickets made ready.
- [ ] `Budget` is set, in minutes (60 by default), and fits the work; more than two hours means two tickets.
- [ ] `Scope` says, in words, the part of the code the ticket may change; `Areas` locate it, including the lockfile, golden files, schemas and documentation the change makes false.
- [ ] Out of scope is written when a reasonable agent might do more than asked.
- [ ] Every issue in `Decisions` is a `Done` decision. None is `In Review`, `Canceled` or `Duplicate`.
- [ ] The tickets it is *blocked by* are `Done`, or will be before it starts.
- [ ] Its review labels name the triggers that apply (`METHOD.md` section 7), or there are none; with one, the riskiest invariant is written in one sentence.
- [ ] `Mode` is `afk`, or `hitl` with the decision a person must take named.
- [ ] The `## Details` list is the last section and gives at least `Budget` (in minutes) and `Scope`.

## B. Before a ticket is `Done`

- [ ] Every acceptance check holds, and the **Done** comment says how each passed.
- [ ] Tests came before the code where there is behaviour; a test changed after its commit is named in the **Done** comment.
- [ ] The repository's check, the one its `AGENTS.md` names, passes locally.
- [ ] No secret, no real personal data, in code, fixtures, logs, comments or documents.
- [ ] Every change outside the scope is named with why in the **Done** comment.
- [ ] Documentation that the change makes false is updated in the same pull request.
- [ ] Non-blocking findings are tickets in `Triage`, *related to* this one.
- [ ] The targeted review, if any, is `valid`, or a human accepted the remaining findings.
- [ ] Every deliverable is a document in the drive it belongs to, with its title prefix, and is cited in the **Done** comment; a file that is not text is in git and linked by commit.
- [ ] The comments follow `templates/comments.md`: **Started** (and a **Resumed** per later session), the **Progress** that matter, and **Done** with its checks and its telemetry.
- [ ] The work wrote no record of planning: no project, initiative, pitch, `Product` or `Architecture`, and edited no project or team document it did not create.
- [ ] `nf-audit` on this ticket prints nothing.
- [ ] The pull request names the ticket's identifier, and says what was verified and what was not.

## C. Before a spike is `Todo`

- [ ] It asks one question, in one sentence, and says the hypothesis it tests.
- [ ] Its baseline is named: the status quo or an alternative, so that "change nothing" can be the answer.
- [ ] Every criterion is a gate that passes or fails, or a measure with a metric and a threshold, and says how it is measured.
- [ ] The protocol says what is built, on which data, how many runs, on which machine.
- [ ] `Type` is `feasibility`, `measure` or `concept`, and `Budget` is set in minutes.
- [ ] It belongs to a delivery of the team, usually a `Study`, and is *related to* what it feeds.
- [ ] In `hitl` mode, the owner approved the criteria in a comment.
- [ ] No other spike, bench or `Research:` document already answers the question.
