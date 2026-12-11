# Setup

## Where things are

A repository holds its code (`core.md`, Principles, 10) and, of the method, one section at the end of its `AGENTS.md`, written by `nf-setup`:

```markdown
## Work method: Nanofactory

The work of this repository lives in Linear with the Nanofactory method, from the Claude Code plugin `nanofactory@nanofactory` (`forgeronsh/nanofactory`).

- Linear: workspace `forgeronsh`, team `FOR`.
- Git holds only code: every record of the work (research, reports, decisions, plans, product, architecture) is a Linear document or issue of the team, never a file in this repository.
- Use the plugin's skills: `nf-run` to work a ticket, `nf-next`, `nf-plan`, `nf-decide`, `nf-bench`, `nf-review`, `nf-orchestrate`, `nf-audit`, `nf-setup`, `nf-migrate`. Without the plugin, read `plugin/reference/METHOD.md` of `forgeronsh/nanofactory` before any work.
```

- The repository's check is the one its `AGENTS.md` names before a push.
- Its light check is the one `AGENTS.md` names beside it (as `check:push` beside `check`); it is the light tier of `landing.md`, Two tiers of checks. A repository that names only one check runs it in both tiers.
- A repository that needs something else says so in a document of its team titled `Configuration`, in plain text, one fact per line; skills read it when it exists.
- `Configuration` says where proof pages are published and in which language they are written (`proof.md`, The proof: the end of a delivery or an initiative), in two lines: `Proof pages: <where, and who shares them>` and `Proof pages language: <the owner's language>`.
- `Configuration` says which version of the method the team follows, in one line: `Method version: x.y.z (YYYY-MM-DD)`, with `version` of the plugin's `plugin.json` and the date the team was brought to it.
- `nf-setup` writes the `Method version` line when it sets a team up, and `nf-migrate` rewrites it after a migration; no other skill writes it.
- The date of the `Method version` line is the team's cut-off for the audit exemptions that depend on when the team took up a rule (`audit.md`, What `nf-audit` checks).
- Nothing else of the method is in the repository: no copy of the skills or the reference, and no script.

## The checks

- There is no script.
- `nf-setup` writes and checks the section of `AGENTS.md` and the team.
- `nf-audit` reports a missing section, or a part of the method found in the repository (rule A2).
- `nf-audit` reports a `Configuration` without the `Method version` line, or with a version older than the plugin's (rule A3).

## The views

`nf-setup` creates these views, shared with the team, so that the owner sees the work without asking an agent. They answer the questions an owner asks of agents that work while they are away; they do not repeat what Linear already shows (all issues, my issues, the backlog, a project's page).

| View | Question | Filter | Display |
| --- | --- | --- | --- |
| *Today* | What is due today? | open, and due today or overdue, or `started` | board by status, by due date |
| *This week* | What is due this week? | open, and due within 7 days, overdue included | board by status, by due date |
| *Up next* | What will the agents take? | `Todo`, kind neither `Decision` nor `Bench` | list by project, by priority, with due dates |
| *Waiting on a human* | What waits on me? | `Human` or `Problem`; or kind `Decision` in `In Review`; or kind `Question` that *blocks* and is not closed | list by status |
| *At risk* | What is about to slip? | open and not a decision, and overdue or due within 2 days, or `started` and untouched for a day | list by project, by due date, oldest first |
| *Triage* | What was found and not sorted? | `Triage` | list, newest first |
| *Decisions* | What did we decide, what is proposed? | kind `Decision`, every status | list by status, latest first |
| *Research* | What are we learning? | kind `Spike` or `Bench`, every status | list by project, by status |
| *Landing* | What is closed and not landed yet? | `Landing` | list by project, oldest completion first |
| *Product roadmap* (projects) | Where are the deliveries? | the team's projects `Planned`, `In Progress` or `Completed`: neither drafts in `Backlog` nor `Canceled` | timeline by initiative, with progress, health, start and target dates |

- **Open** means status type `backlog`, `unstarted` or `started`. `Triage` belongs to the view *Triage*, and closed issues never appear in a view of open work.
- Every saved filter has an `and` group at its root, with `or` groups inside it. Why: the service's web page drops a filter whose root is `or`, and then shows the whole team.
- A view of open work names the open status types in its filter and is displayed without completed issues (display `completed: none`).
- *Decisions* and *Research* are registers and show every status; *Landing* shows its one status, closed as it is.
- The project view is named after the product (*Nanofactory roadmap* for team Nanofactory), so that the roadmaps of several teams sit side by side; it is a favourite of the owner. The other views keep their short names.

Each view carries a description, which tells a person who opens it what it answers. `nf-setup` writes these, word for word:

| View | Description |
| --- | --- |
| *Today* | What is due today: open tickets due today or overdue, and every ticket in flight. Closed work never shows here. |
| *This week* | Open tickets due within the next 7 days, overdue included, by status. Closed work never shows here. |
| *Up next* | The queue the agents take from: tickets Todo, by delivery and priority. A ticket here has its acceptance, budget and scope written. |
| *Waiting on a human* | What waits on the owner: tickets Human or Problem, decisions In Review, questions that block a ticket. |
| *At risk* | Open work about to slip: tickets in the backlog, ready or in flight that are overdue or due within 2 days, and tickets in flight untouched for a day (a session may have died). Start these first. |
| *Triage* | What was found and not sorted yet; nf-plan sorts it, at the latest when the delivery ends. |
| *Decisions* | The register of decisions: proposed (In Review) first, then accepted, rejected and superseded. Only the owner moves them. |
| *Research* | What we are learning: spikes and benches by delivery, from framed to closed; a closed spike carries its verdict. |
| *Landing* | Tickets closed whose work is not yet on main with its records true. A ticket of a delivery waits here for its delivery's landing; a standalone ticket is landed by nf-land within a working day of its merge. |
| *Product roadmap* | The deliveries planned, active and completed on a timeline, grouped by initiative, with progress, health, start and target dates; drafts and canceled ones are left out. Each carries its type: Foundation, Feature or Study. |

- A ticket *At risk* is not a drift: it says where to look.
- A ticket past its due date is started, cut or re-dated in writing (`dates-updates.md`, Moving a date).
- A session that died leaves its ticket `In Progress` and untouched.
- A finding that rots in `Triage` shows in the view *Triage*, and `nf-audit` reports it (Q1).
