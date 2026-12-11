---
name: nf-review
description: Perform the targeted review of a ticket that carries review labels (Nanofactory method), and record it as the ticket's Review document in Linear. Use when asked to review a ticket (e.g. FOR-12), or when nf-run hands a ticket over for review. The reviewer never edits code, tests or statuses.
---

# Targeted review

Reviews one ticket's pull request against its riskiest invariant, and writes its `Review` document.

Inputs: the ticket, its pull request, and the round (1, or 2 for a second round). The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

Follow `${CLAUDE_PLUGIN_ROOT}/reference/reviewer.md` exactly: it is the only file of the reference this skill reads, and it reads no core. Each step below names the sections of `reviewer.md` it reads, at that step; a name in parentheses inside a step says where its rule is written, and is not a reading instruction.

1. Read `reviewer.md`, Who and How. Read the ticket, then the diff of its pull request against its base, then its comments (Who). Output: the invariant to attack (How, 1).
2. Reads nothing new. Attack the invariant and its other paths (How, 2 and 3). Output: the attempts and their results.
3. Reads nothing new. Map the acceptance to its tests, read the history, and run each test that guards a fix on the code before it (How, 4 to 6).
4. Reads nothing new. Read the rest of the diff against the triggers, and compare its files with the scope (How, 7 and 8).
5. Read `reviewer.md`, What blocks. Verify each blocking finding again and name its class (How, 9; What blocks). Output: the blocking and non-blocking findings.
6. Read `reviewer.md`, Rounds and The `Review` document, to its end. Write the ticket's `Review` document in that format, verdict first; a second round appends to it (Rounds).
7. **Last step**: run `nf-session` (role `reviewer`, the ticket, its pull request, the `Areas`, the round).

Besides the `nf-session` report, the `Review` document is all you write (Who). Non-blocking findings go under "Non-blocking"; the author files them (`work.md`, Findings).
