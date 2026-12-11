# Research: Linear's native GitHub integration can set a custom status on PR draft, open and merge, per team and per target branch

## Question

Linear's native GitHub integration: can it move a ticket to a CUSTOM workflow status (for example "Landing") when a PR is opened as a draft, when it is marked ready for review, and when it is merged into a branch that is not the repository default branch? What can be configured per team, and what happens to a ticket whose PR is only linked by branch name? It feeds the decision to stop writing "Started" and "Merged" comments by agents.

## Findings

1. Status automation is a team setting: Team settings > Issues > Rules > Pull request and commit automations. "Since this is a team setting, it must be configured for each team." (Linear docs, GitHub)
2. The configurable events are: PR drafted, opened, review requested, ready for merge, merged. Defaults: In Progress when a PR is open, Done when it merges. (Linear docs, GitHub)
3. Custom status: the 2019 changelog says a team sets "your own workflow status" for PR open and merge events (example: a custom "In Review"), and may omit the automation per step. The current page does not repeat the word "custom"; judgement: any status of the team's workflow can be chosen, so "Landing" is possible. Not tested against a live workspace.
4. Draft: "drafted" is its own event, so a draft PR can map to its own status. Not documented: whether the draft-to-ready transition fires anything. There is no "marked ready for review" event; the nearest are "review requested" and "ready for merge". Judgement: marking ready alone does not change status unless a review is requested.
5. "Ready for merge" depends on GitHub reporting the PR mergeable; one failing check, even a non-required one, stops it. Without branch protection rules, the "review request or activity" state is skipped and the issue goes straight to "ready to merge"; and "ready to merge" does not fire unless "review request or activity" is also configured. (Linear docs, GitHub)
6. Merge into a non-default branch: "Branch-specific rules" set automations by target branch (the branch merged into), with regex (`^fea/.*`), and "no action" overrides. Example: merge to `staging` gives "In QA", to `main` gives "Deployed". Source branches are not supported. So a merge into a non-default branch can move the ticket to "Landing". (Linear docs, GitHub)
7. Linking by branch name only: the issue ID in the branch name links the PR, and the open/draft/review automations apply. Per the magic-word rules, the "On PR or commit merge" status applies for closing magic words; non-closing words (ref, refs, part of...) and relation words do not apply it. The docs do not say which relationship a branch-name-only link has; this is unverified. Also, a commit-only link goes Done when it reaches the default branch.
8. With several PRs on one issue, the status changes only when the last linked PR reaches the required state. Custom merge queues need the `externally-merged` label, or the merge is not seen. Linear can post linkback comments on the issue itself.

## Sources

- Linear docs, GitHub (fetched as markdown), https://linear.app/docs/github.md, read 2026-12-11
- Linear changelog, GitHub workflow configuration, https://linear.app/changelog/2019-07-11-github-workflow-configuration, read 2026-12-11
- Linear docs, Coding settings (auto-convert own draft PRs on review request), https://linear.app/docs/code-and-reviews.md, read 2026-12-11

## Details

- Kind: study (survey)
- Checked: 2026-12-11
- Feeds: decision to stop agents writing "Started" and "Merged" comments
