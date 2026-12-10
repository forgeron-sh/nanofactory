---
name: nf-daily
description: Make a daily on request, a visual health report of a team or a project, published as a page and indexed in the team's Dailies document (Nanofactory method). Use when the owner or anyone asks for a "daily", "fais le daily", "fais-moi un daily", "résumé de la journée de l'équipe", "bilan du jour", "how did the day go", "health report" or "status page of the team or the project". Never run on its own.
---

# Make a daily

Read `${CLAUDE_PLUGIN_ROOT}/reference/METHOD.md` section 4, **The daily** (the fixed formulas), and, if not in context, the rules of the proof above it. A daily is made only when a person asks, for one scope, and takes minutes: read, compute, fill, check, publish, index. It changes no ticket, project or status. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

1. **Scope.** The team, or one project of the team. Take it from the request; if it names none and the team has one active project, ask once, offering the team and that project. Read `Configuration`: `Proof pages` (where to publish) and `Proof pages language`; if either is missing, ask the owner, never guess. Read the team's time zone.
2. **Window.** Read the team's `Dailies` document (`list_documents`, `get_document`). The previous daily of the scope is its newest row of that scope: the window starts at the `to` of its Window. No row for the scope, or no document: the first daily, from midnight today in the team's time zone. The window ends now.
3. **Read** only what the formulas need:
   - Linear: the tickets of the scope closed in the window (`list_issues` with the status `Done`, `completedAt`, their kind label and `startedAt`), those created in the window (Defect and Debt), the `Review` documents finished in the window (verdict and round), the active deliveries and their tickets, the features of `Product` with their proof links.
   - The forge: the pull requests merged in the window (`gh api repos/{owner}/{repo}/pulls?state=closed`, merged by date), and the runs of the CI workflow on the default branch that completed in the window (`gh api repos/{owner}/{repo}/actions/runs?branch={default}&status=completed`).
   A source that cannot be read is a gap: say it on the page, leave the figure out, never estimate it.
4. **Compute** the figures with the fixed formulas, and nothing else: work (what was left out is counted for the sources), speed, quality, debt, health, the hours per kind, and the trend (the deltas against the previous daily of the scope and the mean of the last five, from the rows of `Dailies`). Do the arithmetic in a script or step by step; read the numbers back once before writing them.
5. **Fill** `${CLAUDE_PLUGIN_ROOT}/reference/templates/daily.html` in the page's language, as its comments say: replace every bracket, delete the comments, set `<html lang>`, fill the arrays `G` (value, needle, verdict, formula and source, deltas) and `B` (closed work per hour) and the words `L`. Every figure has its source, date and scope. Write the cards of "what one can do now", the highlights and tomorrow from what you read (the **Done** comments of the closed tickets, the reviews, the deliveries), each claim with its ticket; no claim you cannot trace. Link a feature's proof when `Product` has one.
6. **Check** the page in Chromium headless at 1280 and 400 px wide: no console error, and `document.documentElement.scrollWidth` equal to the viewport width (a short Playwright script). Fix and recheck; do not publish a page that fails.
7. **Publish** where `Proof pages` says, as the proof pages are (METHOD section 4). Name the file by scope and date, so that a second daily the same day does not overwrite the first.
8. **Index.** Add one row at the top of the table of the team's `Dailies` document, from `${CLAUDE_PLUGIN_ROOT}/reference/templates/dailies.md` (create the document in the team's drive from that template when it is missing), with the link to the page. Read the document back and check the row. If the row cannot be written, say so and give the row and the link to the owner: never leave a published daily unindexed without telling.

Give the owner the link, the headline, the four values with their trend, and the gaps. Never schedule or repeat a daily by yourself.
