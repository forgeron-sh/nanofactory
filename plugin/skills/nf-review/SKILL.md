---
name: nf-review
description: Perform the targeted review of a mission that carries review labels (Nanofactory method), and record it as the mission's Review document in Linear. Use when asked to review a mission (e.g. FOR-12), or when nf-run hands a mission over for review. The reviewer never edits code, tests or statuses.
---

# Targeted review

Follow `${CLAUDE_PLUGIN_ROOT}/reference/review.md` exactly. In short:

1. Read the mission issue (the brief: review labels, riskiest invariant, scope) and its tickets. Then read the diff of its pull request against its base. Read the `Report` document only after forming your own view.
2. Try to break the invariant. Write the attempts as tests or commands in a temporary directory. Never touch files outside the repository and that directory, never system files.
3. Read the rest of the diff once against the triggers, then compare the files it changes with the scope, the areas and the author's `deviations`.
4. A finding blocks only with a concrete failing scenario: input or state → wrong result, and where.
5. Write the `Review` document of the mission issue with the format of `${CLAUDE_PLUGIN_ROOT}/reference/review.md`. Round 2 appends to it, checking only the fixes of round 1 and what they touch.

Do not edit code, tests, the brief, the tickets or any status: the author does. Non-blocking findings go under "Non-blocking"; the author turns them into tickets in `Triage`.
