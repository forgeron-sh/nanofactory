---
name: nf-wrapup
description: Make the wrap-up that closes a working day (Nanofactory method): what was done by milestone, agent hours and points closed, the day's productivity in the history of working days, where each active milestone stands against its target date, what blocks. Published as a page, kept as a Markdown document and indexed in the team's Wrap-ups system project. Use when the owner or anyone asks for a "wrap-up", "fais le wrap-up", "bilan du jour", "how did the day go", or at the end of a working day. It decides nothing.
---

# Make a wrap-up

Makes the wrap-up of one working day for one scope: the page, its document and its row in the `Wrap-ups` index. It decides nothing and changes no ticket, project, milestone or status (`reports.md`, The wrap-up).

Inputs: the scope (the team, or one of its projects) from the request. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

This skill reads no core: each step below names the files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction.

1. **Scope and day.** Read `reports.md`, Productivity, The wrap-up and The working calendar. Take the scope from the request; if it names none and the team has one active project, ask once. On a day that is not a working day, say so and stop. Read `Configuration`: `Proof pages` and `Proof pages language`; if either is missing, ask the owner, never guess.
2. **Window.** Reads nothing new. The window of The wrap-up, its formulas.
3. **Read** from Linear what the page needs (The wrap-up): the tickets of the scope closed in the window, from `stateHistory`, those `Human` or `Problem`, those blocked by an open ticket, the decisions `In Review`, the `Review` documents finished in the window. Then read `snapshot.md`, The planning snapshot, whole, and write the snapshot, with the sessions of the window and of the last 15 working days, and `as_of` today. A source that cannot be read is a gap, said on the page.
4. **Run the script.** Reads nothing new. Save the snapshot in a scratch file and run `"${CLAUDE_PLUGIN_ROOT}/scripts/factory-data" --snapshot FILE --repo OWNER/NAME` (`--no-github` when the forge cannot be reached); no figure is typed or computed by hand (The wrap-up, The page); keep the labels it prints.
5. **Fill** `${CLAUDE_PLUGIN_ROOT}/reference/templates/wrapup.html` as its comment says, after reading `reports.md`, The wrap-up: the script's output unchanged in `fd`, the block `day`, the words `L`, `<html lang>` and `<title>`; delete the comment.
6. **Check** the page as `proof.md`, The proof, The page, says, with a short Playwright script. Fix and recheck; never publish a page that fails.
7. Reads nothing new. **Publish** where `Proof pages` says, named by scope and date so that a second wrap-up the same day does not overwrite the first.
8. **The project.** Read `records.md`, System projects and What the service keeps. Create the `Wrap-ups` system project if missing (`save_project`, System projects), or add its missing label `system`; never a second one. A team that holds it under its former name renames it and its index first (read `migrations.md`, From 0.19.1 to 0.20.0, only then). Read it back.
9. **The document.** Reads nothing new. In its drive, the document from `${CLAUDE_PLUGIN_ROOT}/reference/templates/wrapup-document.md` (The wrap-up, Its document). Read it back.
10. **Index.** Reads nothing new. One row at the top of the `Wrap-ups` index, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/wrapups.md`, created when missing (The wrap-up, The index). Read it back and check the row.

Give the owner the link to the page and to the document, the headline, the points and hours of the day with the productivity beside the planning value, and the gaps. Never suggest what to do next, and never schedule or repeat a wrap-up by yourself.
