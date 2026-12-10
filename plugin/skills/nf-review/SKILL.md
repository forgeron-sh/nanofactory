---
name: nf-review
description: Perform the targeted review of a ticket that carries review labels (Nanofactory method), and record it as the ticket's Review document in Linear. Use when asked to review a ticket (e.g. FOR-12), or when nf-run hands a ticket over for review. The reviewer never edits code, tests or statuses.
---

# Targeted review

Follow `${CLAUDE_PLUGIN_ROOT}/reference/review.md` exactly. In short:

1. Read the ticket (review labels, riskiest invariant, acceptance, scope). Then read the diff of its pull request against its base. Read the ticket's comments only after forming your own view.
2. Try to break the invariant. Write the attempts as tests or commands in a temporary directory. Never touch files outside the repository and that directory, never system files.
3. Read the rest of the diff once against the triggers, then compare the files it changes with the scope, the areas and the changes outside the scope the author named.
4. A finding blocks only with a concrete failing scenario: input or state → wrong result, and where. A defect in the ticket's own work blocks as `${CLAUDE_PLUGIN_ROOT}/reference/review.md` (What blocks) says, and names what the second round must show.
5. Write the `Review` document of the ticket with the format of `${CLAUDE_PLUGIN_ROOT}/reference/review.md`. Round 2 appends to it, checking only the fixes of round 1 and what they touch.

Last step, after the `Review` document is written: run `nf-session` (role `reviewer`, the ticket, its pull request, the `Areas`, round 1 or 2). It posts the **Session** comment on the ticket and appends the row; it is the only thing you write besides the `Review`.

Do not edit code, tests, the ticket or any status: the author does. Non-blocking findings go under "Non-blocking"; the author files them as `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` section 3 (Findings) says.
