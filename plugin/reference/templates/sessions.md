<!-- Template of the day's Sessions document: one document per day, in the drive of the team's `Sessions` system
     project (METHOD section 3, System projects, and section 8, The session report; protocol section 3a).
     Title: `Sessions · YYYY-MM-DD`, the day of the session's start, UTC. `nf-session` creates the document with this
     body when the day's has none, then only appends rows (save_document with a patch: append, or insert after the
     header row), never rewrites the table: agents run in parallel.
     Each row is the output of `session-facts --format row`, unchanged. Columns in this order, no cell empty
     (`unknown` when the script found no marker):
     Start: UTC date and time of the first model call. Role: coder, reviewer or planner. Ticket: NF-70.
     Model: the model that served the session. Duration: `min` and `s`. Calls: model calls. Generated: output tokens.
     Cache: share of input re-read from cache. Errors: tool errors. Refusals: permission refusals.
     Compactions: context compactions. Red CI: commits of the pull request with a failed `ci-ok`.
     Unknown: how many figures of the report are `unknown`. Fingerprint: the one of the Session comment of the same
     session, which links the row to its comment. No figure here comes from the agent. -->
## Sessions · YYYY-MM-DD

| Start | Role | Ticket | Model | Duration | Calls | Generated | Cache | Errors | Refusals | Compactions | Red CI | Unknown | Fingerprint |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
