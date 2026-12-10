---
name: nf-session
description: End an agent session with its measured report (Nanofactory method) - run session-facts, add a brief, post the Session comment on the ticket and append the row to the day's Sessions document. Use as the last step of nf-run, nf-review and nf-plan, or when asked to report a session.
---

# Report the session

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` section 8 (The session report) and `${CLAUDE_PLUGIN_ROOT}/reference/protocol.md` (the **Session** comment, and the Sessions document) first if they are not in context. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team. Every Linear call names that workspace.

The figures of the report are measured by `${CLAUDE_PLUGIN_ROOT}/scripts/session-facts`, from the transcript and GitHub. You write none of them, correct none, and add none: the only text of yours is the Brief line. The report is the last thing you do, after the final status of the ticket is set: it never changes a status, a ticket or a pull request.

## 1. Measure

Run the script twice with the same arguments, once per format, and keep both outputs (they carry the same fingerprint):

```bash
"${CLAUDE_PLUGIN_ROOT}/scripts/session-facts" --ticket NF-70 --pr 31 --repo forgeronsh/nanofactory \
  --areas plugin/ --role coder --round 1 --budget 60 --format comment
"${CLAUDE_PLUGIN_ROOT}/scripts/session-facts" ... --format row
```

- `--ticket`: the ticket's identifier. `--pr`: the pull request's number, when there is one (not for a ticket of Linear records only, nor for planning, which has no pull request: the GitHub facts then print `unknown`). `--repo`: the repository, `owner/name`, when the current directory's `origin` is not it. `--areas`: the ticket's `Areas`, comma-separated. `--role`: `coder`, `reviewer` or `planner`. `--round`: 1, or 2 for the second round of a review. `--budget`: the ticket's `Budget` in minutes.
- The script finds the session's transcript by the ticket. That works for a sub-agent, whose transcript is separate and names the ticket. A main session cannot easily tell which transcript under `~/.claude/projects` is its own: if the script exits 2 (none, or several), pass `--transcript` with the path of this session's transcript when you know it. When you do not, post the **Session** comment with the values unknown: the shape of the template, `unknown` on every measured line, `Fingerprint: unknown`, and your Brief saying the transcript was not found. Write no row: a row without a fingerprint cannot be linked to its comment, and `nf-audit` does not ask for one (R2).
- Exit 1 (a source failed, `gh` or the network): retry once; then post as above, with `unknown`.

## 2. Brief

Write two or three lines after `Brief:` in the comment output: what the session did and what it left, in plain sentences, with no figure and no judgement of its quality. Nothing else in the output is changed.

## 3. Post the comment

On the ticket (the one named by `--ticket`), a comment whose first line is the kind `**Session**`, alone in bold, then an empty line, then the script's lines unchanged, ending with your Brief. Read it back: the lines and the fingerprint must be those of the script. A reviewer posts on the ticket it reviewed. A planner with no ticket (the transcript passed by `--transcript`) posts no comment: only the row is written.

## 4. Append the row

1. The project: in `list_projects` for the team, the project `Sessions` (label `system`). If it is missing, create it: name `Sessions`, label `system`, no start date, no target date, no issue, a one-line summary (METHOD section 3, System projects). Never a second one. If the label `system` does not exist, stop and say so: that is `nf-setup`.
2. The document: in the project's drive (`list_documents` with the project), the one titled `Sessions · YYYY-MM-DD`, the day of the session's start in UTC, the first cell of the row. If it is missing, create it from `${CLAUDE_PLUGIN_ROOT}/reference/templates/sessions.md` (without its opening HTML comment, the date filled in).
3. Append the row: read the document, then `save_document` with `patch` that **appends** the row line after the last line of the table (`append`, or `insert_after` anchored on the last row or on the table's separator line). Never rewrite the table, never send the whole content: agents run in parallel, and a rewrite loses the rows of the others. Read the document back and check that your row is there, once; if the patch could not be applied because the document moved, read it again and patch again.

The row is the script's `--format row` output, unchanged: it holds no free text.

## Output

One line: the comment posted and the row's document, or what was unknown and why.
