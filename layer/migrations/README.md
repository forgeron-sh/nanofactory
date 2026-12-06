# Migrations

Steps that rendering the layer again cannot do. Codebase reserves `v<X.Y.Z>/` folders for its own `<id>.toml` migrations, so the steps done by hand are written here, one section per version.

## From 0.2.0 to 0.3.0

`codebase update` replaces the managed files (`.nanofactory/`, `.claude/skills/nf-*`, the `AGENTS.md` region). It does not touch `work/`, which belongs to the repository. Convert `work/` by hand, in one pull request, before the next mission:

1. **Tickets.** Each row of `work/tickets.md` becomes `work/tickets/<ID>-slug.md` from `.nanofactory/templates/ticket.md`: `id`, `type` (the prefix), `title`, `status`, `priority`, `source`, `closed_by`, and `blocking` for a `QST`. Put in the body what the row could not hold: the scenario, the evidence, the note of an older system it came from. Rows in `triage` keep their number (they were numbered under 0.2.0); only tickets found from now on are born in `work/tickets/triage/` without one. Then delete `work/tickets.md`.
2. **Log.** Move `work/log.md` to `work/archive/log.md`, unchanged. From now on each mission's telemetry is the front matter of its `report.md` (`METHOD.md` section 8).
3. **Deliveries.** Remove the `## Missions` section of each delivery: a delivery's missions are those whose `delivery` field names it.
4. **Missions in progress.** Give each `ready` or `draft` mission a `budget` (minutes). A mission already `running` keeps its branch; if its branch name does not follow the pattern of `work/README.md`, note it there.
5. **`work/README.md`.** Write the mission branch pattern, and add `python3 .nanofactory/check.py` to the check command, in CI too.
6. **Mark the history.** Write `work/nanofactory.toml` with the highest number of each prefix before the migration, so that the check does not ask old files for what 0.3.0 introduced (report front matter, a report on every done mission, `decided` citing only accepted decisions, the 0.3.0 states):

   ```toml
   [legacy]
   MIS = 123
   DEC = 80
   DLV = 16
   ```

   Entities above those numbers follow 0.3.0 in full. Front matter must still parse and ids stay unique, history included.
7. **Run the check.** `python3 .nanofactory/check.py` must print nothing.
