# Events

## Events and their writes

Each event is written to Linear in the step it happens, in this order (`core.md`, The write protocol).

| Event | Writes, in this order |
| --- | --- |
| Ticket made ready (`nf-next`) | description from `templates/ticket.md` with acceptance, budget and scope; project, `Mode` and review labels, *blocked by*, due date; status `Todo` |
| Claim, first session (`nf-run`) | push the branch, made from its delivery's branch (from the default branch for a standalone ticket), with its empty commit `chore: start FOR-12`; open the draft pull request into that branch, its body in the repository's template (`work.md`, The pull request body); then, on the ticket: status `In Progress`, assignee, links to the branch and the pull request, comment **Started**. A ticket of Linear records only has no branch and no pull request |
| Resume, later session (`nf-run`) | check out the branch; then, on the ticket: status `In Progress`, comment **Resumed** |
| A result worth recording, or a change outside the scope | comment **Progress** |
| A deliverable is produced | a document from `templates/deliverable.md` in the drive it belongs to (the ticket's, or added to the project's); cited later in the **Done** comment |
| A finding becomes a ticket (`work.md`, Findings) | new issue in `Triage`: ticket kind, description from `templates/ticket.md`, *related to* the ticket being worked, no project |
| Stop on a question | a `Question` ticket that *blocks* the ticket if the question outlives the session; comment **Blocked**; status `Human` |
| Session ends, ticket not closed | push what is committed; comment **Handed over**; status `Problem` |
| Review asked | pull request out of draft, its body rewritten; comment **Progress** saying the review is asked; status `In Review` |
| Review written (`nf-review`) | the `Review` document of the ticket; nothing else |
| End of a session (`nf-session`, last step of `nf-run`, `nf-review`, `nf-plan`) | on the ticket, the comment **Session**; then, in the drive of the `Sessions` system project (created when missing: name `Sessions`, label `system`, no date, no issue), the session's row appended to the document `Sessions · YYYY-MM-DD` (created from `templates/sessions.md` when missing); each read back |
| Close | pull request out of draft if it still is, its body rewritten; comment **Done**; status `Landing` (only the landing ticket closes into `Done`) |
| Merge | comment **Merged** |
| The owner starts a delivery (`nf-plan`, `landing.md`, Delivery branches) | after the owner's move: push `delivery/P-FOR-3-<slug>` with its empty commit `chore: start P-FOR-3`; open the draft delivery pull request into the default branch; create the landing ticket (kind `Task`, label `delivery-landing`, *blocked by* every other ticket of the delivery, in its last milestone) if it is missing; the project update **Started** naming the branch and the pull request |
| The owner starts the landing (delivery pull request out of draft) | the project update **Landing** (`nf-plan` or `nf-orchestrate`) |
| Landing claimed or resumed (`nf-land`) | no branch pushed: check out the delivery branch; on the landing ticket: status `In Progress`, assignee, links to the branch and the delivery pull request, comment **Started** or **Resumed** |
| Landing merged (`nf-land`, or the owner for a reviewed landing) | the merge first; then **Merged** on the landing ticket; then, on the default branch at the merge commit: the owed deltas applied with **Delta applied** on each ticket that owed one, the proofs, **Landed** on each ticket of the delivery and its status `Done`, the delivery's end as in the delivery row below; **Done** on the landing ticket with its `Late finds` line; status `Done` |
| A standalone ticket merged into the default branch, landed (`nf-land`) | **Merged** on the ticket if it is missing; on the default branch at its merge commit, its owed delta applied with `patch` and read back, comment **Delta applied**; comment **Landed**; status `Done` |
| Pull request closed without merge | comment **Handed over** with the reason; status `Problem` |
| Question answered | the answer where it binds; comment **Answered**; status `Done` |
| Spike framed (`nf-spike`) | issue of kind `Spike`, description from `templates/spike.md` with question, baseline, criteria and budget; project, `Mode`; status `Todo`, or `Human` while the owner approves the criteria of a `hitl` spike |
| Spike claimed, worked, handed over | as a ticket's claim, progress and hand-over, on the branch `spike/<ID>-slug` |
| Spike closed (`nf-spike`) | the `Research: ...` document in the drive of the spike's project; its `Verdict` label; for a `conditional` verdict, one ticket in `Triage` or one proposed decision per condition, *related to* the spike; comment **Done** with its `Verdict` and `Research` lines; status `Done` |
| A date moved (any role) | the new date; on a ticket, a **Progress** comment with the old date, the new one and why; on a delivery or an initiative, an update that says the same |
| Decision proposed (`nf-decide`) | issue of kind `Decision`, description from `templates/decision.md`, status `In Review` |
| Decision accepted by the owner | planning applies its delta to `Product` or `Architecture`, then comments **Delta applied** on the decision |
| A ticket's work changes what `Product` or `Architecture` says (`nf-run`, Close) | the **Done** has its `Updates` line with the entries owed, and `Proof owed: <feature>` when a feature was finished or changed; nothing is written in `Product` or `Architecture` until the work lands (`delta.md`, At close) |
| A feature proof is made (`nf-land`, after the landing's merge) | the page from `templates/feature-proof.html`, made on the default branch at a named commit, published where `Configuration` says; its link, commit and date in the `Proof` cell of the feature's row |
| Delivery or initiative event (`nf-plan`; completed: `nf-land`): planned, started, progress, health changed, paused, landing, completed, canceled | the update of the project and, where `dates-updates.md`, Updates and statuses, says, of its initiative, from `templates/updates.md`, with its health; the statuses of the same row set in the same step. At the end of a delivery: every item of its **Updates** line applied and its owed feature proofs made; the proofs rerun on the default branch at a named commit; the proof page published where `Configuration` says; the `Delivery summary`, whose first line links it and whose `Updates` section keeps the result; its line in the team's `Deliveries` index; then, if the delivery produced research, its line in the team's `Research` index. At the end of an initiative: its proof page, the `Initiative summary` whose first line links it, and its line in the `Deliveries` index (`proof.md`, The proof) |
| A wrap-up (`nf-wrapup`, every working day or on request) | the page published where `Configuration` says; the `Wrap-ups` system project when missing (name `Wrap-ups`, label `system`, no date, no issue); in its drive, the wrap-up's document from `templates/wrapup-document.md`, whose first line links the page, then one row at the top of the table of its `Wrap-ups` index (created from `templates/wrapups.md` when missing), each read back; nothing else is written in Linear |
| A health report on request (`nf-health`) | the page published where `Configuration` says; nothing is written in Linear |
