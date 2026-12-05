# Migration of the three repositories

Three initiatives, in order (see `work/roadmap.md`). This document lists what each repository holds today and what moving it implies; the missions are written when each initiative becomes active.

## INI-0001: Nanofactory v0.1

The method, the skills and the layer, published and tagged, so that `gh:forgeron-sh/nanofactory//layer@v0.1.0` can be read.

Open point: Codebase reads `gh:` sources without a token (`docs/release.md`, `docs/fetch.md` in Codebase). A private repository may therefore not be readable by `codebase update` on a CI runner. To check in the first mission; the options are a public repository, a `git:` source with credentials on the machine, or a copy of the layer in each repository.

## INI-0002: Codebase on the three repositories

| Repository | Today | What it implies |
| --- | --- | --- |
| codebase | certifies itself from `path:layers/*` | nothing for Codebase; it is the reference |
| minifactory | Rust workspace, no `codebase.toml` | `codebase new --into-existing` with `base` + `rust`, then fix what `codebase check` reports |
| stackforge | bun/TypeScript monorepo with some Rust, its own `bun run check`, moon | `base` + `ts` (+ `rust` for `crates/`); keep `bun run check` as a task of the contract; check that the `ts` layer fits a moon monorepo before starting |

## INI-0003: Nanofactory in the three repositories

The layer is added to each `extends`, then the existing work is converted.

**codebase.** `work/` already has the right shape. Keep the numbers (DEC-0003).
- `work/runs/MIS-nnnn/*` move into the mission's folder (`work/missions/MIS-nnnn-slug/`); missions are single files today and become folders.
- `work/flow-log.md` becomes `work/log.md`; old lines are kept as they are.
- `work/notebook/` (97 open notes): sorted once, the rest archived in one file; new findings go to `work/inbox.md`.
- `work/FLOW.md` and `work/prompts/` are replaced by `.nanofactory/`; a decision supersedes DEC-0065 and the process decisions it replaces.
- The 4 missions in `review` are closed first, under the current flow.

**minifactory.** Also close to the target; missions are already folders.
- `flow-log.md` → `log.md`; `notebook/` sorted as above; `FLOW.md` and `prompts/` replaced.
- The repository builds the tool that will replace Nanofactory: its import of `work/` (decisions and missions) becomes a mission of its own roadmap.

**stackforge.** The biggest change.
- `docs/DECISIONS.md` is split into `work/decisions/`. Its ids are `D-nnn`: keep them as `DEC-0nnn` with the same number, and name the old id in each file. Composite statuses ("Active; points 2, 4, 5 replaced") need a human decision each.
- The 68 roadmap items of `docs/reframing.md` §6 become initiatives (milestones) and missions; AFK/HITL maps to `mode`.
- `docs/spikes/` move to `work/spikes/`; `docs/handoff/` stays as history.
- The unused GitHub model (issue forms except `bug.yml`, `.github/labels.yml`, `.github/milestones.md`) is removed, and `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md` and `reframing.md` §5 are rewritten to point to the method.
- Risks: a fourth change of tracking in little time, with old references (`FOR-`, `R-`, `D-`) to keep findable; `oxfmt --check` applies to the new markdown files.
