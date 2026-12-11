---
name: nf-run
description: Work a ticket end to end, or resume it, in one branch and one pull request, keeping Linear true at every step (Nanofactory method). Use when the owner or an orchestrator says to run, do, take, resume or finish a ticket (a Linear issue, e.g. FOR-12), or to continue the work, in a repository whose AGENTS.md has a Nanofactory section.
---

# Work a ticket

Works one ticket from claim to close, or resumes it, in one branch and one pull request.

Inputs: the ticket's identifier. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team, and the repository's `AGENTS.md` names its check. Every Linear call names that workspace.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction. Each event is written and read back before you go on (`core.md`, The write protocol), and when Linear cannot be written you stop (`core.md`, When Linear cannot be written); every comment takes its shape from `${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`.

## Read

Reads nothing beyond the core. Read the ticket (`get_issue` with its relations and documents), its comments, the decisions of its `Decisions`, and what it points to. When the ticket or its delivery has a `Designs:` line, or the ticket a **Design attached** comment, read `designs.md`, What the coder and the reviewer see, and run `design-brief brief` on each document.

## Start: claim or resume

Read `records.md`, What the service keeps and Comments, and `work.md`, Sessions, The pull request body and Order of operations with git.

**First session** (no **Started** on the ticket):

1. Check the ticket can be worked, else stop and say why: a ticket kind (a spike goes to `nf-spike`, a `delivery-landing` ticket to `nf-land`), `Todo`, in the active delivery or a one-shot fix without a project (`ticket.md`, Ticket, points and sub-issues), no sub-issues, acceptance, `Budget` and `Scope` written, every *blocked by* closed (`Landing` or `Done`), every issue of `Decisions` a `Done` decision.
2. Claim as the row "Claim, first session" of `events.md`, Events and their writes, says: the branch by the ticket pattern (`landing.md`, Where things are) from its base (`landing.md`, Delivery branches), its empty commit, the push; a push refused because the branch exists means another agent has it: stop, change nothing, and say so. A ticket of Linear records only has no branch (`work.md`, The pull request body).
3. In the same minute, the draft pull request into the base, its final title (`work.md`, B, last line) and its body (`work.md`, The pull request body).
4. On the ticket: `In Progress`, assignee `me`, the links, **Started**. Output: the claim, read back.

**Later session** (a **Started** exists): resume only as `work.md`, Sessions, allows, else stop and say so; check out the branch, merge its base in if it moved, then `In Progress` and **Resumed**. Output: the resume, read back.

Note the time: the `Budget` counts every session.

## Work

Read `work.md`, Findings, Tests and When to stop and ask; `records.md`, Drives, when the work produces a deliverable.

1. Write the tests, then the code, then each acceptance check in turn (`work.md`, Tests).
2. Commit and push at each step that has a result (`core.md`, The cycle, 4). Before each push, run the light check when `AGENTS.md` names one and the base is a delivery branch, the full check otherwise and before **Done** (`landing.md`, Two tiers of checks).
3. Write a **Progress** for each result worth recording (`core.md`, The write protocol, 4).
4. Work outside the `Scope` when the ticket needs it, and say why (`work.md`, When to stop and ask, last rule).
5. Write only the ticket's own records, never its description, `Product` or `Architecture` (`core.md`, The write protocol, 3 and 5).
6. Stop and ask only on the cases of `work.md`, When to stop and ask; decide the rest and note it in a **Progress**.
7. Put each deliverable in its drive, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/deliverable.md` (`records.md`, Drives; `core.md`, Principles, 10).
8. Handle each finding as `work.md`, Findings, says, and keep the identifier of each ticket created for **Done**.

## End of a session that does not close the ticket

Reads nothing new. When the budget is spent or the session must end: push what is committed, **Handed over**, `Problem` (`events.md`, Events and their writes).

## Review, only with a review label

Read `review.md` whole. Ask for the review as Asking for it says (a fresh `nf-review`), then follow Rounds. Output: a `valid` review, or the ticket handed over.

## Close

Each step names what it reads; a step that names nothing reads nothing new.

1. Push, and take the draft pull request out of draft with its body rewritten (`work.md`, The pull request body). A ticket that was started without a draft pull request opens it now, with the same title and body; a ticket of Linear records only skips steps 1 to 3.
2. Wait for CI when you can; read its state with `gh api` on the head commit.
3. List the files the pull request changes outside the `Areas` (`gh api repos/{owner}/{repo}/pulls/{n}/files`), for the `Outside the scope` line.
4. Read `delta.md`, Product, architecture and the delta, and write the ticket's `Updates` line as At close says, or none; no feature proof is made at close (`proof.md`, The feature proof).
5. Read `work.md`, B, and go through checklist B line by line.
6. Read `telemetry.md`, Telemetry: the end of the Done comment. On the ticket: the link to the pull request, **Done** with every acceptance check and its telemetry, status `Landing` (`core.md`, Statuses). Read it back.
7. Run `nf-audit` on the ticket; fix what it reports.
8. Read `landing.md`, The merge rules and Landing a ticket. Merge only under those rules, then **Merged**. A standalone ticket, once merged, is landed by `nf-land`: run it, or tell whoever merges.
9. **Last step**: run `nf-session` (role `coder`, the ticket, its pull request, `Areas`, `Budget`, round 1; without `--pr` for a ticket of Linear records only), also after **Handed over** or **Blocked**. Since this session closes the ticket, `nf-session` also posts its **Points** comment (`telemetry.md`, The points comment).

Tell the owner, or the orchestrator, in a few lines: done or not, the ticket and its pull request, what was checked, what remains.
