# Nanofactory

> **En bref (FR).** Nanofactory est la méthode de travail de Minifactory réduite à des dossiers : pas de CLI, pas d'outil, juste une structure `work/` qui reprend le modèle actuel de Minifactory (initiatives, pitches, deliveries, missions, tickets, décisions, bench, research, product), une méthode, des checklists, un script de vérification et sept skills. Un agent par mission, un orchestrateur qui en lance plusieurs en parallèle sans conflit (un fichier par ticket, une branche comme verrou, un budget par mission), une seule porte (le check en CI), une revue indépendante seulement sur les surfaces à risque. C'est un socle temporaire, compatible avec le modèle Minifactory, qui s'installe dans un dépôt par un layer Codebase.

Nanofactory is the Minifactory work method reduced to folders and markdown. There is no CLI. It lets Codebase, Minifactory and Stackforge be built quickly, in the same way, while Minifactory itself is being finished, and it keeps the identifiers, fields and states of the Minifactory model so that a later move to Minifactory is an import.

## What it is

- **The method**: [`layer/files/.nanofactory/METHOD.md`](layer/files/.nanofactory/METHOD.md), one page.
- **Checklists**: [contract lint and end of mission](layer/files/.nanofactory/checklist.md).
- **Targeted review**: [when and how](layer/files/.nanofactory/review.md), only for risky changes.
- **Templates**: [initiative, pitch, delivery, mission, report, ticket, decision, bench, research](layer/files/.nanofactory/templates/).
- **Check**: [`check.py`](layer/files/.nanofactory/check.py) validates `work/` (Python 3.11+, standard library only).
- **Skills**: `nf-plan`, `nf-next`, `nf-run`, `nf-review`, `nf-decide`, `nf-bench`, `nf-orchestrate`, in [`layer/files/.claude/skills/`](layer/files/.claude/skills/).
- **The layer**: [`layer/`](layer/), a Codebase layer that installs all of the above in a repository.

Why it looks like this: [`docs/analysis.md`](docs/analysis.md), a study of how Codebase, Minifactory and Stackforge were actually built. How the three repositories move onto it: [`docs/migration.md`](docs/migration.md).

## Install in a repository

With Codebase, add the layer to `extends` in `codebase.toml`, after the other layers:

```toml
extends = [
  "gh:forgeron-sh/codebase//layers/base@vX.Y.Z",
  "gh:forgeron-sh/nanofactory//layer@v0.3.0",
]
```

Then `codebase update` (an existing repository; from 0.2.0, follow [`layer/migrations/README.md`](layer/migrations/README.md)) or `codebase new <dir> --layer gh:forgeron-sh/nanofactory//layer@v0.3.0` (a new one). The layer manages `.nanofactory/` and `.claude/skills/nf-*` (updated with the layer), adds a region to `AGENTS.md`, and seeds `work/`, which then belongs to the repository.

Without Codebase, copy `layer/files/` into the repository and append `layer/files/AGENTS.md` to its `AGENTS.md`.

## Licence

Apache-2.0, see [`LICENSE`](LICENSE).

## This repository

Nanofactory is built with its own method: see [`work/`](work/).
