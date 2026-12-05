## Work method: Nanofactory

Work is planned and recorded in `work/` with the Nanofactory method: read `.nanofactory/METHOD.md` before a mission.

- Decisions in `work/decisions/` are the authority when `accepted`. Do not build on a `proposed` one. Only a human changes a decision's status.
- The next mission is the first `ready` one of the active initiative in `work/roadmap.md` whose `depends_on` are all `done`.
- One agent runs a mission end to end (skill `nf-run`). A second, fresh agent reviews only when the mission's `review` field names a trigger (`.nanofactory/review.md`).
- Stop and ask only in the cases of `.nanofactory/METHOD.md` section 5.
- Status, report and the line in `work/log.md` go in the same pull request as the code.
- Non-blocking findings go to `work/inbox.md`.
