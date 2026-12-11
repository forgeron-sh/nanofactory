# The targeted review

Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`.

A targeted review exists because, in the repositories this method comes from, an independent reviewer found defects that the author's own tests did not: a path that escaped its directory, a token printed in a diagnostic, a wrong cache key, files deleted before a cache miss. It also exists in a narrow form because open-ended adversarial reviews, without a stopping rule, cost more session time than the code itself.

## When

Only when the ticket carries at least one review label (`review:fs`, `review:secrets`, `review:input`, `review:concurrency`, `review:contract`, `review:data`, `review:merge`; see `METHOD.md` section 7). The agent that works the ticket may add a trigger it discovers, with a **Progress** comment that says why; it may not remove one.

## Who

A fresh session or a sub-agent that did not write the code. It gets the ticket's description and the diff of the pull request. It may read the ticket's comments afterwards, to compare, but it starts from the code.

The reviewer never edits code, tests, the ticket or its status. It writes one document, `Review`, attached to the ticket (a second round appends to it).

## How

1. Read the riskiest invariant the ticket names. If there is none, write one from the triggers before starting.
2. Try to break it. Write the attempts as tests or commands, in a temporary directory. **Never touch files outside the repository and the temporary directory**, and never system files.
3. Then read the rest of the diff once against the triggers.
4. Compare the files the diff changes with the ticket's `Scope` and `Areas`, and with the changes outside the scope the author named: a change outside the scope that is large or not justified is a finding (blocking only if it breaks the invariant or a trigger; otherwise non-blocking, for the owner to weigh).
5. Write the verdict.

## What blocks

A finding blocks only with a test that fails on the reviewed commit: an input or a state, and the wrong result it produces. A missing test, a style point, or a better design is not blocking: it goes under "Non-blocking".

A defect in the ticket's own work (`METHOD.md` section 3, Findings) is blocking when its fix fits in the ticket's remaining budget. When it does not fit, it is still blocking if it breaks the riskiest invariant; otherwise it goes under "Non-blocking" and becomes a ticket. Each blocking finding says what the second round must show. A non-blocking finding is filed by the author as `METHOD.md` section 3, Findings, says, if it is worth keeping.

Do not flag: formatting the check already enforces, naming preferences, alternative designs that are not wrong, and anything outside the diff that the ticket did not make worse.

## Rounds

- Verdict `valid`: the ticket goes on to close.
- Verdict `not_valid`: the ticket goes back to the author for a second round on the same branch: it fixes the blocking findings, once, and the reviewer checks only those fixes, against what each finding says the round must show, and what they touch. The second round counts in the ticket's `Time`, with the `Cause` `review-loop`.
- Still `not_valid` after that round: the ticket becomes `Problem`, with a **Handed over** comment, and a human decides (fix again, accept as is with a note, split, or abandon).

## The `Review` document

````markdown
## Invariant attacked
One sentence.

## Attempts
What was tried, and the result of each.

## Scope
Within the scope, or what goes beyond it and whether it is justified.

## Blocking
B1. Scenario: input or state → wrong result. Where. The failing test. What the second round must show.

## Non-blocking
- One line each.

## Details

- Ticket: FOR-n
- Verdict: valid (valid or not valid)
- Triggers: fs
- Round: 1
- Commit: the reviewed commit
````
