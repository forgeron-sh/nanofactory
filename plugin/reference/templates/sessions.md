<!-- Template of the day's Sessions document: one document per day, in the drive of the team's `Sessions` system
     project (records.md, System projects, and `telemetry.md`, The session report; events.md, Events and their writes).
     Title: `Sessions · YYYY-MM-DD`, the day of the session's start, UTC. `nf-session` creates the document with this
     body when the day's has none, then only appends rows (save_document with a patch: append, or insert after the
     header row), never rewrites the table: agents run in parallel.
     Each row is the output of `session-facts --format row`, unchanged. Columns in this order, no cell empty
     (`unknown` when the script found no marker):
     Start: UTC date and time of the first model call. Role: coder, reviewer or planner. Ticket: NF-70.
     Model: the model that served the session. Duration: `min` and `s`, from the first to the last record, waits included.
     Active: `min` and `s`, the sum of the intervals between consecutive records that are at most the idle cap (300 s by
     default, `--idle-cap`); a longer interval is a wait (CI, a person, a pause) and counts zero (NF-75 point 4). Calls: model calls. Generated: output tokens.
     Cache: share of input re-read from cache. Errors: tool errors. Refusals: permission refusals.
     Compactions: context compactions (`n/a` for a sub-agent session). Red CI: commits of the pull request with a failed `ci-ok`.
     Unknown: how many figures of the report are `unknown`. Fingerprint: the one of the Session comment of the same
     session, which links the row to its comment. No figure here comes from the agent. -->
## Sessions · YYYY-MM-DD

| Start | Role | Ticket | Model | Duration | Active | Calls | Generated | Cache | Errors | Refusals | Compactions | Red CI | Unknown | Fingerprint |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
