# Migrations

The steps a repository and its team take from one version of the method to the next, one section per version. This file covers 0.6.0 and later. A repository or a team set up by an older version (a `.nanofactory/` or `work/` folder, copied `nf-*` skills, `nanofactory.toml`, issues labelled `Mission`) migrates first with the plugin at tag `v0.6.0`, whose `reference/migrations.md` and `nf-setup` cover 0.2.0 to 0.6.0:

```bash
claude plugin marketplace add forgeronsh/nanofactory#v0.6.0
claude plugin install nanofactory@nanofactory
```

## From 0.7 to 0.8.0

Nothing changes in the repository. In Linear, once per workspace and team (`nf-setup` does it, and reads every record back):

1. Add the label `Spike` to the group `Kind`, and the exclusive group `Verdict` with `confirmed`, `conditional`, `refuted` and `inconclusive`.
2. Add the exclusive project label group `Delivery` with `Foundation`, `Feature` and `Study`, and give every project of the team one; until then, `nf-audit` reports P6.
3. Add the issue template `Spike` (label `Spike`) from `templates/spike.md`, and update the document templates `Research` and `Delivery summary`.
4. Create the view *Research* of METHOD section 11 for the team, with its description.

A team may now have a `Study` `In Progress` beside its active delivery; rule P1 no longer reports it.

## From 0.6.0 to 0.7.0

Nothing changes in the repository. In Linear, issues labelled `Mission` left by 0.4 are no longer exempt from the audit: archive them, or accept the K1 drift the audit reports when one is in a project it reads.
