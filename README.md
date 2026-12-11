<p align="center">
  <img src="assets/banner.svg" alt="nanofactory" width="100%" />
</p>

<p align="center">
  <strong>A work method for agents, as a Claude Code plugin.</strong><br />
  <sub>The work lives in Linear; git holds only the code.</sub>
</p>

<p align="center">
  <a href="https://github.com/forgeronsh/nanofactory/actions/workflows/ci.yml"><img src="https://github.com/forgeronsh/nanofactory/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="https://github.com/forgeronsh/nanofactory/releases"><img src="https://img.shields.io/github/v/release/forgeronsh/nanofactory?style=flat-square&labelColor=0a0a0a&color=2e2e2e&label=version" alt="Version" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/forgeronsh/nanofactory?style=flat-square&labelColor=0a0a0a&color=2e2e2e" alt="License" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/forgeronsh/nanofactory"><img src="https://img.shields.io/ossf-scorecard/github.com/forgeronsh/nanofactory?style=flat-square&labelColor=0a0a0a&color=2e2e2e&label=openssf+scorecard" alt="OpenSSF Scorecard" /></a>
</p>

<p align="center">
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="SECURITY.md">Security</a>
</p>

## About

Nanofactory is a work method for a repository built by an owner and agents. The work lives in Linear, the code in git. There is no CLI and no server: agents read and write Linear through their connector, under a written protocol that keeps the record true.

## What it is

- **The method**: [`METHOD.md`](plugin/reference/METHOD.md): the entities and how they map to Linear, the cycle, research (studies, spikes and benches), when to stop, the targeted review, the telemetry, orchestration and merging.
- **The write protocol**: [`protocol.md`](plugin/reference/protocol.md): what the agent writes to Linear at each event, the shapes of comments, the order of writes with git, the moves only the owner makes, and the rules `nf-audit` checks.
- **Writing**: [`writing.md`](plugin/reference/writing.md): how each level of work is written and sized, the split test, the ways to split.
- **Checklists**: [ticket lint, end of ticket, spike lint](plugin/reference/checklist.md).
- **Targeted review**: [when and how](plugin/reference/review.md), only for risky changes.
- **Templates**: [the bodies of Linear descriptions and documents](plugin/reference/templates/): initiative, pitch, delivery, ticket, decision, bench, spike, research, product, architecture, deliverable, delivery summary, proof pages, the daily and its index, comments and updates.
- **Skills**: `nf-setup`, `nf-plan`, `nf-next`, `nf-run`, `nf-review`, `nf-decide`, `nf-bench`, `nf-spike`, `nf-orchestrate`, `nf-land`, `nf-audit`, `nf-session`, `nf-wrapup`, `nf-health`, in [`plugin/skills/`](plugin/skills/).
- **The plugin**: [`plugin/`](plugin/), a Claude Code plugin that holds all of the above; this repository is its marketplace. [Changelog](plugin/CHANGELOG.md), [migrations](plugin/reference/migrations.md).

Why it looks like this: the Linear document "Research: How Codebase, Minifactory and Stackforge were built" of team `NF`, a study of how those repositories were actually built. This repository holds no documents of the work: product, architecture, research, decisions and plans are in Linear (principle 10 of the method).

## Install in a repository

Install the plugin once per machine (add `--scope project` to the second command for one clone only):

```bash
claude plugin marketplace add forgeronsh/nanofactory
claude plugin install nanofactory@nanofactory
```

Then ask an agent "help me set up Nanofactory" (the skill `/nanofactory:nf-setup`): it looks at the repository and the workspace, asks only what it cannot find, shows its plan, and once you agree creates in Linear what is missing (the team, its statuses, the labels, nine views, the templates, the documents `Product` and `Architecture`) and writes the Nanofactory section of `AGENTS.md`. Nothing else of the method goes into the repository. A repository set up by a version older than 0.6.0 migrates first with the plugin at tag `v0.6.0` ([`plugin/reference/migrations.md`](plugin/reference/migrations.md)).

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
