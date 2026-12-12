# factorybench: push-ready layout

Target repository: `forgeronsh/factorybench` (no hyphen, Ely's naming).
The repository could not be created from the agent session (the GitHub API refuses
organization repository creation there), so this folder holds what to push.

## How to publish

1. Create the empty repository `forgeronsh/factorybench` (private at first).
2. Copy the content of `factory-bench/` (without `standalone/`) to its root.
3. Copy `standalone/LICENSE` and the CI template (`workflows/ci.yml.template` to `.github/workflows/ci.yml`, pin actions by SHA).
4. Keep `tasks/*/hidden/` out of any public mirror (see ANTI-CONTAMINATION.md).

## Run the bench against a system

See the root README: `./bench prepare <task> <rundir>`, let the system under test work in
`<rundir>`, then `./bench score <task> <rundir>` and `python3 report.py record ...`.
