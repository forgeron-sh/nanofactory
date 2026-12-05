---
name: nf-next
description: Choose and write the next mission contract (Nanofactory method). Use when the owner asks for the next mission, to write a mission, or "what do we do next", in a repository that has work/ and .nanofactory/.
---

# Write the next mission

Read `.nanofactory/METHOD.md` and `.nanofactory/checklist.md` first if they are not in context.

1. **Find the active initiative** in `work/roadmap.md`. If none is active, stop and use `nf-plan`.
2. **Check what exists.** A mission `ready` whose `depends_on` are all `done` is the next one: do not write another. Missions `running`, `review` or `problem` come first.
3. **Choose** the smallest piece that moves the initiative towards an exit criterion. If it does not serve the active initiative, stop and ask the owner.
4. **Write** `work/missions/MIS-nnnn-slug/mission.md` from `.nanofactory/templates/mission.md`, with the next `MIS` number (highest existing + 1, or the number the owner gives).
   - Describe behaviour, not implementation.
   - Acceptance: commands or observations that exist today.
   - `review`: the triggers of `METHOD.md` section 6 that apply; when not empty, name the riskiest invariant.
   - `mode = "hitl"` only when a person must take a named decision.
5. **Lint** the contract with checklist A, line by line. Fix it until every line holds.
6. **Set** `status = "ready"` (in `hitl` mode, `draft` until the owner says go), and list the mission in its initiative.

Commit `docs(work): add MIS-nnnn ...` or keep it in the mission's branch, as the owner prefers. Tell the owner the mission, its mode and its review triggers in three lines.
