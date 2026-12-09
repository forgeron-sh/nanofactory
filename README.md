# Nanofactory

> **En bref (FR).** Nanofactory est une méthode de travail pour un dépôt construit par un propriétaire et des agents. Tout le travail vit dans **Linear** : initiatives, livraisons (projets, qui servent de jalons), tickets, décisions, benchs, recherche, produit et architecture (documents). Le code reste dans git ; le dépôt ne garde qu'un fichier, `nanofactory.toml`, qui nomme le workspace et l'équipe. Depuis la 0.5.0, il n'y a plus de missions : le ticket est l'unité de travail, avec ses critères d'acceptation, son budget et son périmètre ; un ticket, une branche, une pull request, une revue ciblée seulement sur les surfaces à risque. On ne numérote plus rien soi-même : seuls comptent les identifiants de Linear. L'agent tient Linear à jour selon un protocole d'écriture (chaque étape écrite puis relue), avec des commentaires courts et lisibles, gabarités (**Started**, **Progress**, **Blocked**, **Done**…), et le skill `nf-audit` compare Linear avec git pour trouver tout écart. La branche sert de verrou. Un layer Codebase l'installe.

Nanofactory is a work method for a repository built by an owner and agents. The work lives in Linear, the code in git. There is no CLI and no server: agents read and write Linear through their connector, under a written protocol that keeps the record true.

## What it is

- **The method**: [`METHOD.md`](layer/files/.nanofactory/METHOD.md): the entities and how they map to Linear, the cycle, the bench, when to stop, the targeted review, the telemetry, orchestration and merging.
- **The write protocol**: [`protocol.md`](layer/files/.nanofactory/protocol.md): what the agent writes to Linear at each event, the shapes of comments, the order of writes with git, the moves only the owner makes, and the rules `nf-audit` checks.
- **Checklists**: [ticket lint and end of ticket](layer/files/.nanofactory/checklist.md).
- **Targeted review**: [when and how](layer/files/.nanofactory/review.md), only for risky changes.
- **Templates**: [the bodies of Linear descriptions and documents](layer/files/.nanofactory/templates/): initiative, pitch, delivery, ticket, decision, bench, research, product, architecture, deliverable, delivery summary, and the comments.
- **Check**: [`check.py`](layer/files/.nanofactory/check.py) validates `nanofactory.toml` (Python 3.11+, standard library only).
- **Skills**: `nf-setup`, `nf-plan`, `nf-next`, `nf-run`, `nf-review`, `nf-decide`, `nf-bench`, `nf-orchestrate`, `nf-audit`, in [`layer/files/.claude/skills/`](layer/files/.claude/skills/).
- **The layer**: [`layer/`](layer/), a Codebase layer that installs all of the above in a repository.

Why it looks like this: [`docs/analysis.md`](docs/analysis.md), a study of how Codebase, Minifactory and Stackforge were actually built.

## Install in a repository

With Codebase, add the layer to `extends` in `codebase.toml`, after the other layers:

```toml
extends = [
  "gh:forgeron-sh/codebase//layers/base@vX.Y.Z",
  "gh:forgeron-sh/nanofactory//layer@v0.5.0",
]
```

Then `codebase update` (an existing repository; from an earlier version, follow [`layer/migrations/README.md`](layer/migrations/README.md)) or `codebase new <dir> --layer gh:forgeron-sh/nanofactory//layer@v0.5.0` (a new one). Then ask an agent "help me set up Nanofactory" (the skill `nf-setup`): it looks at the repository and the workspace, asks only what it cannot find, shows its plan, and once you agree creates in Linear what is missing (the team, its statuses, the labels, eight views, the templates, the documents `Product` and `Architecture`) and fills `nanofactory.toml`.

Without Codebase, copy `layer/files/` into the repository and append `layer/files/AGENTS.md` to its `AGENTS.md`.

## Licence

Apache-2.0, see [`LICENSE`](LICENSE).

## This repository

Nanofactory is built with its own method. Its work lives in Linear, workspace `forgeronsh`, team `NF` (`nanofactory.toml`); its `work/` of 0.3.0 was imported there on 2026-12-07 and stays in git history.
