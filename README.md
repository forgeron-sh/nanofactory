<p align="center">
  <img src="assets/banner.svg" alt="nanofactory" width="100%" />
</p>

<p align="center">
  <strong>The Nanofactory work method as a Claude Code plugin: tickets, deliveries and decisions in Linear, run by agents under a written protocol.</strong><br />
  <sub>For a repository built by an owner and agents. The work lives in Linear, the code in git.</sub>
</p>

<p align="center">
  <a href="https://github.com/forgeronsh/nanofactory/actions/workflows/ci.yml"><img src="https://github.com/forgeronsh/nanofactory/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="https://github.com/forgeronsh/nanofactory/releases"><img src="https://img.shields.io/github/v/release/forgeronsh/nanofactory?style=flat-square&labelColor=0a0a0a&color=2e2e2e&label=version" alt="Version" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/forgeronsh/nanofactory?style=flat-square&labelColor=0a0a0a&color=2e2e2e" alt="License" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/forgeronsh/nanofactory"><img src="https://img.shields.io/ossf-scorecard/github.com/forgeronsh/nanofactory?style=flat-square&labelColor=0a0a0a&color=2e2e2e&label=openssf+scorecard" alt="OpenSSF Scorecard" /></a>
</p>

<p align="center">
  <a href="docs/analysis.md">Analysis</a> ·
  <a href="docs/README.md">Docs</a> ·
  <a href="docs/ARCHITECTURE.md">Architecture</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="SECURITY.md">Security</a>
</p>

## About

> **En bref (FR).** Nanofactory est une méthode de travail pour un dépôt construct par un propriétaire et des agents. Tout le travail vit dans **Linear** : initiatives, livraisons (projects, qui servent de jalons), tickets, décisions, benches, recherche, produit et architecture (documents). Le code reste dans git ; le dépôt ne garde qu'une section de son `AGENTS.md`, qui nomme le workspace et l'équipe. Le ticket est l'unité de travail, avec ses critères d'acceptation, son budget et son périmètre ; un ticket, une branche, une pull request, une revue ciblée seulement sure les surfaces à risque. On ne numérote plus rien soi-même : seuls comptent les identifiants de Linear. L'agent tient Linear à jour selon un protocole d'écriture (chaque étape écrite puis relue), avec des commentaries courts et lisibles, gabarités (**Started**, **Progress**, **Blocked**, **Done**…), et le skill `nf-audit` compare Linear avec git pour trouver tout écart. La branche sert de verrou. La méthode est une extension (plugin) Claude Code : elle s'installe en une commande et se met à jour sans rien recopier dans les dépôts.

Nanofactory is a work method for a repository built by an owner and agents. The work lives in Linear, the code in git. There is no CLI and no server: agents read and write Linear through their connector, under a written protocol that keeps the record true.

## What it is

- **The method**: [`METHOD.md`](plugin/reference/METHOD.md): the entities and how they map to Linear, the cycle, the bench, when to stop, the targeted review, the telemetry, orchestration and merging.
- **The write protocol**: [`protocol.md`](plugin/reference/protocol.md): what the agent writes to Linear at each event, the shapes of comments, the order of writes with git, the moves only the owner makes, and the rules `nf-audit` checks.
- **Checklists**: [ticket lint and end of ticket](plugin/reference/checklist.md).
- **Targeted review**: [when and how](plugin/reference/review.md), only for risky changes.
- **Templates**: [the bodies of Linear descriptions and documents](plugin/reference/templates/): initiative, pitch, delivery, ticket, decision, bench, research, product, architecture, deliverable, delivery summary, comments and updates.
- **Skills**: `nf-setup`, `nf-plan`, `nf-next`, `nf-run`, `nf-review`, `nf-decide`, `nf-bench`, `nf-orchestrate`, `nf-audit`, in [`plugin/skills/`](plugin/skills/).
- **The plugin**: [`plugin/`](plugin/), a Claude Code plugin that holds all of the above; this repository is its marketplace. [Changelog](plugin/CHANGELOG.md), [migrations](plugin/reference/migrations.md).

Why it looks like this: [`docs/analysis.md`](docs/analysis.md), a study of how Codebase, Minifactory and Stackforge were actually built.

## Install in a repository

Install the plugin once per machine (add `--scope project` to the second command for one clone only):

```bash
claude plugin marketplace add forgeronsh/nanofactory
claude plugin install nanofactory@nanofactory
```

Then ask an agent "help me set up Nanofactory" (the skill `/nanofactory:nf-setup`): it looks at the repository and the workspace, asks only what it cannot find, shows its plan, and once you agree creates in Linear what is missing (the team, its statuses, the labels, eight views, the templates, the documents `Product` and `Architecture`) and writes the Nanofactory section of `AGENTS.md`. Nothing else of the method goes into the repository. A repository set up by a version older than 0.6.0 migrates first with the plugin at tag `v0.6.0` ([`plugin/reference/migrations.md`](plugin/reference/migrations.md)).

## Work on this repository

Nanofactory is built with its own method. Its work lives in Linear, workspace `forgeronsh`, team `NF` (the section at the end of `AGENTS.md`).

```bash
./scripts/setup   # the tools of .prototools (proto) and the git hooks (pre-commit)
./scripts/check   # what the CI checks
```

Prerequisites, conventions and the full check are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributing

Contributions go through pull requests to `main`. Read the [contributing guide](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md) first.

## Security

Found a vulnerability? Do not open a public issue: report it privately as the [security policy](SECURITY.md) explains.

## License

Apache-2.0. See [LICENSE](LICENSE).
