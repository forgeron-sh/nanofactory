---
name: nf-run
description: Work a ticket end to end, or resume it, in one branch and one pull request, keeping Linear true at every step (Nanofactory method). Use when the owner or an orchestrator says to run, do, take, resume or finish a ticket (a Linear issue, e.g. FOR-12), or to continue the work, in a repository whose AGENTS.md has a Nanofactory section.
---

# Work a ticket

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a rule says where that rule is written, and is not a reading instruction. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team; the repository's `AGENTS.md` names its check. Every Linear call names that workspace.

The protocol binds you: each event below is written to Linear before you go on, and read back. If Linear cannot be written, stop (core.md, When Linear cannot be written). Every comment follows its shape in `${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`: the kind alone in bold on the first line, then what happened in plain sentences, then the facts that have something to say.

## Read

Read the ticket (`get_issue` with its relations and documents) and its comments, the decisions named in its details (`Decisions`), and what the ticket points to. Nothing else is required reading: this step reads nothing of the reference beyond the core.

## Start: claim or resume

Read `records.md`, What the service keeps and Comments (every comment and description you write), and `work.md`, The pull request body and Order of operations with git.

**First session** (no **Started** on the ticket):

1. Check: a ticket kind (a spike is run by `nf-spike`; a landing ticket, label `delivery-landing`, by `nf-land`), status `Todo`, in the active project or a one-shot fix without a project (`ticket.md`, Ticket, points and sub-issues), no sub-issues, acceptance, `Budget` and `Scope` written in its details, every ticket it is *blocked by* closed (`Landing` or `Done`), every issue in its `Decisions` a `Done` decision. Otherwise stop and say why.
2. If the scope is only Linear records (views, labels, templates, descriptions: no file of the repository), there is no branch and no pull request: go to step 4, and write `Branch: none, Linear only` in **Started**. Otherwise create the branch from its base, named by the ticket branch pattern (`nf/FOR-12-slug`): the base is its delivery's branch (`delivery/P-FOR-3-slug`, landing.md, Orchestration, delivery branches and landing), or the default branch for a standalone ticket without a project; a delivery `In Progress` without its branch is a drift to report, not a reason to branch from the default branch. Make the branch with an empty first commit `chore: start FOR-12`, and push it at once. If the push is rejected because the branch exists, another agent has the ticket: stop, change nothing, and say so.
3. In the same minute, open a draft pull request from the branch into its base (NF-62): its title is the final one, in Conventional Commits and ending with the ticket's identifier in parentheses (`feat: configurations can include files (FOR-12)`); its body links the ticket and says the work is in progress, and follows the repository's pull request template (`work.md`, The pull request body): the template's headings and checklist, no box ticked yet.
4. Then, on the ticket: status `In Progress`, assignee `me`, a link to the branch and one to the pull request, the comment **Started**. Read it back.

**Later session** (a **Started** exists):

1. Resume only if the ticket's last agent comment is **Handed over**, or **Blocked** and the owner has answered (a person's comment after it, or the blocking question `Done`). If it is `In Progress` with a **Progress** last, another session may be at work: stop and say so.
2. Check out the ticket's branch, merge its base into it if it moved (the delivery's branch, or the default branch for a standalone ticket), and start from the `Next` of the last **Handed over**.
3. On the ticket: status `In Progress`, the comment **Resumed**. Read it back.

Note the time. The `Budget` counts all sessions: what is left is the budget minus the time already spent.

## Work

Read `work.md`, Findings and sessions, When to stop and ask, and Rules. A deliverable reads `records.md`, Drives, when the work produces one.

- Tests first where there is behaviour (a commit of tests, then a commit of code); then the acceptance, check by check. The tests commit builds alone, and you see each new test fail for the reason its check gives before you write the code; a new test that already passes tests nothing, unless it guards behaviour that must stay.
- Test the class, not the instance. Where an acceptance check says every, each, any or never, or lists places, kinds or roles, list what it ranges over (each public path to the rule, sibling folders and kinds, states, success and refusal, both edges of a limit) and test each member the ticket puts in scope. In Minifactory, two of the four blocking findings that did not deserve a round were the next sibling of a case already fixed.
- A test that guards a fix is run on the code before the fix, in a worktree outside the repository with its own build folder; say in the **Done** comment that it fails there. Never weaken, loosen or remove an assertion to get green: a test that is wrong may be fixed, and the **Done** comment names it and says why.
- Commit and push at each step that has a result (NF-62): the tests, written and failing; the code that makes them pass; each fix of a review round; the default branch merged in. No more often: one commit per command is noise.
- A result worth recording is a **Progress** comment: tests written, the check green, a change outside the scope and why. Two to five comments for the whole ticket, not one per command.
- Run the repository's check locally before each push: its light check when `AGENTS.md` names one and the ticket's base is a delivery branch, its full check otherwise and before **Done** (landing.md, Two tiers of checks).
- Stay within the `Scope`. If the ticket needs more, do it, say why in a **Progress**, and name it in the **Done** comment.
- Write only your own records: the ticket, its documents and comments, the tickets you create. Never a project, an initiative or a pitch, and never `Product` or `Architecture`: the delta of your work is named at close and applied by `nf-land` after the merge (Close, step 4); if one is false for a reason your work did not cause, say so in the **Done** comment.
- Never edit the ticket's description: if its acceptance is wrong, that is a **Blocked**.
- Stop and ask only on the cases of `work.md`, When to stop and ask: a `Question` ticket that *blocks* this one if the question outlives the session, the comment **Blocked**, status `Human`. In `hitl` mode, do what does not depend on the named decision first, then stop the same way. For the rest, decide and note it in a **Progress**.
- **Deliverables.** A document the work produces (an analysis, a spec, a guide, notes) goes in the ticket's drive, or is added to the project's drive when it serves the whole delivery. From `${CLAUDE_PLUGIN_ROOT}/reference/templates/deliverable.md`, with its title prefix. Never edit a project or team document you did not create. It is never a file in the repository (METHOD principle 10). A file that is not text stays where it was made, never on the default branch; the document links to it by commit.
- A finding follows `work.md` (Findings). A defect in this ticket's own work (it breaks the riskiest invariant or an acceptance check, or lies in code this ticket added or changed) is fixed here while the budget allows, and named in a **Progress** or the **Done** comment: never a new ticket. Only a finding outside this ticket's own work, or one the review leaves non-blocking, becomes a ticket at once: search first that it does not exist (`list_issues` with `query`), then create it in `Triage`, with its kind, the description of `${CLAUDE_PLUGIN_ROOT}/reference/templates/ticket.md` (`source` = this ticket), *related to* this ticket, no project. Keep its identifier for the **Done** comment. Go on.

