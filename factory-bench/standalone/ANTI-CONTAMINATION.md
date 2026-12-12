# Anti-contamination notes

- Hidden tests live only in `tasks/*/hidden/` and are applied at scoring, never shown to the agent.
- The workspace is a fresh `git init` of the base commit: no upstream history, so the gold fix cannot be read from git.
- Tasks come from public repositories; some predate model cutoffs. Prefer fixes merged after the cutoff of the model under test and record the merge date in `task.json`.
- Do not publish `hidden/` in a public repository: keep it private or encrypt it, otherwise future models train on the answers.
- Rotate tasks regularly and keep a private holdout set.
- A suspiciously fast, exact patch on an old task is a contamination signal: rerun on a newer task.
