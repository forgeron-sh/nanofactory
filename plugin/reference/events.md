# Events

## Events and their writes

Each event is written to Linear in the step it happens, in this order (`core.md`, The write protocol). Where a row points to a section, that section holds the writes and their order.

| Event | Writes, in this order |
| --- | --- |
| Ticket made ready (`nf-next`) | description from `templates/ticket.md` with acceptance, budget and scope; project, `Mode` and review labels, *blocked by*, due date; status `Todo` |
| Claim, first session (`nf-run`) | push the branch, made from its delivery's branch (from the default branch for a standalone ticket), with its empty commit `chore: start FOR-12`; open the draft pull request into that branch, its body in the repository's template (`work.md`, The pull request body); then, on the ticket: status `In Progress`, assignee, links to the branch and the pull request, comment **Started**. A ticket of Linear records only has no branch and no pull request |
| Resume, later session (`nf-run`) | check out the branch; then, on the ticket: status `In Progress`, comment **Resumed** |
| A result worth recording, or a change outside the scope | comment **Progress** |
| A deliverable is produced | a document from `templates/deliverable.md` in the drive it belongs to (the ticket's, or added to the project's); cited later in the **Done** comment |
| A finding becomes a ticket | `work.md`, Findings |
| Stop on a question | `work.md`, When to stop and ask |
| Session ends, ticket not closed | push what is committed; comment **Handed over**; status `Problem` |
| Review asked | `review.md`, Asking for it |
| Review written (`nf-review`) | the `Review` document of the ticket; nothing else |
| End of a session (`nf-session`) | `telemetry.md`, The session report: the comment **Session**, then the row; each read back |
| Close | pull request out of draft if it still is, its body rewritten; comment **Done**; status `Landing` (only the landing ticket closes into `Done`) |
| Merge | `landing.md`, The merge rules |
| The owner starts a delivery (`nf-plan`) | after the owner's move: the branch and the draft delivery pull request (`landing.md`, Delivery branches); the landing ticket if it is missing (`landing.md`, The landing); the project update **Started** naming the branch and the pull request |
| The owner starts the landing (delivery pull request out of draft) | `dates-updates.md`, Updates and statuses (`nf-plan` or `nf-orchestrate`) |
| Landing claimed or resumed (`nf-land`) | no branch pushed: check out the delivery branch; on the landing ticket: status `In Progress`, assignee, links to the branch and the delivery pull request, comment **Started** or **Resumed** |
| Landing merged (`nf-land`, or the owner for a reviewed landing) | the merge, then **Merged** on the landing ticket (`work.md`, Order of operations with git); then the end of the delivery (`landing.md`, The landing); then **Done** on the landing ticket with its `Late finds` line, status `Done` |
| A standalone ticket landed (`nf-land`) | `landing.md`, Landing a ticket |
| Pull request closed without merge | comment **Handed over** with the reason; status `Problem` |
| Question answered | the answer where it binds; comment **Answered**; status `Done` |
| Spike framed (`nf-spike`) | issue of kind `Spike`, description from `templates/spike.md` with question, baseline, criteria and budget; project, `Mode`; status `Todo`, or `Human` while the owner approves the criteria of a `hitl` spike |
| Spike claimed, worked, handed over, closed | `decide.md`, Research: studies, spikes and benches (The spike); at close, status `Done` |
| A date moved (any role) | `dates-updates.md`, Dates |
| Decision proposed (`nf-decide`) | issue of kind `Decision`, description from `templates/decision.md`, status `In Review` |
| Decision accepted by the owner | `delta.md`, Product, architecture and the delta |
| A ticket's work changes what `Product` or `Architecture` says | `delta.md`, Product, architecture and the delta (At close) |
| A feature proof is made | `proof.md`, The feature proof |
| Delivery or initiative event: planned, started, progress, health changed, paused, landing, completed, canceled | `dates-updates.md`, Updates and statuses; at the end of a delivery or an initiative, `proof.md`, The proof, and the `Research` index line (`decide.md`, Research: studies, spikes and benches) |
| A wrap-up (`nf-wrapup`, every working day or on request) | the page published where `Configuration` says; the `Wrap-ups` system project when missing; in its drive, the wrap-up's document from `templates/wrapup-document.md`, whose first line links the page, then one row at the top of the table of its `Wrap-ups` index (created from `templates/wrapups.md` when missing), each read back; nothing else is written in Linear (`reports.md`, Milestones, productivity, the wrap-up and Health) |
| A health report (`nf-health`) | the page published where `Configuration` says; nothing is written in Linear |
