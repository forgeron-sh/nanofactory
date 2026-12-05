+++
id = "MIS-0002"
title = "Publish v0.1.0 and check that the layer can be read from CI"
status = "draft"
initiative = "INI-0001"
decided = ["DEC-0002", "DEC-0003"]
depends_on = ["MIS-0001"]
mode = "hitl"
review = []
touches = ["layer/", "README.md", "docs/migration.md"]
+++

## Why

INI-0003 needs every repository to read the layer from a pinned source, locally and in CI.

## Goal

Tag `v0.1.0`, then render a repository with `--layer gh:forgeron-sh/nanofactory//layer@v0.1.0` on a CI runner.

## Out of scope

Applying the layer to the three repositories.

## Acceptance

- [ ] Tag `v0.1.0` exists on `main`.
- [ ] A workflow run renders a repository from the `gh:` source and `codebase check` is conform, or the failure is recorded with its cause.

## Human decision

If a private repository cannot be read without a token: make the repository public, use a `git:` source with credentials on the machine, or copy the layer into each repository. The agent tests and reports; the owner chooses (a decision).

## Stop when

The layer is readable from CI, or the decision above is proposed.
