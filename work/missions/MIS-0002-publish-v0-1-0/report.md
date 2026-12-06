+++
mission = "MIS-0002"
date = "2026-12-05"
minutes = 20
budget = 0  # no budget before 0.3.0
budget_exceeded = false
review = []
verdict = ""
blocking = 0
cause = "infra"
verified = ["tag v0.1.0 on main", "layer read from gh:forgeron-sh/nanofactory//layer@v0.1.0, codebase check conform"]
not_verified = ["the check on a GitHub Actions runner, until CI ran"]
deviations = [".github/workflows/ outside touches", "check run in a cloud session"]
tickets_created = []
+++

## Summary

The owner made `forgeron-sh/nanofactory` public and pushed the tag `v0.1.0` on `main` (a9e6dd1): the session's proxy refuses repository settings and tag pushes. A repository rendered from `gh:forgeron-sh/nanofactory//layer@v0.1.0` is conform. A CI workflow now renders the layer on every pull request, and from the tag on every tag push. Minutes are declared, about.

## Acceptance

| Check | Result | How it was checked |
| --- | --- | --- |
| Tag `v0.1.0` on `main` | pass | `git ls-remote --tags origin`: `a9e6dd1… refs/tags/v0.1.0` |
| Layer read from the `gh:` source, result conform | pass | `codebase new gh-demo --policy gh:forgeron-sh/codebase@v0.2.0 --shape simple --layer gh:forgeron-sh/nanofactory//layer@v0.1.0 --defaults`, then `codebase check`: 0 errors, 0 warnings, 1 info; done with Codebase built from its tree and again with the release binary v0.2.0 (SHA-256 checked) |

## Deviations

- The check ran in a cloud session, not on a GitHub Actions runner. The fetch is the same (public repository, no token). `.github/workflows/check.yml` adds the runner check; its tag job runs at the next tag.
- `.github/workflows/` was outside `touches`.

## Not verified

- The tag job of the workflow, until the next tag is pushed.
- `codebase update` from 0.1.0 to a later version of the layer.

## Findings for the inbox

None.
