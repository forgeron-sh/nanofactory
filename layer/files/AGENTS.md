## Work method: Nanofactory

Work is planned and recorded in `work/` with the Nanofactory method: read `.nanofactory/METHOD.md` before a mission.

- Decisions in `work/decisions/` are the authority when `accepted`. Do not build on a `proposed` one. Only a human changes a decision's status.
- The next mission belongs to the `active` delivery of `work/plan.md`: the first `ready` one whose `depends_on` are all `done`.
- One agent runs a mission end to end (skill `nf-run`). It claims the mission by pushing its branch first; a branch that exists means the mission is taken. Past its `budget`, it stops with `problem`.
- A mission writes only its folder, the code, and the tickets it creates or closes. A finding becomes a ticket without a number in `work/tickets/triage/`; numbers are given when tickets are sorted (`nf-plan`).
- A second, fresh agent reviews only when the mission's `review` field names a trigger (`.nanofactory/review.md`).
- A choice between real options is a decision (`nf-decide`); if it needs measuring, a bench first (`nf-bench`).
- Stop and ask only in the cases of `.nanofactory/METHOD.md` section 6.
- Several missions at once: skill `nf-orchestrate`. An orchestrator merges alone only `afk` missions without review and with green CI; the owner merges the rest.
- Run `python3 .nanofactory/check.py` before pushing.
