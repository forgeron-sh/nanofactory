# Architecture

## Overview

The method is a Claude Code plugin, `plugin/`, and this repository is its marketplace. There is no CLI and no server: agents read and write Linear through their connector.

## Layout

| Path | What it holds |
| --- | --- |
| `plugin/` | The plugin: the skills in `skills/`, what they read in `reference/` (method, protocol, checklist, review, templates, migrations), `.claude-plugin/plugin.json` and `CHANGELOG.md`. |
| `.claude-plugin/marketplace.json` | Makes this repository the plugin's marketplace. |
| `.claude/` | The settings, hooks and skills of agents working on this repository. |
| `docs/` | The documentation and `analysis.md`, the study the method was designed from. |
| `scripts/` | `setup` prepares a clone; `lint`, `test` and `build` are the steps of the CI; `check` runs them all; `banner.py` draws the README banner; `github-settings` sets the repository's protections. |
| `.prototools` | The pinned versions of the tools, installed by proto. |
| `.github/` | CI, security analyses, releases, issue forms and pull request templates. |
| `.pre-commit-config.yaml` | The git hooks, run locally and in CI. |
| `.copier-answers.yml` | The answers this repository was made from; `copier update` reads them. |

## Rules

- `plugin/` is the only copy of the method: never copy it elsewhere, in this repository or another.
- Skills refer to the reference files as `${CLAUDE_PLUGIN_ROOT}/reference/...`, which Claude Code substitutes; reference files refer to each other by paths relative to `plugin/reference/`.
- `scripts/lint` runs `claude plugin validate` on the marketplace and on the plugin.