## End of a session that does not close the ticket

Reads nothing new. When the budget is spent, or the session must end: push what is committed, the comment **Handed over** (done, left, next, commit, time so far), status `Problem`. Do not start a new approach past the budget. The next session resumes from your `Next`.

## Review, only with a review label

Take the pull request out of draft and rewrite its body in the repository's template, saying what was verified and what was not and ticking only the checks really run (`work.md`, The pull request body), comment **Progress** saying the review is asked, set `In Review`, and follow `${CLAUDE_PLUGIN_ROOT}/reference/review.md`, read whole at this step: a fresh sub-agent (skill `nf-review`), or ask the orchestrator or the owner for a fresh session, with the ticket and the diff. Read its `Review` document. Its blocking findings are fixed here, in one second round at most on the same branch, tests first (each finding's `Proof of done`), each fix a **Progress** showing what the finding asks; the second round is reviewed by another fresh sub-agent, never the first reviewer resumed; the round counts in `Time`, with the `Cause` `review-loop`. Its non-blocking findings become tickets as above. Still `not_valid`: **Handed over**, status `Problem`, and the owner decides.

## Close

Each step names what it reads; a step that names nothing reads nothing new.

1. A ticket of Linear records only has no pull request: skip steps 1 to 3, and write `Pull request: none, Linear only` in **Done**. Otherwise push, and take the draft pull request opened at the start out of draft (if not done for the review): its body is rewritten in the repository's template, with the same rule (`work.md`, The pull request body): only the checks really run are ticked, and what was verified and what was not goes under the template's "How it was checked"; it links the ticket. A ticket started before NF-62 that has no pull request opens it now, with the same title and body.
2. Wait for CI when you can; read its state with `gh api` on the head commit.
3. List the files the pull request changes that are outside the `Areas` (`gh api repos/{owner}/{repo}/pulls/{n}/files`); each goes in the **Done** comment with why.
4. **Product and Architecture**: read `delta.md`, Product, architecture and the delta. Ask whether the work finished or changed a feature of `Product`, a glossary term, the status line, or a section of `Architecture`. If not, there is no `Updates` line. If so, write the entries (+ add, ~ change, - remove). Then stop there: the entries go in the `Updates` line of **Done**, with `Proof owed: <feature>` for a feature, and you never write `Product` or `Architecture` yourself. They are applied by `nf-land` after the merge into the default branch (`delta.md`, The delta): by the delivery's landing for **a ticket of a delivery**, and by `nf-land` on the ticket itself for **a standalone ticket**, once it is merged. The proof page is never made here: it is taken from the default branch after the landing's merge (`proof.md`, The feature proof). A choice between options is never part of the delta: it is a decision (`nf-decide`). The documents change after the merge, never at close and never while you work.
5. Read `work.md` section B, and go through checklist B line by line.
6. Read `telemetry.md`, Telemetry: the end of the Done comment, then, on the ticket: the link to the pull request, the comment **Done** with every acceptance check and its telemetry (the `Updates` line names the entries owed, and `Proof owed: <feature>`), status `Landing`: closed, not yet landed. Never `Done`: only `nf-land` sets it, once the work is on the default branch (`landing.md`, Landing a ticket). Read it back.
7. Run `nf-audit` on this ticket. Fix what it reports before you hand back.
8. Read `landing.md`, The merge rules and The landing. Merge only under those merge rules (into a delivery branch with the light tier green; into the default branch only for a standalone ticket, with the heavy tier green), and then comment **Merged**. A standalone ticket, once merged, is landed by `nf-land` (its delta applied, **Landed**, `Landing` to `Done`): run it on the ticket after the merge, or tell whoever merges that it waits for it. A ticket of a delivery stays `Landing` and is landed with its delivery.
9. **Last step: the session report.** Run `nf-session` for this session (role `coder`, the ticket, its pull request, `Areas`, `Budget`, round 1). It is also the last step of a session that ends with **Handed over** or **Blocked**, after the status is set, and of a session that stops without closing. `nf-session` also posts the **Points** comment of the ticket, since your session closes it (status `Landing`, step 6): that is its step 5, the unchanged output of `ticket-points`, and nothing you write. If a row of the ticket has `Active` `unknown` there is no **Points** comment and the **Session** comment says why. A session that closes a ticket after a review reports last: the reviewer's session ends first (`nf-review`), so that its row is among those the points are computed from. A ticket of Linear records only has no pull request: `nf-session` runs without `--pr`.

Tell the owner, or the orchestrator, in a few lines: done or not, the ticket and its pull request, what was checked, what remains.
