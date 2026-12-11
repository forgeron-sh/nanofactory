# Telemetry

## Telemetry: the end of the Done comment

The **Done** comment of a ticket ends with labelled facts that a program can read (`templates/comments.md`), so that an orchestrator decides without reading prose and planning can count:

```text
Not verified: Windows paths. New tickets: FOR-31.
Updates: Product, row `config includes` finished (~). Proof owed: config includes.
Time: 42 of 60 min. Cause: none.
```

The last line is always there; the others only when they have something to say (a missing one means none).

- `Not verified`: what was not checked.
- `Outside the scope`: the changed files outside the areas, with why, and tests changed after their commit.
- `New tickets`: identifiers of the tickets created while working it.
- `Deliverables`: documents produced, each `title (drive)`.
- `Updates`: the entries of the ticket's delta to `Product` or `Architecture`, owed until `nf-land` applies them after the merge (section 3, The delta), and `Proof owed: <feature>` when a feature was finished or changed.
- `Time`: agent time, all sessions together, against the budget, and the number of sessions when there was more than one. Over the budget, the ticket did not close in this comment: it was handed over first.
- `Late finds`: only on a landing ticket: each failure of the heavy tier, with the gate, the ticket that introduced it and the tickets merged after it on the same files; `none` when the heavy tier passed at once (section 10, Two tiers of checks).
- `Cause`: what cost time: `contract`, `infra`, `scope`, `review-loop` (a second round of review counts in `Time` and has this cause), `none`.

With a review, the comment also names the verdict (`Review: valid (fs)`). When a delivery lands, `nf-land` reads these lines for every ticket of the delivery. If a cause repeats, it proposes a decision to change the method.

### The session report

Every agent session ends with a report, made by `nf-session` as the last step of `nf-run`, `nf-review` and `nf-plan`: a **Session** comment on the ticket and one row in the day's document `Sessions · YYYY-MM-DD`, in the drive of the team's **`Sessions`** system project (name `Sessions`, label `system`, no date, no issue; section 3, System projects). The comment is the full report of one session; the row is the same session in the table that a daily reads to show the state of the factory.

**Who writes what.** The figures (model served and requested, start, end, model calls, tokens, tool calls, errors, retries, refusals, compactions, and from GitHub the pull request's outcome, commits with a failed CI, tests before code, files outside the areas, template headings) are measured by the script `scripts/session-facts` from the session's transcript and from GitHub. The agent writes only the **Brief** line, two or three lines of plain text, and a signal the script cannot establish stays `unknown`. A signal that does not apply to the session reads `n/a` and is not counted as unknown: the compactions of a sub-agent session (its transcript holds no `system` record, so none could be read), and "tests before code" when the pull request changes no code, only text such as Markdown, templates (`.html`) or data files, so that there is no test to write first. The agent is the one party that cannot be trusted to measure itself: a figure from the agent would be an opinion about its own work that no one can check, and it would turn the report into a thing to optimise. So the agent runs the script, copies its output, and says what it did in words; it never states a time, a count, a cost or a quality. A **Fingerprint** (12 hex digits of the SHA-256 of the report's lines) is in the comment and in the row, so that one can be found from the other and a report altered after the fact is seen.

**One row, appended.** The row is appended to the day's document and never written by rewriting the table: sessions run in parallel, and a rewrite would lose the row of another. The document is created by the first session of the day, from `templates/sessions.md`, and so is the `Sessions` project, if missing. The formats are in `protocol.md` section 3, The session report.

### Planned and measured points

A work ticket has two figures, in two places (NF-75 point 15). Its **planned points** are the Estimate field, set by planning before the ticket is worked (section 3, Planned points). Its **measured points** are the **Points** comment, posted by `nf-session` when the session that closes the ticket ends, after its row: the one line of `scripts/ticket-points`, unchanged, computed from the Active, Errors and Red CI cells of the ticket's coder and reviewer rows, the review rounds held and the current version of `Calibration`. As for the session report, no figure comes from the agent. A ticket with a row whose `Active` is `unknown` gets no **Points** comment, and its **Session** comment says why. The formula, its version and the anchors are in `Calibration` (section 3, System projects); the format is in `protocol.md` section 3, The points comment.

A report is never an evaluation of the agent or of the ticket: it moves no status, and no gate reads it. It is read by people and by the wrap-up.

## The session report

The **Session** comment is made by `scripts/session-facts --format comment`. Its first line is the kind, `**Session**`, alone in bold, written by the agent; the lines under it are the script's, unchanged, in this order: `Session:` (role, ticket, round), `Model:`, `Time:` (start and end, duration, active time with its idle cap, budget), `Activity:`, `Tokens:`, `Friction:`, `Outcome:`, `CI:`, `Checks:`, `Fingerprint:` (12 hex digits), and `Brief:`. The agent writes only the text after `Brief:`, two or three lines. The active time is the sum of the intervals between consecutive timestamped records of the transcript that are at most the idle cap (300 s unless `--idle-cap` says otherwise); a longer interval is a wait and counts zero (NF-75 point 4), where the duration is the whole span from the first record to the last. A figure that the script could not establish reads `unknown`; the agent never replaces it. A session whose transcript cannot be found posts the same shape with `unknown` on every measured line and `Fingerprint: unknown`. At most one **Session** comment per ticket, role and round.

The **Sessions document** is titled `Sessions · YYYY-MM-DD` (the day of the session's start, UTC) and lives in the drive of the team's `Sessions` system project. It has the single table of `templates/sessions.md`, columns `Start`, `Role`, `Ticket`, `Model`, `Duration`, `Active`, `Calls`, `Generated`, `Cache`, `Errors`, `Refusals`, `Compactions`, `Red CI`, `Unknown`, `Fingerprint`, one row per session, as `session-facts --format row` prints it. Rows are only ever appended: a `save_document` with `patch` that adds the line after the last row (or the separator), never a rewrite of the table, and read back after. The row's `Fingerprint` is the comment's. A session with `Fingerprint: unknown` has no row.

## The points comment

The **Points** comment is made by `scripts/ticket-points`. Its first line is the kind, `**Points**`, alone in bold, written by the agent; under it is the script's one line, unchanged: `Points: planned P, measured M, formula vN, effort E min (T active, R rounds, C red CI, X errors, N sessions)`. The agent writes no other text and computes no figure. `nf-session` posts it, after the row, when its session closed the ticket and the ticket is `Done` (NF-75 point 6). The script reads: the rows of the ticket's coder and reviewer sessions in the `Sessions` documents (planner rows are not the ticket's work); the review rounds held, the first included, from the `Round` of the ticket's `Review` document (1 when there is none); the newest version of the `Calibration` document; and the ticket's Estimate for `planned`. At most one **Points** comment per ticket. A row of the ticket whose `Active` is `unknown` gives no **Points** comment: the script exits 2 and prints no points, and the **Session** comment's Brief says why. A ticket planned afterwards (the backfill) is not covered here.
