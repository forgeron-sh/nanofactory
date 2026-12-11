# nanofactory: instructions for agents

This repository holds the Nanofactory method as a Claude Code plugin, and is its marketplace. Everything is in English.

Run `./scripts/check` before every commit: the CI runs the same script, and the git hooks
(`pre-commit install`) run it before a push. It validates the marketplace and the plugin
(`claude plugin validate`), and that every reference to a file, section or heading of the reference exists (`scripts/reference-links`).

- The method is `plugin/`: the skills in `plugin/skills/`, what they read in `plugin/reference/` (`METHOD.md` and its map, `core.md`, the topic files, templates); the migrations are in `plugin/skills/nf-migrate/migrations.md`, read only by the skill `nf-migrate`. It is the only copy: never copy it elsewhere, in this repository or another.
- Skills refer to the reference files as `${CLAUDE_PLUGIN_ROOT}/reference/...`, which Claude Code substitutes; reference files refer to each other by paths relative to `plugin/reference/`.
- A change to `plugin/` bumps `version` in `plugin/.claude-plugin/plugin.json` and adds an entry to `plugin/CHANGELOG.md`. A change a repository or a team must act on gets a section in `plugin/skills/nf-migrate/migrations.md`. The release of that version is made by hand with the workflow `Release`, with the same number.
- `plugin/reference/core.md` is the reference for entities, labels, statuses, fields and the write protocol; `plugin/reference/METHOD.md` maps the topic files that hold the rest.
- Commit messages and pull request titles are Conventional Commits: they tell what a release holds and which number it takes.
- Never commit a secret or personal data. Pin exact versions.
- No GPL, AGPL or LGPL dependency: the dependency review of a pull request refuses them.
- `CLAUDE.md` is one line, `@AGENTS.md`: edit this file, not that one.

## Where things are

- `plugin/` the plugin: `skills/`, `reference/`, `.claude-plugin/plugin.json`, `CHANGELOG.md`; `.claude-plugin/marketplace.json` makes this repository its marketplace.
- No `docs/`: the architecture, the study the method was designed from and every other record of the work are Linear documents of team `NF` (principle 10 of the method).
- `.prototools` the pinned versions of the tools (proto); `scripts/setup` installs them and the git hooks.
- `scripts/lint`, `scripts/test`, `scripts/build` the steps of the CI; `scripts/check` runs them all; `scripts/banner.py` redraws `assets/banner.svg` and `assets/banner.png`.
- `.copier-answers.yml` the answers this repository was made from (`forgeronsh/template`, Copier). `copier update` brings the template's later versions; never edit the file by hand (skill `template`).

## Work method: Nanofactory

The work of this repository lives in Linear with the Nanofactory method, from the Claude Code plugin `nanofactory@nanofactory` (`forgeronsh/nanofactory`).

- Linear: workspace `forgeronsh`, team `NF`.
- Git holds only code: every record of the work (research, reports, decisions, plans, product, architecture) is a Linear document or issue of the team, never a file in this repository.
- Use the plugin's skills: `nf-run` to work a ticket, `nf-next`, `nf-plan`, `nf-decide`, `nf-bench`, `nf-review`, `nf-orchestrate`, `nf-audit`, `nf-setup`, `nf-migrate`. Without the plugin, read `plugin/reference/METHOD.md` of `forgeronsh/nanofactory` before any work.
