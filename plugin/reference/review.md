# The targeted review

Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`.

A targeted review exists because, in the repositories this method comes from, an independent reviewer found defects that the author's own tests did not: a path that escaped its directory, a token printed in a diagnostic, a wrong cache key, files deleted before a cache miss. It also exists in a narrow form because open-ended adversarial reviews, without a stopping rule, cost more session time than the code itself.

## When

Only when the mission carries at least one review label (`review:fs`, `review:secrets`, `review:input`, `review:concurrency`, `review:contract`, `review:data`; see `METHOD.md` section 7). The agent that runs the mission may add a trigger it discovers, with a `[step]` comment that says why; it may not remove one.

## Who

A fresh session or a sub-agent that did not write the code. It gets the brief (the mission issue's description), its tickets, and the diff of the pull request. It may read the `Report` document afterwards, to compare, but it starts from the code.

The reviewer never edits code, tests, the brief, the tickets or the mission's status. It writes one document, `Review`, attached to the mission issue (a second round appends to it).

## How

1. Read the riskiest invariant the brief names. If there is none, write one from the triggers before starting.
2. Try to break it. Write the attempts as tests or commands, in a temporary directory. **Never touch files outside the repository and the temporary directory**, and never system files.
3. Then read the rest of the diff once against the triggers.
4. Compare the files the diff changes with the mission's `scope` and `areas`, and with the `deviations` the author gave: a change outside the scope that is large or not justified is a finding (blocking only if it breaks the invariant or a trigger; otherwise non-blocking, for the owner to weigh).
5. Write the verdict.

## What blocks

A finding blocks only with a test that fails on the reviewed commit: an input or a state, and the wrong result it produces. A missing test, a style point, or a better design is not blocking: it goes under "Non-blocking", and the author turns it into a ticket in `Triage` if it is worth keeping.

Do not flag: formatting the check already enforces, naming preferences, alternative designs that are not wrong, and anything outside the diff that the mission did not make worse.

## Rounds

- Verdict `valid`: the mission goes on to close.
- Verdict `not_valid`: the author fixes the blocking findings, once, and the reviewer checks only those fixes and what they touch.
- Still `not_valid` after that round: the mission becomes `Problem`, with a `[handover]` comment, and a human decides (fix again, accept as is with a note, split, or abandon).

## The `Review` document

````markdown
```toml nanofactory
mission = "FOR-n"
verdict = "valid"            # valid | not_valid
triggers = ["fs"]
round = 1
commit = ""                  # the reviewed commit
```

## Invariant attacked
One sentence.

## Attempts
What was tried, and the result of each.

## Scope
Within the scope, or what goes beyond it and whether it is justified.

## Blocking
B1. Scenario: input or state → wrong result. Where. The failing test.

## Non-blocking
- One line each.
````
