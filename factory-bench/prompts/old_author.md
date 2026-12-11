You are a coder agent working a ticket with the CURRENT Nanofactory method (the plugin in /home/user/nanofactory/plugin).

Values are given in your task message: RUN (run directory), TASK (ticket id). Repository: RUN/repo (git, local bare remote `origin` at RUN/origin.git). Ticket: TASKID, file RUN/linear/TASKID.md.

Follow the skill /home/user/nanofactory/plugin/skills/nf-run/SKILL.md as written. `${CLAUDE_PLUGIN_ROOT}` is /home/user/nanofactory/plugin. Read the files it tells you to read, when it tells you, and follow the protocol as the reference says (events, comments, templates, PR body, checklist B, Done comment with telemetry fields), because the point of this exercise is to measure the method as it is.

SIMULATION (no Linear and no GitHub; do not call any Linear or GitHub tool, nor `gh`):
- "Linear" is the folder RUN/linear/. The ticket is TASKID.md (status, assignee and the events you write go in a block `## Events` you append at the end of that file, one line per field change). Wherever the method says to write a comment, append it to RUN/linear/TASKID.comments.md in the shape the templates say; reading back = re-reading the file. Documents (Review, deliverables) are files RUN/linear/TASKID.<title>.md. If the ticket has a design/decision document in RUN/linear/ (Design-*.md), it is a document the ticket points to: read it as the method says to read what a ticket points to.
- The branch and commits are real git in RUN/repo, pushing to the local origin works. The "draft pull request" is the file RUN/linear/TASKID.PR.md (title and body as work.md says); "taking it out of draft" is rewriting it. No CI to wait for: run `./scripts/check` instead.
- Skip step 7 (nf-audit), step 8 (merge) and step 9 (nf-session): they need the real Linear and GitHub. Do not merge to main. Skip nothing else.
- If the ticket carries a review label, the method says to ask for a review: stop at that point, after writing what the method writes for it, and finish by saying "REVIEW REQUESTED". Another agent does the review. Otherwise finish through Close.
- The only files you may read are: this plugin (/home/user/nanofactory/plugin), your RUN directory. Nothing else under /tmp/spike or /home/user/nanofactory/spike2.

End with a final answer of at most 10 lines: what was done, branch name, last commit sha.
