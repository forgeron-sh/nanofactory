---
name: nf-land
description: Land a delivery on the default branch through its landing ticket - merge the default branch into the delivery branch and resolve the conflicts, loop on the heavy tier until it is green, merge the delivery, then apply the deltas owed, make the proofs, mark each ticket Landed and close the delivery; or land a standalone ticket after its merge (Nanofactory method). Use when the owner or an orchestrator says to land a delivery (a project, e.g. P-FOR-3) or to run its landing ticket, once the owner has taken the delivery pull request out of draft, or to land a standalone ticket (e.g. FOR-12) merged into the default branch.
---

# Land a delivery

Works a delivery's landing ticket: puts the delivery on the default branch and writes the end of the delivery. Its second use lands a standalone ticket after its merge (at the end).

Inputs: the landing ticket, or the delivery's project, or the standalone ticket. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team, and the repository's checks: its full check is the heavy tier.

Read `${CLAUDE_PLUGIN_ROOT}/reference/core.md` once, at the start. Each step below names the other files and sections of the reference it reads, at that step; read no other part of the reference, and a section already read in this session is not read again. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction. Before the first write of the session to Linear, read `records.md`, What the service keeps and Comments. The landing ticket is worked like any ticket (`nf-run`: claim, comments, budget, review, session report), with the differences of `landing.md`, The landing, and it writes the records of the end of the delivery, which only it and planning write; every comment follows `${CLAUDE_PLUGIN_ROOT}/reference/templates/comments.md`.

## Read

Read `landing.md`, The landing (for this and every later step). Read the landing ticket and its comments; the project (`get_project` with milestones and resources), its exit criteria and **Updates** line; every ticket of the delivery with its **Done** (`Updates`, `Proof owed`, `Deliverables`, `Not verified`); the decisions it applies; the delivery pull request (`gh api`); and, for the conflicts, the deliveries landed on the default branch since the delivery branch last merged it, with their tickets and decisions.

## Start

Read `landing.md`, Order of operations with git, and `work.md`, Order of operations with git.

1. Check, else stop and say why: the ticket has `delivery-landing` and is `Todo`, or `Problem` with **Handed over** last; every other ticket of the delivery is `Landing` and merged into the delivery branch; the delivery pull request is out of draft (never take it out yourself: `core.md`, Owner-only moves); no other landing ticket of the team is in flight (The landing).
2. Check out the delivery branch, pushing nothing. On the ticket: `In Progress`, assignee `me`, the links, **Started** (`Branch: delivery/P-FOR-3-slug`) or **Resumed** (`events.md`, Events and their writes). Read it back. Note the time.

## Merge the default branch in

Read `work.md`, When to stop and ask, and `ticket.md`, Review triggers.

1. Merge the default branch into the delivery branch; with no conflict, push.
2. Resolve each conflict alone only where The landing allows it.
3. A conflict where both deliveries cannot hold is a design choice: a decision (`nf-decide`, *related to* the landing ticket and both deliveries), **Blocked** naming it, `Human` (The landing).
4. After a conflict resolved in code, add `review:merge` with a **Progress** naming the files and why. Push the merge.

## The heavy tier, until it is green

Read `landing.md`, Two tiers of checks, and, when a failure needs a new ticket, `ticket.md`, Writing it.

1. Run the full check locally, then read the heavy tier of the delivery pull request on its head (`gh api` on the check runs).
2. Fix a failure within the delivery's scope and budget: commit, push, a **Progress** naming the gate, the failure and the commit. Note each failure for `Late finds` (`telemetry.md`, Telemetry: the end of the Done comment).
3. A failure that needs new work beyond making an acceptance hold, or a security trade-off (The landing): a ticket of kind `Defect` from `${CLAUDE_PLUGIN_ROOT}/reference/templates/ticket.md`, made ready by `nf-next` or left to planning, then as The landing says, the **Handed over** naming it.
4. Loop until green. Past the budget: **Handed over**, `Problem`.

## Review, only with review:merge

Read `review.md` whole. Ask for a fresh `nf-review` on the landing ticket and the delivery pull request (Asking for it); its riskiest invariant is in When. Fix its blocking findings as Rounds says; the merge is then the owner's (`landing.md`, The merge rules).

## Merge the delivery

Read `landing.md`, The merge rules, and `work.md`, The pull request body. When the merge rules let you merge: rewrite the delivery pull request's body (The pull request body), squash-merge it (`gh api -X PUT repos/{owner}/{repo}/pulls/{n}/merge -f merge_method=squash`), comment **Merged** with the merge commit, and read the CI of the default branch on that commit (`landing.md`, Running tickets in parallel, main must be green).

## After the merge: the end of the delivery

Everything below is done on the default branch at the landing's merge commit (`landing.md`, Order of operations with git), the version and changelog included (The landing).

### Make a feature proof

Read `proof.md`, The proof and The feature proof. For each feature named by a `Proof owed`, and each row of `Product` whose `Proof` is `owed` or older than a merged ticket whose **Done** `Updates` line names the feature (audit F2):

