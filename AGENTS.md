# Nanofactory: instructions for agents

This repository holds the Nanofactory method as a Claude Code plugin, and is its marketplace. Everything is in English, except the French summary at the top of `README.md`.

- The method is `plugin/`: the skills in `plugin/skills/`, what they read in `plugin/reference/` (method, protocol, checklist, review, templates, migrations). It is the only copy: never copy it elsewhere, in this repository or another.
- Skills refer to the reference files as `${CLAUDE_PLUGIN_ROOT}/reference/...`, which Claude Code substitutes; reference files refer to each other by paths relative to `plugin/reference/`.
- A change to `plugin/` bumps `version` in `plugin/.claude-plugin/plugin.json` and adds an entry to `plugin/CHANGELOG.md`. A change a repository or a team must act on gets a section in `plugin/reference/migrations.md`.
- `plugin/reference/METHOD.md` and `plugin/reference/protocol.md` are the reference for entities, labels, statuses and fields.
- Check: `claude plugin validate .` must pass (CI runs it). There is no script.
- Conventional Commits. No secret, no personal data.

## Work method: Nanofactory

The work of this repository lives in Linear with the Nanofactory method, from the Claude Code plugin `nanofactory@nanofactory` (`forgeronsh/nanofactory`, this repository).

- Linear: workspace `forgeronsh`, team `NF`.
- Use the plugin's skills: `nf-run` to work a ticket, `nf-next`, `nf-plan`, `nf-decide`, `nf-bench`, `nf-review`, `nf-orchestrate`, `nf-audit`, `nf-setup`. Without the plugin, read `plugin/reference/METHOD.md` before any work.
- Before a push: `claude plugin validate .`
