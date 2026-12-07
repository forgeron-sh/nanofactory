+++
id = "DEC-0007"
title = "Linear is the single record of the work; the agent keeps it true itself, under a written protocol"
status = "accepted"
kind = "process"
gain = "One place to steer every repository: initiatives, deliveries, missions, tickets and decisions with native statuses, relations, documents, views and numbering; no more conflicts on shared files nor numbering rules."
risk = "Linear is not versioned with the code, has no GitHub integration here, and the agent writes with the owner's account: a forgotten update makes the record false. Mitigated by a write protocol, read-back after each write, and nf-audit, which compares Linear with git."
size = "L"
size_means = "Rewrites the method, the templates, the check and the seven skills; two new skills; each repository imports its work/ into Linear."
review_if = "nf-audit finds the same kind of drift twice in one delivery, or the owner has to fix Linear by hand more than once a week."
from = "human"
superseded_by = ""
amended_by = []
+++

## Context

The owner wants to steer the work of every repository from one platform, Linear (workspace `forgeronsh`), with its tickets, initiatives, projects, labels and scoped documents. Nanofactory 0.3.0 keeps everything in `work/` files, aligned with the Minifactory model so that a later import stays possible (DEC-0001, DEC-0005), with rules that exist only because files conflict (DEC-0006).

The owner decided on 2026-12-07:

1. Everything goes to Linear, used natively; nothing is mirrored in files.
2. Nanofactory becomes an intermediate framework of its own: no portability to Minifactory.
3. There is no GitHub integration: the agent updates Linear itself, with rigour.
4. Decisions are issues with a kind, not a team of their own nor a single document.
5. The agent reports where it stands in comments: on the mission for the mission as a whole, on a ticket for what concerns that ticket; the report is on the mission.
6. The ticket is the unit of work: it says what to do and how to check it. A mission is the brief that gives one or more tickets to an agent; it may take several sessions and can be resumed.
7. A mission has a scope described in words, not a list of files; going beyond it is checked before the merge.
8. Each level has a drive: the documents attached to the team, an initiative, a project, a mission or a ticket hold its deliverables.

The connector, read on 2026-12-07, can create and update issues (relations, parent, links), projects, milestones, initiatives, status updates, documents attached to a team, project, initiative or issue, labels and label groups, and comments. It cannot create teams, workflow statuses, views or templates: those are set up once by the owner.

## Decision

Layer 0.4.0, described in `.nanofactory/METHOD.md` and `.nanofactory/protocol.md`:

