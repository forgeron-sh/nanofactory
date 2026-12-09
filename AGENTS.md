# Nanofactory: instructions for agents

This repository holds the Nanofactory method and the Codebase layer that installs it. Everything is in English, except the French summary at the top of `README.md`.

- The method that a repository receives lives in `layer/files/`. It is the single source: do not copy it elsewhere in this repository.
- `plugin/skills/` and `plugin/reference/` are built from it by `python3 tools/build_plugin.py` (the Claude Code plugin, decision proposed): never edit them by hand; rebuild after a change to `layer/files/`.
- This repository applies the method to itself in Linear: workspace `forgeronsh`, team `NF` (`nanofactory.toml`), with the skills of `layer/files/.claude/skills/`. Its former `work/` (0.3.0) was imported on 2026-12-07 and stays in git history. Check it with `python3 layer/files/.nanofactory/check.py`.
- A change to `layer/files/` bumps `version` in `layer/layer.toml` and adds an entry to `layer/CHANGELOG.md`. A change that rendering cannot apply to an existing repository needs a migration in `layer/migrations/`.
- Since layer 0.4.0 the method runs in Linear and no longer follows the Minifactory model (DEC-0007): `.nanofactory/METHOD.md` and `.nanofactory/protocol.md` in `layer/files/` are the reference for entities, labels, statuses and fields.
- Check: render the layer with Codebase (`codebase new <tmp> --policy gh:forgeron-sh/codebase@<tag> --shape simple --layer path:layer --defaults`) and run `codebase check` in it.
- Conventional Commits. No secret, no personal data.
