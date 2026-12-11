# Records

## Drives

The documents attached to a level are that level's **drive**: where its deliverables and notes live. Linear attaches a document to a team, an initiative, a project or an issue; documents are Markdown. A file that is not text (an image, an archive, a PDF, raw outputs) stays where it was made, or on the branch `spike/` or `bench/` that produced it, never merged; the document links to it by commit, not by branch. It never goes to the default branch.

| Drive | What goes there | Who writes |
| --- | --- | --- |
| **Team**: the repository as a whole | `Product`, `Architecture`, the `Research` index, the `Deliveries` index, lasting guides, and research born outside any delivery | planning, and `nf-land` for the deltas of work that has landed (`delta.md`, The delta) |
| **Initiative** | pitches, studies, measures, and the `Initiative summary` written when it is completed | planning |
| **Project**: the delivery | the delivery's deliverables (specs, release notes, guides), the `Research: ...` documents of its spikes and benches, and the `Delivery summary` written when it ends | planning; a ticket may **add** a deliverable, never edit a document it did not create |
| **System project** (`records.md`, System projects) | the factory's own records of that project: for `Wrap-ups`, its index and one document per wrap-up; for `Sessions`, one document per day; for `Planning`, the documents `Calibration` and `Allocation` | the skill that makes them (`nf-wrapup` for `Wrap-ups`, `nf-session` for `Sessions`; planning for `Planning`: `nf-plan`) |
| **Ticket** | `Review`, a deliverable proper to that ticket (an analysis, a diagnosis, a comparison), working notes | the agent that works the ticket; the reviewer for `Review` |

