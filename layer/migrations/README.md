# Migrations

Steps that rendering the layer again cannot do. Codebase reserves `v<X.Y.Z>/` folders for its own `<id>.toml` migrations, so the steps done by hand are written here, one section per version.

## From 0.3.0 to 0.4.0

`codebase update` replaces the managed files (`.nanofactory/`, `.claude/skills/nf-*`, the `AGENTS.md` region), removes `.nanofactory/templates/bench/`, and seeds `nanofactory.toml`. It does not touch `work/`. Then, in one pull request:

1. **Linear, by the owner.** The repository's team exists; its workflow has the statuses `Triage`, `In Review`, `Human` and `Problem`; the three views of `nf-setup` exist.
2. **Set up**, with the skill `nf-setup`: fill `nanofactory.toml` (workspace, team, check command), create the labels and the `Product` and `Architecture` documents.
3. **Merge or close what is in flight.** Missions `running` keep their branch: the import writes their `[claim]`. Prefer to finish them under 0.3.0 before the import.
4. **Import** `work/` with `nf-setup` section 3: every entity, its old identifier at the start of its title (`[DEC-0081] ...`), relations written last.
5. **Audit**: `nf-audit` on the team prints nothing, or only drifts the owner accepts.
6. **Delete `work/`** (keep `work/archive/` if you want it in the tree; the rest stays in git history), and remove `work/nanofactory.toml` with it. Remove `python3 .nanofactory/check.py work` from the repository's check if it was written so: the check now runs from the root, `python3 .nanofactory/check.py`.
7. **Run the check.** `python3 .nanofactory/check.py` must print nothing.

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
