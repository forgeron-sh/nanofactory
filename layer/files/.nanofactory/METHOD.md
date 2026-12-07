# Nanofactory: the method

Nanofactory is a work method for a repository built by an owner and agents. The work lives in **Linear**; the code lives in git. There is no CLI and no server: the agent reads and writes Linear through its connector, and follows a written protocol so that Linear is always true.

The method aims for speed with agents working in parallel. It keeps rigour where it pays: written decisions, short mission contracts, measured choices (the bench), an independent review of risky changes only, and a record that is never behind the work.

Managed by the `nanofactory` layer: do not edit the files of `.nanofactory/` in a repository; change them in `forgeron-sh/nanofactory` and update the layer.

## 1. Principles

1. **Linear is the record.** What is not in Linear did not happen. Every event of a mission is written there before the agent goes on (`protocol.md`).
2. **One agent per mission.** The same session codes, checks and closes the mission. A second agent appears only for a targeted review (section 7). An orchestrator may run several missions at once (section 10).
3. **One gate: the repository's check, in CI**, plus the checklist at the end of a mission (`checklist.md`) and `nf-audit`, which compares Linear with git.
4. **Decisions are the authority.** An accepted decision wins over any other document. A proposed one is not settled. Only the owner accepts, rejects or supersedes a decision.
5. **The right mission before the mission done right.** Every mission belongs to the active delivery; every delivery serves an initiative or a ticket the owner chose.
6. **A mission writes only its own records**: its issue, its documents, its comments, the tickets it creates or closes, and the code. Projects, initiatives, pitches, product and architecture are written by planning. Two missions in parallel therefore never write the same record.
7. **Nothing accumulates unread.** Non-blocking findings become tickets in `Triage`, sorted when a delivery ends.

## 2. Where things are

A repository holds its code and one file of the method, `nanofactory.toml` at its root:

```toml
[linear]
workspace = "forgeronsh"         # URL key of the Linear workspace
team = "FOR"                     # key of this repository's team

[git]
mission_branch = "mis/{id}-{slug}"
bench_branch = "bench/{id}-{slug}"

[check]
command = "cargo xtask check"    # the repository's own check
```

Everything else is in Linear, in the repository's **team** (one team per repository):

| Entity | In Linear | Identifier |
| --- | --- | --- |
| Initiative | initiative | its name |
| Pitch | document of the initiative, titled `Pitch: ...` | its title |
| Delivery | project, led by the team | `P-FOR-n` |
| Mission | issue of kind `Mission`, in its project | `FOR-n` |
| Report, review | documents of the mission issue, titled `Report` and `Review` | — |
| Ticket | issue of kind `Defect`, `Risk`, `Debt`, `Task`, `Request` or `Question` | `FOR-n` |
| Decision | issue of kind `Decision` | `FOR-n` |
| Bench | issue of kind `Bench`, with documents `Frame` and `Rounds` | `FOR-n` |
| Research | document of the team, titled `Research: ...` | its title |
| Product, architecture | documents of the team, titled `Product` and `Architecture` | — |
| Plan | the project `In Progress` and three views | — |

The templates of `.nanofactory/templates/` are the bodies to write in those descriptions and documents; the HTML comment that opens each one is guidance, not to be copied. `nf-setup` prepares a team; `nf-audit` checks it.

## 3. The entities

### Labels

Workspace labels, created by `nf-setup`:

- **`Kind`**, an exclusive group: `Mission`, `Decision`, `Bench`, `Defect`, `Risk`, `Debt`, `Task`, `Request`, `Question`. Every issue has exactly one.
- **`Mode`**, an exclusive group: `afk` (the agent finishes alone), `hitl` (a person must take a named decision). Missions only.
- **Review triggers**, plain labels: `review:fs`, `review:secrets`, `review:input`, `review:concurrency`, `review:contract`, `review:data` (section 7). Missions only.

