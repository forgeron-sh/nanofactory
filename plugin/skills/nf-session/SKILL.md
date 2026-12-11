---
name: nf-session
description: End an agent session with its measured report (Nanofactory method) - run session-facts, add a brief, post the Session comment on the ticket, append the row to the day's Sessions document, and, when the ticket is closed, post its Points comment. Use as the last step of nf-run, nf-review and nf-plan, or when asked to report a session.
---

# Report the session

Ends a session with its measured report: the **Session** comment, the row of the day's `Sessions` document, and, when the session closed its ticket, the **Points** comment.

Inputs: the ticket, the pull request when there is one, the `Areas`, the role (`coder`, `reviewer` or `planner`), the round and the `Budget`. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team. Every Linear call names that workspace. The report comes after the ticket's final status is set, and changes no status, ticket or pull request.

This skill reads no core: each step below names the files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction.

## 1. Measure

Read `telemetry.md`, The session report. Run the script twice with the same arguments, once per format, and keep both outputs:

```bash
"${CLAUDE_PLUGIN_ROOT}/scripts/session-facts" --ticket NF-70 --pr 31 --repo forgeronsh/nanofactory \
  --areas plugin/ --role coder --round 1 --budget 60 --format comment
"${CLAUDE_PLUGIN_ROOT}/scripts/session-facts" ... --format row
```

- `--pr` only when there is a pull request (none for a ticket of Linear records only, nor for planning); `--repo` when `origin` is not the repository; `--areas` comma-separated; `--round` 1, or 2 for a second review round; `--budget` in minutes. Without `--pr`, the GitHub facts print `unknown`.
- The script finds the transcript by the ticket its first user message names, and sets aside one that names another ticket first when others open with this one. Exit 2 (none, or several): pass `--transcript` with this session's transcript when you know it; otherwise post the comment with every measured line `unknown`, `Fingerprint: unknown`, the Brief saying the transcript was not found, and no row (The comment; The row).
- Exit 1 (a source failed): retry once, then post as above.

## 2. Brief

Reads nothing new. Write two or three lines after `Brief:`, the only text of yours (The session report). Change nothing else.

## 3. Post the comment

Read `records.md`, What the service keeps. On the ticket, `**Session**` alone in bold, an empty line, then the script's lines unchanged with your Brief (The comment); a reviewer posts on the ticket it reviewed, and a planner without a ticket (`--transcript`) posts no comment, only the row. Read it back: the lines and the fingerprint are the script's.

## 4. Append the row

Reads nothing new, except `records.md`, System projects, when the `Sessions` project or the day's document is missing.

1. The project `Sessions` (`list_projects`): create it if missing (System projects), never a second one; with no label `system`, stop and say so: that is `nf-setup`.
2. The document `Sessions · YYYY-MM-DD` of the day the session started, in UTC (`list_documents` with the project): create it from `${CLAUDE_PLUGIN_ROOT}/reference/templates/sessions.md` if missing.
3. Read the document, then append the script's `--format row` line, unchanged, with a `save_document` `patch` (`append`, or `insert_after` the last row or the separator), never the whole content (The row). Read it back: your row is there once; if the patch failed because the document moved, read and patch again.

## 5. Post the Points comment

Read `telemetry.md`, Planned and measured points and The points comment, only when this step runs.

Run it only after the row, when this session closed its ticket: the ticket reads back `Landing` or `Done`, the role is `coder` or `reviewer`, and the ticket is a `Task`, `Defect` or `Debt`. At most one **Points** comment per ticket: if it has one, post nothing.

Gather the inputs:

1. **The rows**: every coder and reviewer row of the ticket in the `Sessions · YYYY-MM-DD` documents of the days of its **Session** comments, yours included, copied unchanged under the day's header into a scratch file.
2. **The rounds**: the highest `Round` of the ticket's `Review` document, or 1 without one.
3. **The formula**: the fenced JSON of the newest `Version vN` section of `Calibration` (`Planning` system project of team NF), copied unchanged into a file. Without `Planning` or `Calibration`, post nothing and say so in the Output line.
4. **The planned points**: the ticket's Estimate.

```bash
"${CLAUDE_PLUGIN_ROOT}/scripts/ticket-points" --rows ROWS_FILE --ticket NF-70 --calibration CALIBRATION_FILE \
  --rounds 1 --planned 3
```

Post `**Points**` alone in bold, an empty line, then the script's one line, unchanged: no figure and no sentence of yours (The points comment). Read it back.

- Exit 2 (a row with `Active` `unknown`): post no **Points** comment and fill in no figure; your Brief says `no Points comment: the Active of a row of this ticket is unknown` (edit that Brief only, if the comment is already posted); this skill never computes its points afterwards.
- Exit 1 (an input is unusable): retry once with the inputs read again, then post nothing and say in the Output line what failed.

## Output

One line: the **Session** comment and the row's document, then the **Points** comment posted or why not (neither `Landing` nor `Done`, one already there, a row with `Active` unknown), or what was unknown and why.
