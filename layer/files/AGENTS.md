## Work method: Nanofactory

The work of this repository lives in Linear (workspace and team in `nanofactory.toml`) with the Nanofactory method: read `.nanofactory/METHOD.md` and `.nanofactory/protocol.md` before working a ticket.

- Linear is the record: every event of a ticket is written there before you go on, as a comment shaped by `.nanofactory/templates/comments.md` (**Started**, **Progress**, **Blocked**, **Handed over**, **Done** …), and read back. If Linear cannot be written, stop.
- Decisions are issues of kind `Decision`; they are the authority when `Done` (accepted). Do not build on one `In Review`. Only the owner moves a decision.
- The ticket is the unit of work: what to do, its acceptance, its budget and its scope; one ticket, one branch, one pull request. The delivery (the team's project `In Progress`) is the milestone. The next ticket is the first of that project in `Todo` whose *blocked by* are all `Done` and that has no branch yet. Issues are named by their Linear identifier only.
- One agent at a time works a ticket (skill `nf-run`), over one or more sessions. The first claims it by pushing its branch; a branch that exists means the ticket is taken; a later session resumes from the last **Handed over**. Past its `budget`, it stops with `Problem`.
- Working a ticket writes only that ticket, its documents and comments, the code, and the tickets it creates. A finding becomes a ticket in `Triage`, *related to* the ticket being worked.
- A second, fresh agent reviews only when the ticket carries a `review:` label (`.nanofactory/review.md`).
- A choice between real options is a decision (`nf-decide`); if it needs measuring, a bench first (`nf-bench`).
- Stop and ask only in the cases of `.nanofactory/METHOD.md` section 6.
- Several tickets at once: skill `nf-orchestrate`. An orchestrator merges alone only `afk` tickets without review, with green CI and within their scope; the owner merges the rest.
- Before pushing: the repository's check and `python3 .nanofactory/check.py`. Before handing back a ticket: `nf-audit` on it prints nothing.
