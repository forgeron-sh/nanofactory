---
name: nf-session
description: End an agent session with its measured report (Nanofactory method) - run session-facts, add a brief, post the Session comment on the ticket, append the row to the day's Sessions document, and, when the ticket is closed, post its Points comment. Use as the last step of nf-run, nf-review and nf-plan, or when asked to report a session.
---

# Report the session

This skill reads no core: each step below names the files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a rule says where that rule is written, and is not a reading instruction. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team. Every Linear call names that workspace.

The figures of the report are measured by `${CLAUDE_PLUGIN_ROOT}/scripts/session-facts`, from the transcript and GitHub. You write none of them, correct none, and add none: the only text of yours is the Brief line. The report is the last thing you do, after the final status of the ticket is set: it never changes a status, a ticket or a pull request.

## 1. Measure

Read the two parts of `telemetry.md` titled The session report: the one inside Telemetry: the end of the Done comment, and the section.

Run the script twice with the same arguments, once per format, and keep both outputs (they carry the same fingerprint):

```bash
"${CLAUDE_PLUGIN_ROOT}/scripts/session-facts" --ticket NF-70 --pr 31 --repo forgeronsh/nanofactory \
  --areas plugin/ --role coder --round 1 --budget 60 --format comment
"${CLAUDE_PLUGIN_ROOT}/scripts/session-facts" ... --format row
```

- `--ticket`: the ticket's identifier. `--pr`: the pull request's number, when there is one (not for a ticket of Linear records only, nor for planning, which has no pull request: the GitHub facts then print `unknown`). `--repo`: the repository, `owner/name`, when the current directory's `origin` is not it. `--areas`: the ticket's `Areas`, comma-separated. `--role`: `coder`, `reviewer` or `planner`. `--round`: 1, or 2 for the second round of a review. `--budget`: the ticket's `Budget` in minutes.
- The script finds the session's transcript by the ticket: the first user message must name it, and a transcript that names another ticket first (the ticket depends on this one) is set aside when others open with it. That works for a sub-agent, whose transcript is separate and names the ticket. A main session cannot easily tell which transcript under `~/.claude/projects` is its own: if the script exits 2 (none, or several), pass `--transcript` with the path of this session's transcript when you know it. When you do not, post the **Session** comment with the values unknown: the shape of the template, `unknown` on every measured line, `Fingerprint: unknown`, and your Brief saying the transcript was not found. Write no row: a row without a fingerprint cannot be linked to its comment, and `nf-audit` does not ask for one (R2).
- Exit 1 (a source failed, `gh` or the network): retry once; then post as above, with `unknown`.

## 2. Brief

Reads nothing new.

Write two or three lines after `Brief:` in the comment output: what the session did and what it left, in plain sentences, with no figure and no judgement of its quality. Nothing else in the output is changed.

## 3. Post the comment

Read `records.md`, What the service keeps (how a comment comes back when you read it back).

On the ticket (the one named by `--ticket`), a comment whose first line is the kind `**Session**`, alone in bold, then an empty line, then the script's lines unchanged, ending with your Brief. Read it back: the lines and the fingerprint must be those of the script. A reviewer posts on the ticket it reviewed. A planner with no ticket (the transcript passed by `--transcript`) posts no comment: only the row is written.

## 4. Append the row

Reads nothing new, except `records.md`, System projects, when the `Sessions` project or the day's document is missing.

1. The project: in `list_projects` for the team, the project `Sessions` (label `system`). If it is missing, create it: name `Sessions`, label `system`, no start date, no target date, no issue, a one-line summary (records.md, System projects). Never a second one. If the label `system` does not exist, stop and say so: that is `nf-setup`.
2. The document: in the project's drive (`list_documents` with the project), the one titled `Sessions · YYYY-MM-DD`, the day of the session's start in UTC, the first cell of the row. If it is missing, create it from `${CLAUDE_PLUGIN_ROOT}/reference/templates/sessions.md` (without its opening HTML comment, the date filled in).
3. Append the row: read the document, then `save_document` with `patch` that **appends** the row line after the last line of the table (`append`, or `insert_after` anchored on the last row or on the table's separator line). Never rewrite the table, never send the whole content: agents run in parallel, and a rewrite loses the rows of the others. Read the document back and check that your row is there, once; if the patch could not be applied because the document moved, read it again and patch again.

The row is the script's `--format row` output, unchanged: it holds no free text.

## 5. Post the Points comment

Read `telemetry.md`, Planned and measured points and The points comment, only when this step runs.

Only when this session closed its ticket: the ticket is `Landing` or `Done` (read it back, do not assume), the role is `coder` or `reviewer` and the ticket is a work ticket (`Task`, `Defect`, `Debt`). Otherwise skip this step. It comes after the row of step 4, because the row is one of its inputs. At most one **Points** comment per ticket: if the ticket already has one, post nothing.

Read, with every Linear call naming the workspace:

1. **The rows of the ticket**: in the `Sessions · YYYY-MM-DD` documents of the `Sessions` project (telemetry.md, The session report), every row whose `Ticket` cell is this ticket, the one you just appended included, from each day the ticket's sessions started (the days of the **Session** comments on the ticket). Copy the table lines of the coder and reviewer rows, unchanged, into a file in your scratch directory, under the header of the day's document. Planner rows are ignored by the script.
2. **The review rounds**: the highest `Round` in the details of the ticket's `Review` document (`Round: 2` after a second round), or 1 when the ticket has no `Review` document. `--rounds` is the rounds held, the first included.
3. **The current formula**: the newest `Version vN` section of the `Calibration` document of the `Planning` system project of team NF, whose fenced JSON block you copy unchanged into a file. If the workspace has no `Planning` project or no `Calibration`, post nothing and say so in the Output line.
4. **The planned points**: the ticket's Estimate field.

Run:

```bash
"${CLAUDE_PLUGIN_ROOT}/scripts/ticket-points" --rows ROWS_FILE --ticket NF-70 --calibration CALIBRATION_FILE \
  --rounds 1 --planned 3
```

The comment is the first line `**Points**`, alone in bold, an empty line, then the script's one line, unchanged. You add no figure, no sentence and no judgement: the planned and measured points, the formula version, E and its inputs are the script's. Read the comment back: the line must be the script's.

If a row of the ticket has `Active` `unknown` (a transcript that was not found, or a source that failed), the script exits 2 with one line naming the row and prints no points. Then post no **Points** comment and never fill the figure in: the **Session** comment of step 3 says why, in your Brief (`no Points comment: the Active of a row of this ticket is unknown`), and the Output line says so. If this was found after the Session comment was posted, update that comment's Brief only, the one text of yours. Points for such a ticket are not computed afterwards by this skill.

Exit 1 (an input is unusable): retry once with inputs read again; then post nothing and say in the Output line what failed.

## Output

One line: the **Session** comment posted and the row's document, then the **Points** comment posted or why it was not (ticket neither `Landing` nor `Done`, one already there, a row with `Active` unknown), or what was unknown and why.
