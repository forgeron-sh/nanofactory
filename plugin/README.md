# The Nanofactory plugin

The method as a Claude Code plugin: the skills `nf-*` and the files they read in `reference/` (`METHOD.md` and its map of the files, `core.md` and the topic files, the templates); the migrations are read only by `nf-migrate`, in its own folder. A repository that uses it keeps one section of its `AGENTS.md`, nothing else.

## In a repository

Install once per machine, or per clone with `--scope project`:

```bash
claude plugin marketplace add forgeronsh/nanofactory
claude plugin install nanofactory@nanofactory
```

Skills are then `/nanofactory:nf-setup`, `/nanofactory:nf-run` and so on. `nf-setup` writes the section of `AGENTS.md` (setup.md, Where things are).

To offer the plugin to everyone who opens the repository, `.claude/settings.json` may declare it. Claude Code reads these keys only in a folder the person trusts, and each person still installs the plugin once:

```json
{
  "extraKnownMarketplaces": {
    "nanofactory": { "source": { "source": "github", "repo": "forgeronsh/nanofactory" } }
  },
  "enabledPlugins": { "nanofactory@nanofactory": true }
}
```

Update: `claude plugin update nanofactory@nanofactory`. To stay on a version, add the marketplace at a tag: `claude plugin marketplace add forgeronsh/nanofactory#v0.6.0`.
