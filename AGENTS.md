# Nanofactory: instructions for agents

This repository holds the Nanofactory method and the Codebase layer that installs it. Everything is in English, except the French summary at the top of `README.md`.

- The method that a repository receives lives in `layer/files/`. It is the single source: do not copy it elsewhere in this repository.
- This repository applies the method to itself in `work/`, with the method of `layer/files/.nanofactory/METHOD.md`.
- A change to `layer/files/` bumps `version` in `layer/layer.toml` and adds an entry to `layer/CHANGELOG.md`. A change that rendering cannot apply to an existing repository needs a migration in `layer/migrations/`.
- The decisions of the Minifactory model are the reference for identifiers, fields and states of decisions and missions: keep them identical.
- Check: render the layer with Codebase (`codebase new <tmp> --policy gh:forgeron-sh/codebase@<tag> --shape simple --layer path:layer --defaults`) and run `codebase check` in it.
- Conventional Commits. No secret, no personal data.
