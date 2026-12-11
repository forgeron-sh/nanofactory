# Proposal: the "after" method (do not merge)

Files proposed for adoption after the spike 2 (`spike2/REPORT.md`). Nothing here is validated or wired into `plugin/`; it is Ely's call, component by component.

| File | Component | Spike decision |
| --- | --- | --- |
| `coder.md` | light coder | go, as an option first |
| `reviewer.md` | reviewer v2 (always on a task, short document) | adjust, run in shadow first |
| `messages.md` | four message templates | go |
| `nf-research.md` | research author | adjust |
| `nf-design.md`, `reference/designs.md`, `reference/templates/design.md`, `reference/templates/research-plan.md`, `scripts/design-brief` | design author and delivery with an attached design | go |

Left out on purpose: the variant where the reviewer fixes the code itself (no measured gain, `spike2/after/reviewer-fix-addendum.md`).

Minimal order: design and delivery, research, messages (Done, Stopped, Review head), reviewer in shadow, light coder as an option, hooks and native integrations last. On adoption: copy into `plugin/`, bump `plugin.json`, add the CHANGELOG entry and the `nf-migrate` section where a team must act (AGENTS.md).
