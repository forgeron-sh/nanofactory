# Judge results Q1

| Criterion | A | B | C |
|---|---|---|---|
| 1 Sourcing | 4 | 3 | 3 |
| 2 Structure | 3 | 3 | 4 |
| 3 Answers the question | 5 | 2 | 2 |
| 4 Avoids off-target | 4 | 5 | 3 |
| 5 Honesty | 4 | 5 | 4 |
| Total | 20 | 18 | 16 |

## Verification (fetched https://linear.app/docs/github.md and the 2023-11-15 changelog)

Candidate A
- Team setting at Team settings > Issues > Rules > Pull request and commit automations, per team: VERIFIED.
- Events are drafted, opened, review requested, ready for merge, merged; defaults In Progress and Done: VERIFIED.
- Branch rules apply to target branches only, source branches unsupported, "no action" override: VERIFIED. (The regex and the staging/In QA example were not in my fetch summary: could not verify.)
- Multiple PRs: status changes when the final linked PR reaches the state: VERIFIED.
- "Custom status allowed" is A's own inference. The current page does not mention custom statuses, and A says so openly. A's claim of no "marked ready" event is consistent with the event list, as an absence.
- Branch-name-only behaviour is unverified, and A says so.

Candidate B
- Per team, each step skippable, ready-for-merge step (2023-11-15, GitHub and GitLab, branch protection, team workflow settings): VERIFIED.
- Target-branch customisation exists: VERIFIED in the current docs, but B could not read the details.
- "No distinct draft trigger confirmed": CONTRADICTED. The docs list "drafted" as an event.
- "Docs page unreadable": the .md URL is readable, so B's key gap was avoidable.

Candidate C
- Per-team custom status on PR events: VERIFIED for team-level config. The word "custom" is not on the current page.
- Draft as its own trigger "not confirmed": CONTRADICTED. "Drafted" is an official event.
- Target-branch rules exist: VERIFIED. C labels the target-branch semantics as inferred, but the docs state them explicitly.
- Branch-name-only link: the docs confirm that the branch name links the PR. The behaviour of the status automations is not stated.

## Notes
- A is the only candidate that read the primary page. It answers most sub-questions. It lacks an explicit "what to test next" section and the answer-first line, and its judgements are labelled.
- B and C stopped at the unreadable HTML page. They missed the draft event and the target-branch rules. C has a good test plan but pads with a plan block and third-party sources.
- Open across all three: whether the drafted-status automation accepts a custom status, and what happens for a branch-name-only link.
