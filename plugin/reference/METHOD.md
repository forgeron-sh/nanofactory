# Nanofactory: the method

Nanofactory is a work method for a repository built by an owner and agents. The work lives in **Linear**; git holds only the code. There is no CLI and no server: the agent reads and writes Linear through its connector, and follows a written protocol so that Linear is always true.

The method aims for short rounds with agents working in parallel: small tickets, each one branch and one pull request, closed as soon as its acceptance holds. It keeps rigour where it pays: written decisions, tickets with runnable acceptance, measured choices (the bench), an independent review of risky tickets only, and a record that is never behind the work.

Part of the `nanofactory` Claude Code plugin; the paths in this file are relative to its folder, the plugin's `reference/`. A repository keeps none of these files, only a section of its `AGENTS.md` (`setup.md`, Where things are); the method changes in `forgeronsh/nanofactory`, and a repository gets it by updating the plugin.

## The files of the reference

- `core.md`: the principles, the entities and where they live, the labels, the `## Details` fields, the statuses, the owner-only moves, the cycle, the binding rules of the write protocol, and how work is written and sized.
- `records.md`: how Linear keeps what is written, the shape and kinds of comments, the drives and document titles, the system projects.
- `ticket.md`: the ticket contract, one-shot and standalone tickets, planned points, sub-issues, splitting, review triggers, ticket due dates and checklist A.
- `work.md`: findings, sessions, the pull request body, stopping to ask, the order of operations with git, and checklist B.
- `events.md`: each event of the protocol and what it writes, in order.
- `delta.md`: the `Product` and `Architecture` documents, the delta of a decision and of a ticket, and features.
- `landing.md`: orchestration, delivery branches, parallel runs, the two tiers of checks, the merge rules and the landing.
- `proof.md`: the proof of a delivery, an initiative and a feature, its evidence and the `Deliveries` index.
- `delivery.md`: initiatives, pitches, deliveries, their types, milestones and releases, the summaries, and checklists D, E and F.
- `design-gate.md`: the `Design` milestone, the design gate and its delegation.
- `designs.md`: the `Design` documents that frame a result, how one is attached, also afterwards, and what the coder and the reviewer read of it.
- `dates-updates.md`: the dates of tickets, deliveries and initiatives, commitments, updates and statuses.
- `decide.md`: decisions, research documents, studies, spikes and benches, and checklist C.
- `review.md`: the targeted review, for its author.
- `reviewer.md`: the targeted review, for its reviewer, and the `Review` document.
- `telemetry.md`: the end of the Done comment, the session report, the points comment, planned and measured points.
- `reports.md`: productivity, the wrap-up, its formulas, Health, the working calendar, and the names not to use.
- `snapshot.md`: the planning snapshot and what the scripts compute from it.
- `audit.md`: the checks and the audit rules.
- `setup.md`: the section of a repository's `AGENTS.md`, the `Configuration` document and the views.
- `writing.md`: how the files of this reference and the skills are written, and how a rewrite is checked for drift.
- `notes.md`: the sources the writing rules come from; no skill reads it.
- `templates/`: the templates of issues, documents, comments and pages.

The migrations from one version of the method to the next are not in this reference: the skill `nf-migrate` holds them in its own folder and is the only one to read them.
