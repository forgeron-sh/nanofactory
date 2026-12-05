# Nanofactory: the method

Nanofactory is a way to plan, decide and build with agents using plain files. There is no CLI and no tool to install. It is a temporary base: it keeps the identifiers, fields and states of the Minifactory model, so that a repository can move to Minifactory later by importing its `work/` folder.

The method aims for speed. It keeps rigour in three places, where the evidence shows it pays: decisions that are written down, short mission contracts, and an independent review of risky changes only.

Managed by the `nanofactory` layer: do not edit the files of `.nanofactory/` in a repository; change them in `forgeron-sh/nanofactory` and update the layer.

## 1. Principles

1. **One agent by default.** The same session plans, codes, checks and closes the mission. A second agent appears only for a targeted review (section 6).
2. **One gate: the repository's check, in CI.** Plus the checklist at the end of a mission (`checklist.md`). Nothing else blocks a merge.
3. **Decisions are the authority.** An `accepted` decision wins over any other document. A `proposed` decision is not settled: do not build on it.
4. **The right mission before the mission done right.** Every mission serves the current initiative of `work/roadmap.md`. A mission that serves nothing on the roadmap needs the owner's go.
5. **Tracking travels with the code.** Status, report and log line are updated in the same pull request as the code. There are no separate commits only for bookkeeping.
6. **Nothing accumulates unread.** Non-blocking findings go to `work/inbox.md`, which is sorted at the end of each initiative.

## 2. The folders

```
work/
  README.md                  how this repository applies the method (seeded, yours)
  vision.md                  what the product is for, in one page
  roadmap.md                 the initiatives in order, the current one first
  decisions/DEC-nnnn-slug.md
  initiatives/INI-nnnn-slug.md
  missions/MIS-nnnn-slug/
    mission.md               the contract
    report.md                what was done, what was checked, what was not
    review.md                only when the mission has a targeted review
  spikes/SPK-nnnn-slug.md    a short investigation that answers one question
  inbox.md                   non-blocking findings, sorted at the end of each initiative
  log.md                     one line per mission: the telemetry of the method
```

The templates are in `.nanofactory/templates/`.

## 3. The objects

All front matter is TOML between `+++` lines. Decisions and missions use the field names and states of the Minifactory model (`crates/minifactory-model`): keep them identical. Initiatives and spikes do not exist in that model yet; their import will need a mission on the Minifactory side.

| Object | Prefix | States | Who changes the state |
| --- | --- | --- | --- |
| Decision | `DEC` | `proposed`, `accepted`, `rejected`, `superseded` | only a human accepts, rejects or supersedes |
| Initiative | `INI` | `planned`, `active`, `done`, `dropped` | the owner, or the agent when the exit criteria are met |
| Mission | `MIS` | `draft`, `ready`, `running`, `review`, `done`, `problem`, `abandoned` | the agent; `ready` and `abandoned` need the owner's go when the mode is `hitl` |
| Spike | `SPK` | `open`, `answered`, `dropped` | the agent |

**Numbers.** Each prefix has its own counter. The next number is the highest existing number plus one, with at least four digits. A repository that already numbers its decisions and missions keeps its numbers. When several sessions work in parallel, the person who starts them assigns the numbers, to avoid collisions.

**A decision** says what is decided, why, what was set aside, and where it applies. It is never rewritten once accepted: a new decision supersedes it (`supersedes` / `superseded_by`).

**An initiative** is a step of the roadmap: an outcome, a time budget (appetite), its risks and its exit criteria. It is cut into missions.

**A mission** is one pull request of one to a few hours of agent work, described by behaviour. Its mode is `afk` (the agent finishes alone) or `hitl` (a person must take a named decision: the agent does the part that does not depend on it, then stops).

**A spike** answers one question with evidence, in a short document: a comparison of options, a measurement, a prototype thrown away. It ends with a recommendation, which a decision may then take up.

## 4. The cycle

1. **Plan** (`nf-plan`): keep `roadmap.md` true. One initiative is `active`. At the end of an initiative, sort `inbox.md`.
2. **Choose and write the next mission** (`nf-next`): check that it serves the active initiative, write `mission.md`, lint it with the contract part of `checklist.md`, set it `ready`. In `hitl` mode, wait for the owner.
3. **Run** (`nf-run`): `running`. Tests first where there is behaviour (a commit of tests, then the code). The repository's check passes locally. Write `report.md`.
4. **Review, only if a trigger applies** (`nf-review`, section 6): `review`, one pass by a fresh session, at most one round of fixes.
5. **Close** (`nf-run`): end-of-mission checklist, `done`, a line in `log.md`, the pull request. CI is the gate.

Decisions (`nf-decide`) can be written at any time. A mission may propose a decision; only a human accepts it.

## 5. When to stop and ask

The agent stops, writes the question in the report or the pull request, and sets the mission `problem` (or leaves it `running` if the answer is quick), when:

1. the work would change an `accepted` decision, or build on a `proposed` one;
2. the work would change a public API, a contract's meaning, a data schema or a dependency rule;
3. the acceptance of the mission is ambiguous, or two real options exist (that is a decision);
4. the mission does not serve the active initiative;
5. a targeted review still blocks after one round of fixes;
6. the change needs a security trade-off.

A file outside `touches` is not a reason to stop: `touches` is indicative. Edit it if the mission needs it, and name the deviation in the report.

## 6. The targeted review

A second, fresh session reviews the mission only when one of these triggers applies. The mission names them in its `review` field.

- `fs`: paths, archives, links, file deletion or overwriting;
- `secrets`: credentials, tokens, anything that could print or send them;
- `input`: parsing data that comes from outside (network, user files, other tools);
- `concurrency`: locks, caches and their keys, processes, parallel runs;
- `contract`: a public API, a format or a schema that other people rely on;
- `data`: anything that can lose or corrupt user data.

The procedure is in `review.md`. In short: one pass, aimed at breaking the riskiest invariant the contract names; a finding blocks only with a concrete failing scenario; one round of fixes at most; then a human decides.

Without a trigger, there is no review: the CI and the checklist are enough.

## 7. Telemetry: `log.md`

One line per mission, written when it closes:

| Column | Content |
| --- | --- |
| Mission | `MIS-nnnn` |
| Date | the day it closed |
| Minutes | session time, as measured or declared ("about" if declared) |
| Review | `none` or the triggers |
| Blocking | the number of blocking findings of the review, `0` without review |
| Cause | for anything that cost time: `contract`, `infra`, `scope`, `review-loop`, `none` |
| Note | one line |

Every ten missions, read the last ten lines. If a cause repeats, propose a decision to change the method.

## 8. What the method does not have, on purpose

- no lanes, no difficulty tiers, no model routing;
- no review of every mission, no round limit to negotiate: one round, then a human;
- no frozen tests: the tests belong to the agent; a test changed after its commit is named in the report;
- no separate `runs/` folder: everything about a mission lives in its folder;
- no notebook that grows forever: one inbox, sorted at each initiative's end.