1. Read `Configuration` for where and in which language (The page).
2. Rerun the captures and the tests at the merge commit, with the modules of the feature's kind (The feature proof; The evidence), converted by `python3 ${CLAUDE_PLUGIN_ROOT}/reference/ansi2html.py`.
3. Build the page from `${CLAUDE_PLUGIN_ROOT}/reference/templates/feature-proof.html`, its history from the **Done** and **Merged** comments and the delivery proof pages.
4. Check it and publish it (The page).
5. Write its link, commit and date in the feature's `Proof` cell (`delta.md`, Features), with `patch`, read back.

### Close the delivery

1. **The deltas owed.** Read `delta.md`, Product, architecture and the delta, and `landing.md`, Landing a ticket. Apply each ticket's `Updates` entries and comment **Delta applied** (Applying a ticket's delta); then **Landed** on every ticket but the landing ticket, and move it to `Done` (Landing a ticket). Check each exit criterion with evidence, the **Updates** line item by item, and make what is still owed (`proof.md`, The proof: the end of a delivery or an initiative, Updates first). For a `Study`, each question is answered (`decide.md`, The study).
2. Read `snapshot.md`, The planning snapshot, and `telemetry.md`, Telemetry: the end of the Done comment. Take the delivery's planned and measured points from `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/velocity --snapshot <file>` on a snapshot of the team; a figure that is not estimable stays so. Read the telemetry of its tickets and of the team's one-shot fixes closed since the last delivery ended; a repeated cause is a proposed decision (`nf-decide`).
3. Reads nothing new. Run `nf-audit` on the team; fix what it reports, or list it for the owner.
4. Read `records.md`, Drives, and `proof.md`, The proof (for this step and the next). Gather the drive: move the deliverables that outlive the delivery (Drives); `Research: ...` documents stay in the project's drive (`decide.md`, Research: studies, spikes and benches).
5. **The proof.** Reads what step 4 named. Rerun each exit criterion's proof at the merge commit (The evidence), build the page from `${CLAUDE_PLUGIN_ROOT}/reference/templates/proof.html` (The page), check it and publish it. Write the `Delivery summary` from `${CLAUDE_PLUGIN_ROOT}/reference/templates/delivery-summary.md`, its first line linking the page, which carries nothing the summary lacks, with the points of step 2 in its details and its `Updates` section listing the **Updates** line item by item with the proof pages linked (for a `Study`, its questions answered, and the version it was released in once the owner has released it), and in the same step the delivery's line in the `Deliveries` index (`${CLAUDE_PLUGIN_ROOT}/reference/templates/deliveries-index.md`) and, when it produced research, in the `Research` index (`${CLAUDE_PLUGIN_ROOT}/reference/templates/research-index.md`), creating an index that is missing.
6. Read `dates-updates.md`, Dates and Updates and statuses. Write the **Completed** update and set the project `Completed`, then the initiative's **Delivery completed** (Updates and statuses); when the last three deliveries of the team all missed, or beat, their target date by more than a working day, propose a decision on the defaults of `dates-updates.md`, Dates, yourself (`nf-decide`); give `Current` if the measure moved, with its source; when this was the initiative's last delivery and its outcome is reached, propose its **Completed** to the owner.
7. Reads nothing new. Ask `nf-plan` to sort the triage and propose the next delivery; you do not plan.

## Close

Reads nothing new.

1. The landing ticket's **Done**: what landed, how the conflicts were resolved, each exit criterion and how it holds, the pull request and its merge commit, `Late finds`, the `Updates` applied with the proofs made, `Time` and `Cause` (`telemetry.md`, Telemetry: the end of the Done comment). Status `Done`. Read it back.
2. Run `nf-audit` on the landing ticket and on the team (L1 to L4 among its rules); fix what it reports before you hand back.
3. **Last step**: run `nf-session` (role `coder`, the landing ticket, the delivery pull request, its `Areas`, `Budget`, round 1).

Tell the owner, or the orchestrator, in a few lines: landed or not, the merge commit, the proof page, the late finds, and what waits on them.

## Land a standalone ticket

Read `landing.md`, The landing and Landing a ticket, and `delta.md`, Product, architecture and the delta, at the start; the steps below read nothing else. Its session needs no claim: the ticket is closed, and its delta is all that is left.

1. Check: the ticket has no project, is `Landing` with its **Done**, and its pull request is merged into the default branch, or its **Done** says `Pull request: none, Linear only`. Not merged, or **Landed** already: stop and say so.
2. Write **Merged** if it is missing (by whom, the pull request, the merge commit).
3. At its merge commit, apply its `Updates` entries and comment **Delta applied** (Applying a ticket's delta); no `Updates` line, nothing to apply. It owes no proof.
4. Comment **Landed** and move it to `Done`, within a working day of its merge (Landing a ticket). Read it back.
5. Run `nf-audit` on the ticket, then `nf-session` (role `coder`, the ticket, its pull request).
