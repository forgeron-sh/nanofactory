# Migration of the three repositories

> **Since layer 0.4.0 (DEC-0007)** the target is Linear, not `work/` files: a repository moves with `nf-setup` and [`plugin/reference/migrations.md`](../plugin/reference/migrations.md). The notes below on each repository's history still say what its import must carry.

Two deliveries, in order (projects P-NF-2 and P-NF-3 of the Linear team NF). This document lists what each repository holds and what moving it implies.

## DLV-0002: Codebase on the three repositories

Paused until Codebase is reworked (the blockers are tickets TSK-0001, TSK-0002, QST-0001 and QST-0002, now NF-10, NF-11, NF-8 and NF-9 in Linear).

| Repository | Today | What it implies |
| --- | --- | --- |
| codebase | certifies itself from `path:layers/*` | nothing for Codebase; it is the reference |
| minifactory | Rust workspace; `codebase.toml` in forgeron-sh/minifactory#161 | CI runs `codebase check` only, until `codebase run check` gives its tasks `duckdb` and `TERM` |
| stackforge | bun/TypeScript monorepo with some Rust, its own `bun run check`, moon | the `ts` layer assumes npm, `apps/gateway` is AGPL, `fg-blueprint` needs `unsafe`: each needs a decision on one side or the other |

## DLV-0003: Nanofactory in the three repositories

Until Codebase can install the layer, the files of `layer/files/` are copied by hand, with the `AGENTS.md` region between the markers the layer would use, so that a later `codebase update` merges cleanly. Existing numbers are kept (DEC-0003).

Under 0.2.0 each repository got one draft pull request (codebase#84, minifactory#168 stacked on #161, stackforge#249), with its adoption decision `proposed`. Moving them to 0.3.0 follows [`plugin/reference/migrations.md`](../plugin/reference/migrations.md), plus what each history needs:

**codebase.**
- Missions become folders and `work/runs/MIS-nnnn/*` move into them.
- Initiatives become deliveries with the same number (INI-nnnn = DLV-nnnn).
- The open notes of `work/notebook/` become ticket files, with the note's body kept; the notebook, `FLOW.md` and `prompts/` move to `work/archive/`.
- `flow-log.md` moves to `work/archive/`.
- `work/nanofactory.toml` marks the history (`[legacy]`, the highest number per prefix before the move): a dry run of `check.py` on codebase `main` gave 89 errors, all on old files (54 reports without front matter, 21 done missions without a report, 10 `decided` citing non-accepted decisions, 4 `withdrawn` decisions).
- `main` keeps receiving missions under the old flow until the pull request merges: each one is folded in when `main` is merged into the branch.

**minifactory.**
- Missions are already folders.
- `notebook/`, `FLOW.md`, `prompts/` and `flow-log.md` move to `work/archive/`; the open notes become ticket files.
- The `nf-*` skills carry the Debrief section that `crates/minifactory-cli/tests/debrief.rs` requires (DEC-0091 there).
- Its CI's `minifactory check mission` treats `touches` as binding on `claude/mis-*` branches: the repository's branch pattern stays `claude/mis-*`, and `touches` stays binding there until a decision says otherwise.

**stackforge.**
- `docs/DECISIONS.md` is split into `work/decisions/DEC-0nnn-*.md` (D-nnn = DEC-0nnn).
- The milestones of `docs/reframing.md` §6 become deliveries; open HITL items become `QST` ticket files.
- The unused GitHub issue model is removed.
- Mission branches are `feat/MIS-nnnn-slug`, as its rules already say.
