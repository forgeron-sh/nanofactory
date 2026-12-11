# Telemetry

## Telemetry: the end of the Done comment

The **Done** comment of a ticket ends with labelled facts a program can read (`templates/comments.md`), so that an orchestrator decides without reading prose and planning can count:

```text
Not verified: Windows paths. New tickets: FOR-31.
Updates: Product, row `config includes` finished (~). Proof owed: config includes.
Time: 42 of 60 min. Cause: none.
```

The `Time` and `Cause` line is always there; every other fact is written only when it has something to say, and a missing one means none.

| Fact | Holds |
| --- | --- |
| `Not verified` | what was not checked |
| `Outside the scope` | the changed files outside the areas, with why, and the tests changed after their commit |
| `New tickets` | the identifiers of the tickets created while working it |
| `Deliverables` | the documents produced, each `title (drive)` |
| `Updates` | the entries of the ticket's delta to `Product` or `Architecture`, owed until `nf-land` applies them after the merge (`delta.md`, The delta), and `Proof owed: <feature>` when a feature was finished or changed |
| `Time` | agent time, all sessions together, against the budget, and the number of sessions when there was more than one; over the budget, the ticket was handed over before it closed |
| `Late finds` | on a landing ticket only: each failure of the heavy tier, with the gate, the ticket that introduced it and the tickets merged after it on the same files; `none` when the heavy tier passed at once (`landing.md`, Two tiers of checks) |
| `Cause` | what cost time: `contract`, `infra`, `scope`, `review-loop` (a second round of review counts in `Time` with this cause), `none` |

- With a review, the comment also names the verdict (`Review: valid (fs)`).
- When a delivery lands, `nf-land` reads these lines for every ticket of the delivery; if a cause repeats, it proposes a decision to change the method.

### Planned and measured points

- A work ticket has two figures. Its planned points are the Estimate field, set by planning before the ticket is worked (`ticket.md`, Planned points).
- Its measured points are the **Points** comment that `nf-session` posts (The points comment).
- No figure comes from the agent. A report is never an evaluation of the agent or of the ticket: it moves no status, and no gate reads it; people and the wrap-up read it.

## The session report

Every agent session ends with a report, made by `nf-session` as the last step of `nf-run`, `nf-review` and `nf-plan`: a **Session** comment on the ticket, and one row in the day's document `Sessions · YYYY-MM-DD` in the drive of the team's `Sessions` system project (`records.md`, System projects).

- The script `scripts/session-facts` measures every figure, from the session's transcript and from GitHub: model served and requested, start, end, model calls, tokens, tool calls, errors, retries, refusals, compactions, and the pull request's outcome, commits with a failed CI, tests before code, files outside the areas, template headings.
- The agent runs the script, copies its output unchanged, and writes only the text after `Brief:`, two or three lines of plain text saying what the session did and what it left. It never states a time, a count, a cost or a quality. Why: a figure from the agent is an opinion on its own work that no one can check.
- A figure the script cannot establish reads `unknown`; the agent never replaces it.
- A signal that does not apply reads `n/a` and is not counted as unknown: the compactions of a sub-agent session (its transcript holds no `system` record), and "tests before code" when the pull request changes no code, only text such as Markdown, templates (`.html`) or data files.

### The comment

- `scripts/session-facts --format comment` makes it. Its first line is `**Session**`, alone in bold, written by the agent; under it are the script's lines, unchanged, in this order: `Session:` (role, ticket, round), `Model:`, `Time:` (start and end, duration, active time with its idle cap, budget), `Activity:`, `Tokens:`, `Friction:`, `Outcome:`, `CI:`, `Checks:`, `Fingerprint:`, `Brief:`.
- The active time is the sum of the intervals between consecutive timestamped records of the transcript that are at most the idle cap (300 s unless `--idle-cap` says otherwise); a longer interval is a wait and counts zero. The duration is the whole span from the first record to the last.
- The `Fingerprint` is 12 hex digits of the SHA-256 of the report's lines; it is in the comment and in the row, so that one is found from the other and a report altered afterwards is seen.
- A session whose transcript cannot be found posts the same shape, with `unknown` on every measured line and `Fingerprint: unknown`.
- At most one **Session** comment per ticket, role and round.

### The row

- The document `Sessions · YYYY-MM-DD` is named by the day the session started, in UTC. The first session of the day creates it from `templates/sessions.md`, and the `Sessions` project if it is missing.
- It has the single table of `templates/sessions.md`, with the columns `Start`, `Role`, `Ticket`, `Model`, `Duration`, `Active`, `Calls`, `Generated`, `Cache`, `Errors`, `Refusals`, `Compactions`, `Red CI`, `Unknown`, `Fingerprint`: one row per session, as `session-facts --format row` prints it.
- A row is only ever appended, with a `save_document` `patch` that adds the line after the last row (or after the separator), then read back. Never rewrite the table: sessions run in parallel, and a rewrite loses another's row.
- The row's `Fingerprint` is the comment's. A session with `Fingerprint: unknown` has no row.

## The points comment

- `scripts/ticket-points` makes it. Its first line is `**Points**`, alone in bold, written by the agent; under it is the script's one line, unchanged: `Points: planned P, measured M, formula vN, effort E min (T active, R rounds, C red CI, X errors, N sessions)`. The agent writes no other text and computes no figure.
- `nf-session` posts it after the row, when its session closed the ticket and the ticket is `Landing` or `Done`.
- The script reads the rows of the ticket's coder and reviewer sessions in the `Sessions` documents (planner rows are not the ticket's work), the review rounds held, the first included, from the `Round` of the ticket's `Review` document (1 when there is none), the newest version of the `Calibration` document (`records.md`, System projects), and the ticket's Estimate for `planned`.
- At most one **Points** comment per ticket.
- A session that closes a ticket after a review reports last: the reviewer's session ends first, so that its row is among those the points are computed from.
- A row of the ticket whose `Active` is `unknown` gives no **Points** comment: the script exits 2 and prints no points, and the Brief of the **Session** comment says why.
- A ticket planned afterwards (the backfill) is not covered here.
