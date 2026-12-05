+++
id = "MIS-0002"
title = "Publish v0.1.0 and check that the layer can be read from CI"
status = "done"
initiative = "INI-0001"
decided = ["DEC-0004"]
depends_on = ["MIS-0001"]
mode = "afk"
review = []
touches = ["layer/", "README.md", "docs/migration.md", ".github/workflows/"]
+++

## Why

INI-0003 needs every repository to read the layer from a pinned source, locally and in CI.

## Goal

Tag `v0.1.0`, then render a repository with `--layer gh:forgeron-sh/nanofactory//layer@v0.1.0` on a CI runner.

## Out of scope

Applying the layer to the three repositories.

## Acceptance

- [x] Tag `v0.1.0` exists on `main`.
- [x] A workflow run renders a repository from the `gh:` source and `codebase check` is conform, or the failure is recorded with its cause.

## Stop when

The layer is readable from a `gh:` source and the rendered repository is conform, or the failure is reported with its cause.
