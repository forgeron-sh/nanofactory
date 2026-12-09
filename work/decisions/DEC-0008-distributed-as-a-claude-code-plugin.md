+++
id = "DEC-0008"
title = "Nanofactory is distributed as a Claude Code plugin; a repository keeps only nanofactory.toml and a short region of AGENTS.md"
status = "proposed"
kind = "architecture"
gain = "No copy of the method left to drift in each repository: about 600 lines of .nanofactory/ and nine skills disappear from every repository, and updating the method is updating the plugin, without a Codebase or Copier run per repository."
risk = "Only Claude Code loads plugins: another agent sees the AGENTS.md region and must read the method in this repository. Each person installs the plugin once, and all repositories move to a new version together unless they pin one."
size = "M"
size_means = "A build script and the plugin (done as a prototype); then the migration of each repository that has .nanofactory/, and a rewrite of the parts of METHOD.md that assume the copied folder."
review_if = "An agent other than Claude Code works on these repositories, or a method change breaks a repository that had not migrated."
from = "human"
superseded_by = ""
amended_by = []
+++

## Context

DEC-0004 distributes the method as a Codebase layer that copies `.nanofactory/` (METHOD, protocol, review, checklist, fourteen templates, `check.py`) and the skills `.claude/skills/nf-*` into each repository, and keeps them updated with `codebase update`. Codebase is not ready to run that update everywhere, so the copies are maintained by hand (Codebase, Minifactory, Stackforge, and the Forgeron template) and fall behind the layer.

None of the copied files is read by the repository's code or CI except `check.py`: the skills read them while they work. `check.py` only validates `nanofactory.toml` and refuses a leftover `work/`. What is proper to a repository is `nanofactory.toml` alone.

The owner asked on 2026-12-09 for the least invasive install that stays up to date: one command, no `.nanofactory/`, no `check.py` in the repository, ideally one configuration file at the root.

Claude Code plugins, read in its documentation on 2026-12-09 (code.claude.com/docs/en/plugins): a Git repository can be a marketplace (`.claude-plugin/marketplace.json`) whose plugins hold skills; a skill folder may hold files, and `${CLAUDE_PLUGIN_ROOT}` is substituted in a plugin skill's text; skills are named `<plugin>:<skill>`; a repository's `.claude/settings.json` can declare a marketplace (`extraKnownMarketplaces`) and turn a plugin on (`enabledPlugins`), read only in a folder the person trusts, and each person still installs the plugin once; `version` in `plugin.json` pins the plugin until it changes; third-party marketplaces do not update automatically by default (`claude plugin update`).

## Decision

1. **This repository is a marketplace** (`.claude-plugin/marketplace.json`) with one plugin, `nanofactory`, in `plugin/`. Install: `claude plugin marketplace add forgeronsh/nanofactory`, then `claude plugin install nanofactory@nanofactory`.
2. **The plugin is built from `layer/files/`**, which stays the single source (`python3 tools/build_plugin.py`; CI runs `--check`). Skills go to `plugin/skills/nf-*`, the files of `.nanofactory/` to `plugin/reference/`, and the paths are rewritten: `${CLAUDE_PLUGIN_ROOT}/reference/...` in skills, paths relative to their folder in reference files. The plugin's version is the layer's.
3. **A repository keeps**:
   - `nanofactory.toml`, as today, written by `nf-setup` from `reference/nanofactory.toml`;
   - a region of `AGENTS.md` of one paragraph that names the plugin, its skills and where to read the method without it (`plugin/README.md`), for agents and people that do not load plugins;
   - optionally, `extraKnownMarketplaces` and `enabledPlugins` in `.claude/settings.json`, to offer the plugin to everyone who opens the repository.
   No `.nanofactory/`, no `.claude/skills/nf-*`, no `check.py`.
4. **`check.py` runs from the plugin**: the skills call `python3 "${CLAUDE_PLUGIN_ROOT}/reference/check.py"` from the repository's root. It is no longer part of a repository's CI.
5. **The skill names stay `nf-*`** (invoked as `/nanofactory:nf-run`), so that the method's text and the habits do not change. Renaming them `run`, `plan`… is a later choice.

If accepted, it supersedes DEC-0004, and the Codebase layer `layer/` is kept only as the source the plugin is built from.

## Options set aside

- **Keep the Codebase layer (DEC-0004)**: right in principle, but its update depends on Codebase, which is not ready; meanwhile the copies drift.
- **A Copier template for the method**: Copier suits files that become the repository's own and evolve with it; the method must stay the same everywhere, and `copier update` would still be a run per repository.
- **The method written into AGENTS.md**: about 600 lines loaded in every session of every agent, and a copy again.
- **Install at user level only, nothing in the repository**: the least invasive, but a person or an agent opening the repository would not know the method applies; the region of `AGENTS.md` costs one paragraph and removes that doubt.
- **Publish the plugin in the organisation's claude.ai plugin catalog**: it would reach every session of the organisation without an install step, but it is a publication outside the repository; possible later, on the owner's decision.

## Consequences

- Updating the method: bump the layer, rebuild the plugin, tag; each person runs `claude plugin update nanofactory@nanofactory`. A repository that must stay on a version pins the marketplace with `forgeronsh/nanofactory#v0.4.0`.
- Every repository that has `.nanofactory/` migrates: delete `.nanofactory/` and `.claude/skills/nf-*`, shorten the region of `AGENTS.md`, drop `check.py` from its CI. A migration note in `layer/migrations/` says how.
- METHOD.md section 11 (the check "in CI") and the AGENTS region of `layer/files/` are rewritten for the plugin when this is accepted; the prototype leaves them as they are.
- Agents other than Claude Code get the method only by reading this repository.
- The Forgeron template, method `nanofactory`, writes `nanofactory.toml`, the region and the settings lines instead of copying the files.

Prototype on 2026-12-09: `claude plugin validate` passes for the marketplace and the plugin; installed with `--scope project` in an empty repository, Claude Code lists the nine skills as `nanofactory:nf-*`, substitutes `${CLAUDE_PLUGIN_ROOT}` in their text, and the plugin's `check.py` accepts a filled `nanofactory.toml` and refuses an empty team.

## Delta

Entries of `work/product.md`, applied by hand when the decision is accepted:

- `~` the summary: "nothing to install beyond a Codebase layer, or a copy of its files" becomes "nothing to install beyond a Claude Code plugin".
- `+ TRM-nnnn` plugin: the Claude Code plugin `nanofactory` in `plugin/`, built from `layer/`.
