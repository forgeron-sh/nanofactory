---
name: nf-health
description: Make a Health report on request, a page on the factory over the last 15 days (Nanofactory method) - four needle gauges, vital signs, the bill, the projects against their dates - built only from the data of factory-data. Use when the owner or anyone asks for "health", "the health of the factory", "how is the factory doing", "la santé de la factory", "facture", "coût par point" or "projects against their dates". Never run on its own, and it writes nothing to Linear.
---

# Make a Health report

Makes the Health page of the whole factory over the last 15 days, only when a person asks. It decides nothing and writes nothing to Linear (`reports.md`, Health).

Inputs: the request. The `Work method: Nanofactory` section of `AGENTS.md` gives the workspace and the team.

This skill reads no core: each step below names the files and sections of the reference it reads, at that step; read no other part of the reference. A file named without a path is in `${CLAUDE_PLUGIN_ROOT}/reference/`; a name in parentheses inside a step says where its rule is written, and is not a reading instruction.

1. **Scope and language.** Reads nothing new. The scope is every team the snapshot holds. Read `Configuration`: `Proof pages` and `Proof pages language`; if either is missing, ask the owner, never guess. Read the team's time zone and the repository (`OWNER/NAME`) from `AGENTS.md`.
2. **Read** `snapshot.md`, The planning snapshot, whole, then from Linear every field it needs for every team, with `completed_at` taken from `stateHistory` (The snapshot), the newest version of `Calibration` with its **Price per model** table exactly as written (calibration.prices), and the `Sessions · YYYY-MM-DD` documents of the 15 days. A source that cannot be read is a gap: say it, and leave its field `null` or its list empty.
3. **Write the snapshot**; reads nothing new. Write it in a scratch file (`as_of` today in the team's time zone), then run `"${CLAUDE_PLUGIN_ROOT}/scripts/factory-data" --snapshot FILE --repo OWNER/NAME --output DATA.json`; with no network, run again with `--no-github` and say so. Exit 2: fix the snapshot, never the output.
4. **Fill** `${CLAUDE_PLUGIN_ROOT}/reference/templates/health.html`, after reading `reports.md`, Productivity and Health:
   - Replace the sample JSON of `<script type="application/json" id="data">` by `DATA.json`, unchanged, with every `</` written `<\/`; check that `JSON.parse` reads it back and that its `version.fingerprint` is the script's.
   - Set `<html lang>`, translate the object `L` into the page's language, and delete the `demo` span and the guidance comment.
   - Write the headline, the only free text: one sentence on what is now true, with figures of the data only.
   - Change nothing else of the template (Health).
5. **The bill.** Reads nothing new. Leave it as the data draws it (Health).
6. **Check** the page as `proof.md`, The proof, The page, says, with a short Playwright script, and look at both screenshots: the gauges, the trends, the bill and the projects must read. Fix and recheck; never publish a page that fails.
7. Reads nothing new. **Publish** where `Proof pages` says, as `health-YYYY-MM-DD`, with the time for a second one the same day.

Give the owner the link to the page, the headline, the four gauges with their value (or `n/a` and why), the trend of each vital sign, the bill (or that the cost is not measured and which models lack a price), the projects against their dates, and the gaps.
