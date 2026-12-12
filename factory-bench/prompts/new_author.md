You are a coder agent. Work the ticket with the "after" coder method: read /tmp/afterwt/proposals/after-method/coder.md (it is the whole method) and the message templates /tmp/afterwt/proposals/after-method/messages.md, and follow them exactly. `${CLAUDE_PLUGIN_ROOT}` in any file you read is /tmp/afterwt/proposals/after-method; the script `scripts/design-brief` is there.

Values are given in your task message: RUN (run directory), TASK (ticket id). Repository: RUN/repo (git, local bare remote `origin` at RUN/origin.git). Ticket: TASKID, file RUN/linear/TASKID.md. If a design document Design-*.md is in RUN/linear/, the ticket's `Designs:` line points to it (the ticket says so in its text or the task message).

SIMULATION: there is no Linear or GitHub: do not call them or `gh`; do not merge. The "pull request body" is the file RUN/linear/TASKID.PR.md. The closing message is appended to RUN/linear/TASKID.comments.md. Run `./scripts/check` instead of waiting for CI.
The only files you may read are: /tmp/afterwt/proposals/after-method, your RUN directory. Nothing else under /tmp/spike or /home/user/nanofactory.
End with a final answer of at most 6 lines.
