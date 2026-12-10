# Migrations

The steps a repository and its team take from one version of the method to the next, one section per version. This file covers 0.6.0 and later. A repository or a team set up by an older version (a `.nanofactory/` or `work/` folder, copied `nf-*` skills, `nanofactory.toml`, issues labelled `Mission`) migrates first with the plugin at tag `v0.6.0`, whose `reference/migrations.md` and `nf-setup` cover 0.2.0 to 0.6.0:

```bash
claude plugin marketplace add forgeronsh/nanofactory#v0.6.0
claude plugin install nanofactory@nanofactory
```

## From 0.9.0 to 0.10.0

Git holds only code (NF-45). Once per repository:

1. List the records of the work in git: studies, analyses, reports of spikes and benches, decisions, plans, white papers, architecture and product descriptions, notes (often under `docs/`, `research/`, `reports/`, `work/` or `design/`). README, `AGENTS.md`, CHANGELOG and the files a forge or a tool reads stay.
2. Move each one to the drive of its level in Linear (METHOD section 2): `Product` and `Architecture` for the team's descriptions, a `Research: ...` document for a study or a report, a decision issue for a decision. Fold a document into the existing one rather than create a second.
3. In one pull request, remove the files and every link to them, and write in its description the Linear document each one moved to. Raw outputs and harnesses go to the `spike/` or `bench/` branch they came from, never merged.
4. Update the `Work method: Nanofactory` section of `AGENTS.md` with the line of METHOD section 2 that says git holds only code.

Nothing changes in Linear.

## From 0.7 to 0.8.0

Nothing changes in the repository. In Linear, once per workspace and team (`nf-setup` does it, and reads every record back):

1. Add the label `Spike` to the group `Kind`, and the exclusive group `Verdict` with `confirmed`, `conditional`, `refuted` and `inconclusive`.
2. Add the exclusive project label group `Delivery` with `Foundation`, `Feature` and `Study`, and give every project of the team one; until then, `nf-audit` reports P6.
3. Add the issue template `Spike` (label `Spike`) from `templates/spike.md`, and update the document templates `Research` and `Delivery summary`.
4. Create the view *Research* of METHOD section 11 for the team, with its description.

A team may now have a `Study` `In Progress` beside its active delivery; rule P1 no longer reports it.

## From 0.6.0 to 0.7.0

Nothing changes in the repository. In Linear, issues labelled `Mission` left by 0.4 are no longer exempt from the audit: archive them, or accept the K1 drift the audit reports when one is in a project it reads.