1. **Linear is the record.** Initiatives, pitches, deliveries, missions, reports, reviews, tickets, decisions, benches, research, product and architecture live in Linear. A repository keeps its code and one file, `nanofactory.toml`, that names its workspace and team. `work/` is gone.
2. **One team per repository.** Its key prefixes every identifier (`FOR-12`). Linear numbers everything: the "one writer per number" rule of DEC-0006 goes away.
3. **Mapping.** Initiative = initiative. Pitch = document of the initiative. Delivery = project; one project `In Progress` per team is the active delivery. Mission = issue of kind `Mission` in its project, whose sub-issues are its tickets (at least one); report and review = documents of that issue. Ticket = issue of kind `Defect`, `Risk`, `Debt`, `Task`, `Request` or `Question`. Decision = issue of kind `Decision`. Bench = issue of kind `Bench`. Research, product and architecture = documents of the team.
4. **Kinds are one exclusive label group, `Kind`**; `Mode` (`afk`, `hitl`) is another; review triggers are plain labels `review:fs` … `review:data`. Fields with no native home (budget, touches, decided, gain, risk …) are a fenced `toml nanofactory` block at the top of the description.
5. **Statuses.** Each team adds `Triage`, `In Review`, `Human` and `Problem` to the standard ones. A decision is `In Review` while proposed, `Done` when accepted, `Canceled` when rejected, `Duplicate` of its successor when superseded. Only the owner moves a decision out of `In Review`.
6. **The write protocol.** Every event of a mission is written to Linear before the agent goes on: claim, resume, step, blocked, handover, done, merged. Comments are append-only and start with a prefix (`[claim]`, `[resume]`, `[step]`, `[blocked]`, `[handover]`, `[done]`, `[merged]`, `[audit]` …); what concerns one ticket is written on that ticket, the rest on the mission. After each write the agent reads the issue back. If Linear cannot be written, the agent stops.
7. **The branch is still the claim.** A mission is taken when its branch `mis/<ID>-slug` exists on `origin`; the issue moves to `In Progress` right after the push. A later session resumes it from the last `[handover]`, with `[resume]`; one session at a time.
8. **Tickets and briefs.** A ticket is `Todo` only when its acceptance is written and runnable; only `Todo` tickets go into a mission. The mission does not describe the work again: it gives its tickets, why they go together, a budget for all sessions, a `scope` in words with `areas` as landmarks, the mode, the review triggers, and when to stop. Each ticket closes with its own `[done]`, or goes back to `Backlog` with a `[handover]`.
9. **Scope, not touches.** The file list `touches` is replaced by the scope. The orchestrator runs missions side by side only when their scopes plainly concern different parts of the code. Before a merge, someone other than the coding agent compares the changed files with the scope: the reviewer, the orchestrator, or the owner; a large or unjustified overflow is never merged by the orchestrator.
10. **Drives.** The documents attached to a level are its drive: team (product, architecture, research, lasting guides), initiative (pitches, studies), project (the delivery's deliverables and its `Delivery summary`), mission (report, review, working notes), ticket (a deliverable proper to it). Titles start with what the document is (`Deliverable:`, `Spec:`, `Note:` …). A mission writes the drives of its mission and its tickets, and may add, never edit, a deliverable in its project's drive; planning writes the others and, when a delivery ends, moves what outlives it up. Files that are not text stay in git, linked by commit.
11. **A mission writes only its own records**: its issue, its documents, its comments, the tickets it creates or closes. Projects, initiatives, product and architecture are written by planning.
12. **nf-audit** compares Linear with git and GitHub (branches, pull requests, CI) and lists every drift, with the fix. It runs at each orchestrator cycle, at the end of each mission and each delivery. It may fix alone only the drifts of protocol section 7.
13. **nf-setup** prepares a team (labels, documents, `nanofactory.toml`) and imports an existing `work/` folder, old identifiers kept at the start of titles.
14. **`.nanofactory/check.py`** now validates `nanofactory.toml` and refuses a leftover `work/` method folder.
15. **Agent identity.** Until the agent has a Linear user of its own, its actions carry the owner's name: the conventions of protocol section 6 (never accept a decision, never start a delivery or an initiative) cannot be proved by history, only by the comments' prefixes.

It supersedes DEC-0001 and DEC-0005, and amends DEC-0006 (points 1, 2, 3 and 7 are replaced by Linear; scheduling on disjoint `touches` becomes scheduling on separate scopes; the branch claim, the budget, `nf-orchestrate` and the merge rule hold, the merge rule with a scope check).

Accepted by the owner on 2026-12-07.

## Options set aside

- **Git stays the authority, Linear is a mirror or a split** (proposed on 2026-12-07): two records to keep in step; the owner wants one platform.
- **A team for decisions**: real status names, but one more team, and decisions apart from their repository.
- **One decision log document**: no status, no relation, no thread per decision, every agent writing the same document.
- **Linear's GitHub integration**: not available on this workspace.
- **A mission that describes the work itself, tickets optional** (the first draft of this decision): the work would be described twice, and a ticket could not be the unit the owner plans with.
- **`touches` as a list of files**: too rigid, the work often needs files nobody listed; a scope in words, checked before the merge, is less deterministic but fits the work.
- **A Python audit against the Linear API**: needs an API token in the repository or CI; the agent's connector already has the access.

## Consequences

- Layer 0.4.0, a breaking change: a 0.3.0 repository imports its `work/` with `nf-setup`, then deletes it (`layer/migrations/README.md`).
- The owner creates, once per team, the four statuses and three views (active delivery, triage, waiting on a human), and the team itself.
- This repository's `work/` stays on 0.3.0 files, checked by `tools/check_work.py`, until it is imported into Linear in a later mission.
- History of a decision is no longer reviewed in a pull request: an accepted decision is never edited, a later one supersedes it.

## Delta

- `~` Identity: Nanofactory is an intermediate framework of its own that runs the work in Linear; it no longer aims at an import into Minifactory.
- `+ FEAT-0004` Linear as the record, write protocol, skills `nf-setup` and `nf-audit`.
- `~ FEAT-0003` tickets, product and architecture move to Linear.