The ticket types of earlier versions map one to one: DEF = `Defect`, RSK = `Risk`, DBT = `Debt`, TSK = `Task`, REQ = `Request`, QST = `Question`.

### Fields

What Linear has no field for is written in a fenced block at the top of the description, with the info string `toml nanofactory`:

````markdown
```toml nanofactory
budget = 120
touches = ["src/parser/"]
decided = ["FOR-3"]
```
````

`nf-audit` parses it: it must stay valid TOML.

### Statuses

Issue statuses of a team: the standard `Backlog`, `Todo`, `In Progress`, `Done`, `Canceled`, `Duplicate`, and four the owner adds once: `Triage`, `In Review`, `Human`, `Problem`.

| Entity | Status in Linear |
| --- | --- |
| Mission | `Backlog` draft · `Todo` ready · `In Progress` running · `In Review` under targeted review · `Human` waiting for a person · `Problem` stopped (budget, review loop) · `Done` · `Canceled` abandoned |
| Ticket | `Triage` found, not sorted · `Backlog` worth doing later · `Todo` planned in a mission · `In Progress` · `Done` · `Canceled` won't do · `Duplicate` |
| Question | as a ticket; `Done` when answered or assumed (the comment `[answer]` says which and where it binds) |
| Decision | `In Review` proposed · `Done` accepted · `Canceled` rejected · `Duplicate` superseded, with *duplicate of* its successor |
| Bench | `Backlog` asked · `In Progress` researching or trying · `Human` workshop with the owner · `In Review` recommended · `Done` decided · `Canceled` dropped |
| Delivery (project) | `Backlog` draft · `Planned` · `In Progress` active · `Completed` done · `Canceled` abandoned |
| Initiative | `Proposed` draft · `Planned` · `Active` · `Completed` achieved · `Canceled` dropped |

**Owner-only moves**: a decision out of `In Review`; a project to `In Progress`; an initiative to `Active`; a pitch to `bet`. An agent never makes them.

### The chain

**Initiative > Pitch > Delivery > Mission > Ticket.** Pitches are optional.

**Initiative.** An outcome over a period, with a measure. Fields: `why`, `measure`, `target`, `period`, `plan` (the decision that plans it). The value of `current` is an initiative status update whose first line is `current: <value> (<source>)`; its health says whether the trend is on track.

**Pitch.** A Shape Up proposal, as a document of its initiative: problem, appetite, solution, rabbit holes, no-gos, the delta it would bring to `Product`. Its state (`idea`, `exploring`, `shaped`, `bet`, `dropped`) is in its fields block. A bet creates the delivery's project, which links the pitch.