A document's title starts with what it is: `Deliverable: ...`, `Spec: ...`, `Note: ...`, `Research: ...`, `Pitch: ...`; `Product`, `Architecture`, `Research` (the team's index of research), `Deliveries` (the team's index of what was delivered), `Wrap-ups` (the index of the `Wrap-ups` system project), `Calibration` and `Allocation` (the two documents of the `Planning` system project), `Review`, `Frame`, `Rounds`, `Delivery summary` and `Initiative summary` are fixed titles; a wrap-up's document is titled `Wrap-up · scope · YYYY-MM-DD` (an old daily's stays titled `Daily · scope · YYYY-MM-DD`); a day's sessions document `Sessions · YYYY-MM-DD`. A deliverable is cited in the **Done** comment of the ticket that produced it. When a delivery ends, planning moves the deliverables of its tickets that outlive the delivery to the project's or the team's drive; working notes stay with their ticket. Linear cannot move a document from one drive to another: to move one, copy it into the new drive, point every link to the copy, then archive the original.

The templates of `templates/` are the bodies to write in those descriptions, documents and comments; the HTML comment that opens each one is guidance, not to be copied. `nf-setup` prepares a team; `nf-audit` checks it.

## System projects

**System projects.** The factory's own records never go at a team's root: they go in a **system project**, one set per team, created by `nf-setup` or by the skill that first needs it. A system project is a project of the team labelled `system`, with no target date and no issues; it is not a delivery, so it has no `Delivery` label, no exit criteria, no updates and no status to move, and it is never the active delivery. Its documents are its drive (`records.md`, Drives). The first is `Wrap-ups` (`reports.md`, Milestones, productivity, the wrap-up and Health): its index and one document per wrap-up; the second is `Sessions` (`telemetry.md`, The session report); the third is `Planning`, of team NF only, which serves every team of the workspace: its drive holds two documents, `Calibration` (from `templates/calibration.md`: the versions of the formula of points with their coefficients as JSON, the anchor tickets, the estimation quality) and `Allocation` (from `templates/allocation.md`: the working calendar only). Others are added the same way.

## What the service keeps

1. **Write what the service keeps.** The method uses Linear as the service offers it, and does not work around it:
   - facts that a program reads go in the `## Details` list of a description or document (core.md, Fields), one `- Label: value` per line; a value is plain text, but `_` may come back escaped (`test\_check.py`), so a reader undoes the escaping before it reads a value;
   - comments and updates come back with Markdown escaped (`\[`, `\_`, `\~`) and URLs as links to themselves; descriptions and documents keep brackets, but `>` in prose may come back as `&gt;` and tables are realigned. A reader undoes the escaping before it parses a comment (`records.md`, Comments);
   - bold text that contains inline code is refused (seen on 2026-12-09, and on text that ends with it before): keep code out of bold;
   - a list nested in a list item is refused, and so is a list item that starts with `+` or `-` after its own bullet, which Markdown reads as a nested list (seen on 2026-12-10): write the item as one sentence, or start it with a word;
   - a checklist item is `[ ]` or `[x]`, nothing else, and only in descriptions and documents: in a comment, a check is a line that starts with `✓` or `✗`;
   - only the statuses that exist are used: a project has `Backlog`, `Planned`, `In Progress`, `Completed`, `Canceled`; an initiative `Proposed`, `Planned`, `Active`, `Completed`, `Canceled`.

## Comments

An agent's comment follows one of the shapes of `templates/comments.md`. Its first line is its **kind**, alone and in bold. Then what happened, in plain sentences that a person reads without context. Then the facts, one per line, each with its label (`Branch:`, `Time:` …), in the order of the template; a fact with nothing to say is left out. A comment whose first line is not one of these kinds is a person's.

| Kind | When | What it must say |
| --- | --- | --- |
| **Started** | the first session pushed the ticket's branch and opened its draft pull request | the branch, the commit it starts from, the pull request, the budget |
| **Resumed** | a later session takes the ticket up | where it starts from (commit), the time already spent |
| **Progress** | a result worth recording: tests written, tests green, check green, review asked, a change outside the scope and why | the result, the commit, and the command when a command proves it |
| **Blocked** | the ticket goes to `Human` | the question and its options, in the sentence; what the owner must do, and where (here or the `Question` ticket) |
| **Handed over** | a session ends without closing the ticket (budget exceeded, session over, review loop, pull request closed) | what is done and what is left, in the sentence; the next action, the commit, the time spent so far |
| **Done** | the acceptance holds and the pull request is open | what changed and the state of CI (`green`, `red` or `pending`), in the sentence; each acceptance check and how it passed; the pull request; the telemetry of telemetry.md, Telemetry: the end of the Done comment |
| **Merged** | the pull request is merged | by whom (`orchestrator` or `owner`), in the sentence; the pull request and the merge commit |
| **Answered** | a question is answered or assumed | the answer, and whether it was answered or assumed, in the sentence; where it now binds (a decision, a document, a ticket) |
| **Amended** | on an accepted decision that a later one amends | the later decision, in the sentence |
| **Delta applied** | planning applied an accepted decision's delta, or `nf-land` applied the delta a ticket's work owed, after its merge into the default branch | the documents and what changed in them, in the sentence |
| **Landed** | `nf-land` landed the ticket: its work is on the default branch and the delta it owed is applied; on each ticket of a delivery after the delivery's merge, and on a standalone ticket after its own merge (landing.md, Landing a ticket); the ticket then moves from `Landing` to `Done` | the delivery's merge commit, or the ticket's, in the sentence; the deltas applied, or none |
| **Design delegated** | the owner, on a project, lets the agent that plans it accept that delivery's design decisions of `Size` XS or S and of kind `product` or `architecture` (design-gate.md, The design gate); written by the owner only | the delivery, and any limit the owner adds, in the sentence |
| **Accepted under delegation** | the agent accepted a design decision under the owner's **Design delegated**, in the same step as moving it to `Done` | the delivery, in the sentence; a link to the owner's **Design delegated** comment |
| **Audit fix** | `nf-audit` fixed a drift alone | what was found and what was fixed, in the sentence; the rule (`audit.md`, What `nf-audit` checks) |
| **Session** | the last step of a session of `nf-run`, `nf-review` or `nf-plan` | the measured lines of `session-facts`, unchanged, and the agent's Brief (`telemetry.md`, The session report) |
| **Points** | `nf-session`, after the row, when the session closed its ticket: the ticket is `Landing` or `Done` (at most one per ticket) | the one line of `ticket-points`, unchanged: planned and measured points, the formula version, E and its inputs (`telemetry.md`, The points comment) |

Example:

```text
**Started**

I'm taking this ticket on the branch nf/FOR-12-parse-config.

Branch: nf/FOR-12-parse-config, from 3f2a9c1
Pull request: <https://github.com/forgeronsh/example/pull/42>, draft
Budget: 60 min
```

The service stores comments with Markdown escaped (rule 9). Write the plain form; when you read a comment, undo that escaping, then read its kind from its first line and its facts from the labels.

## The owner's name

Until the agent has a Linear user of its own, its writes carry the owner's name: only these rules and the comment kinds tell its actions apart.
