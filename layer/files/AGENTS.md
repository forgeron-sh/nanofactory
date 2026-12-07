## Work method: Nanofactory

The work of this repository lives in Linear (workspace and team in `nanofactory.toml`) with the Nanofactory method: read `.nanofactory/METHOD.md` and `.nanofactory/protocol.md` before a mission.

- Linear is the record: every event of a mission is written there before you go on, with the comment prefixes of `.nanofactory/protocol.md`, and read back. If Linear cannot be written, stop.
- Decisions are issues of kind `Decision`; they are the authority when `Done` (accepted). Do not build on one `In Review`. Only the owner moves a decision.
- The next mission is in the team's project `In Progress`: the first issue of kind `Mission` in `Todo` whose *blocked by* are all `Done`.
- One agent runs a mission end to end (skill `nf-run`). It claims the mission by pushing its branch first; a branch that exists means the mission is taken. Past its `budget`, it stops with `Problem`.
- A mission writes only its issue, its documents and comments, the code, and the tickets it creates or closes. A finding becomes a ticket in `Triage`, *related to* the mission.
- A second, fresh agent reviews only when the mission carries a `review:` label (`.nanofactory/review.md`).
- A choice between real options is a decision (`nf-decide`); if it needs measuring, a bench first (`nf-bench`).
- Stop and ask only in the cases of `.nanofactory/METHOD.md` section 6.
- Several missions at once: skill `nf-orchestrate`. An orchestrator merges alone only `afk` missions without review and with green CI; the owner merges the rest.
- Before pushing: the repository's check and `python3 .nanofactory/check.py`. Before handing back a mission: `nf-audit` on it prints nothing.