**Delivery.** A project led by the team: a goal and exit criteria (checkboxes in the description), fields `origin` (`pitch`, `human`) and `plan`, an appetite (the project's target date). It belongs to its initiative. Its missions are the issues of kind `Mission` in the project. Exactly one project per team is `In Progress`: the active delivery. Its progress is a project status update, written by planning.

**Mission.** One pull request of one to a few hours of agent work, described by behaviour. Native: project, kind `Mission`, mode, review labels, *blocked by* (the missions it depends on), sub-issues (the tickets it closes). Fields: `budget` (minutes of agent time), `touches` (paths), `decided` (accepted decisions it applies). Its description is the contract: nobody edits it while the mission runs.

**Report.** A document of the mission issue, titled `Report`, whose fields block is the telemetry of section 8.

**Ticket.** Work to do: an issue of a ticket kind, with a priority (`High`, `Medium`, `Low`, or none). A ticket found during a mission is created in `Triage`, *related to* that mission. A question that blocks a mission *blocks* it. When a question closes, its answer goes where it binds future work: a decision, the `Product` or `Architecture` document, or another ticket.

**Decision.** An issue of kind `Decision`: what is decided, why, what was set aside, consequences, and a `## Delta` of the `Product` and `Architecture` documents. Fields: `kind` (`product`, `architecture`, `process`), `gain`, `risk`, `size` (`XS` to `XL`), `size_means`, `review_if`, `from` (a pitch, a bench, a question, a ticket, or `human`). Planning applies the delta once the owner accepts it. An accepted decision is never edited: a later one supersedes it (*duplicate of*) or amends it (*related to*, and a comment `[amended]` on the older one).

**Bench.** A measured choice between options (section 5).

**Research.** A document of the team titled `Research: ...`: what was learnt, with sources and dates. Fields: `kind` (`benchmark`, `survey`, `study`, `watch`), `checked`, `feeds`. Stale when `checked` is too old for what it feeds.

**Product and architecture.** Two documents of the team: what the product is (identity, glossary, features) and how it is built (components, conventions, pitfalls, libraries and tools). They change only through an accepted decision's delta, or a question's answer.

## 4. The cycle

1. **Plan** (`nf-plan`): keep the plan true. One project `In Progress` per team. Shape a pitch when a delivery needs one. When a delivery ends, sort `Triage` and read the reports.
2. **Write the next mission** (`nf-next`): an issue in the active project; Linear gives its identifier. Lint it with checklist A; `Todo`. In `hitl` mode, `Backlog` until the owner says go.
3. **Claim** (`nf-run`): push the mission's branch, then `In Progress`, assignee, comment `[claim]`. The branch is the lock (section 10).
4. **Run** (`nf-run`): tests first where there is behaviour. The repository's check passes locally. A comment `[step]` for each result. Past the `budget`, stop: `[handover]`, report, `Problem`.
5. **Review, only if a trigger applies** (`nf-review`): `In Review`, one pass by a fresh session, at most one round of fixes.
6. **Close** (`nf-run`): checklist B, the `Report` document, the pull request, `Done`, comment `[done]`, the closed tickets `Done`. `nf-audit` on the mission prints nothing. The merge follows section 10 and is recorded by `[merged]`.

A choice between real options goes through `nf-decide`. If it needs measuring, `nf-bench` first.

## 5. The bench

A bench answers "which option?" with measures, not opinions. It is an issue of kind `Bench` with two documents:

- `Frame`: kind (`tech`, `product`, `process`), who asked and for what, the problem, the constraints taken from decisions and `Architecture`, the criteria weighted `must`, `high` or `low`, the options and their results;
- `Rounds`: one entry per workshop round with the owner (who, what, what it changes), appended, never rewritten.

The measuring script and one throwaway folder per option live on the branch `bench/<ID>-slug`, linked from the issue.

The steps: **frame**; **research** (candidates that break a constraint are dropped; what is learnt becomes `Research` documents); **options** side by side; **try** the same small task with each option, measured by the same script; **workshop** with the owner (`Human`); **recommend** one option with its confidence and evidence (`In Review`); **decide**: a decision with `from` naming the bench, whose gain, risk and size come from the measures. The bench is `Done` when the owner accepts it.

## 6. When to stop and ask

The agent stops, writes a `[blocked]` comment (and a `Question` ticket that *blocks* the mission when the question outlives the session), and sets the mission `Human`, when:

1. the work would change an accepted decision, or build on a proposed one;
2. the work would change a public API, a contract's meaning, a data schema or a dependency rule;
3. the acceptance is ambiguous, or two real options exist (that is a decision);
4. the mission does not serve the active delivery;
5. a targeted review still blocks after one round of fixes;
6. the change needs a security trade-off, or accepts a risk.

It also stops, with `Problem`, when the `budget` is exceeded (section 4), and stops altogether when Linear cannot be written (`protocol.md` section 5).

A file outside `touches` is not a reason to stop: for the agent running the mission, `touches` is indicative. Edit it if the mission needs it, and name the deviation in the report. (The orchestrator uses `touches` to decide what may run in parallel.)

## 7. The targeted review

A second, fresh session reviews the mission only when it carries a review label:

- `review:fs`: paths, archives, links, file deletion or overwriting;
- `review:secrets`: credentials, tokens, anything that could print or send them;
- `review:input`: parsing data that comes from outside;
- `review:concurrency`: locks, caches and their keys, processes, parallel runs;
- `review:contract`: a public API, a format or a schema that others rely on;
- `review:data`: anything that can lose or corrupt user data.

The procedure is in `review.md`: one pass aimed at the riskiest invariant the contract names; a finding blocks only with a test that fails on the reviewed commit; one round of fixes; then a human decides. Without a trigger there is no review: CI, the checklist and the audit are enough.

## 8. Telemetry: the report's fields

The `Report` document opens with a `toml nanofactory` block, so that an orchestrator decides without reading prose and planning can count:

| Field | Content |
| --- | --- |
| `mission` | `FOR-n` |
| `date` | the day it closed |
| `minutes` | session time, measured or declared |
| `budget` | the contract's budget, copied |
| `budget_exceeded` | `true` or `false` |
| `review` | the triggers, or `[]` |
| `verdict` | `valid`, `not_valid`, or `""` without review |
| `blocking` | blocking findings of the review, `0` without review |
| `cause` | what cost time: `contract`, `infra`, `scope`, `review-loop`, `none` |
| `verified` | the checks that passed, one short string each |
| `not_verified` | what was not checked |
| `deviations` | files outside `touches`, tests changed after their commit, other departures from the contract |
| `tickets_created` | identifiers of the tickets the mission created |
| `pull_request` | the URL of the pull request |
| `commit` | the head commit of the pull request when the mission closed |

When a delivery ends, `nf-plan` reads the reports of its missions. If a cause repeats, it proposes a decision to change the method.

## 9. The checks

- **`python3 .nanofactory/check.py`** (Python 3.11 or later, standard library only) validates `nanofactory.toml` and refuses a `work/` folder left from an earlier version. Run it in the repository's check, in CI.
- **`nf-audit`** compares Linear with git and GitHub: every rule of `protocol.md` section 7. It cannot run in CI (it needs the agent's connector); it runs at each orchestrator cycle, at the end of each mission and of each delivery.

## 10. Orchestration and merging

An orchestrator is an agent that runs missions through other agents (skill `nf-orchestrate`). It may run several missions at once because of three rules:

- **The branch is the lock.** A mission is taken once its branch exists on `origin`. The agent pushes the branch before anything else; git refuses to create a branch that exists, so the first push wins and the other agent stops. The pattern is `mission_branch` in `nanofactory.toml`.
- **Parallel only on disjoint `touches`.** Two missions run at the same time only if their `touches` do not overlap and neither is *blocked by* the other.
- **Main must be green.** If the default branch's CI is red, the next mission is the one that makes it green.

**The merge rule.** The orchestrator may merge a mission's pull request alone when the mission is `afk`, has no review label, is `Done`, and CI is green. The owner merges everything else: `hitl` missions, reviewed missions, and changes that are not missions. Whoever merges, a `[merged]` comment records it on the mission (`nf-audit` writes it when the owner merged).

Everything that waits on a person (missions `Human` or `Problem`, `hitl` missions in `Backlog`, decisions `In Review`, blocking questions) is in the view *Waiting on a human*; the orchestrator also sends it as one digest, and goes on with the rest.

## 11. What Nanofactory leaves out, on purpose

- **A second record.** Nothing of the work is mirrored in files: Linear is the record, git holds the code.
- **Portability.** Nanofactory is a framework of its own; it no longer follows the Minifactory model (DEC-0007 of `forgeron-sh/nanofactory`).
- **A server or a CLI.** The agent's connector and the skills are enough; a check that needs Linear is a skill (`nf-audit`), not a CI job.
- **Sessions, leases, timers, health scores, cost optimisation, releases**: the branch claim, the budget, the reports and a changelog stand in for them.
