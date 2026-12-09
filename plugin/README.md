# The Nanofactory plugin

The method as a Claude Code plugin (DEC-0008, proposed): the skills `nf-*` and the files they read (`reference/`: the method, the protocol, the review, the checklist, the templates and `check.py`). A repository that uses it keeps one file, `nanofactory.toml`, and a few lines of `AGENTS.md`.

`skills/` and `reference/` are built from `../layer/files/` by `python3 tools/build_plugin.py`; never edit them by hand. `--check` fails when they are behind the layer, and CI runs it. The version in `.claude-plugin/plugin.json` is the layer's.

## In a repository

Install once per machine, or per clone with `--scope project`:

```bash
claude plugin marketplace add forgeronsh/nanofactory
claude plugin install nanofactory@nanofactory
```

Skills are then `/nanofactory:nf-setup`, `/nanofactory:nf-run` and so on. `nf-setup` writes `nanofactory.toml` from `reference/nanofactory.toml`.

To offer the plugin to everyone who opens the repository, `.claude/settings.json` may declare it. Claude Code reads these keys only in a folder the person trusts, and each person still installs the plugin once:

```json
{
  "extraKnownMarketplaces": {
    "nanofactory": { "source": { "source": "github", "repo": "forgeronsh/nanofactory" } }
  },
  "enabledPlugins": { "nanofactory@nanofactory": true }
}
```

The region of `AGENTS.md`, for agents and people that do not load the plugin:

```markdown
## Work method: Nanofactory

The work of this repository lives in Linear (workspace and team in `nanofactory.toml`) with the Nanofactory method, from the Claude Code plugin `nanofactory@nanofactory` (`forgeronsh/nanofactory`). Use its skills: `nf-run` for a mission, `nf-plan`, `nf-next`, `nf-decide`, `nf-bench`, `nf-review`, `nf-orchestrate`, `nf-audit`, `nf-setup`. Without the plugin, read the method in that repository, `plugin/reference/METHOD.md`, before any work.
```
