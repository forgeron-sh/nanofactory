# Q1: Linear GitHub integration, status automation on PR events

## Answer (partly verified, partly not)

- Per team (Settings > Workflows & automations, each team set separately): you pick a workflow status for each PR event, and custom statuses are allowed (Linear's own example is a custom "In Review" status on PR open). Each step can be skipped. With several open PRs on one issue, the merge step waits until all are merged.
- A "ready for merge" step exists (added 2023-11-15, GitHub and GitLab): it fires when approvals and checks required by branch protection are met, configured in the team's Workflow settings.
- Linear's docs mention that automation can be customised by target branch. I could not read the details, so whether a merge into a non-default branch can move a ticket to a specific status like "Landing" is NOT confirmed.
- Draft PR opened / marked ready for review: only a secondary guide says an issue moves when a PR is opened, ready for review or merged, depending on team workflow settings. No GitHub-specific doc found that confirms a distinct draft trigger or a separate ready-for-review trigger. NOT confirmed.
- Branch-name-only link: not found in anything I could read. NOT confirmed. The question remains open (needs a test in a real workspace, or the current docs page text).

## Limits

The main docs page https://linear.app/docs/github-integration returned only a heading and an agent note (which I ignored), so the key page was unreadable. The git-workflows guide URL gave 404. Sources are search snippets plus two changelog entries.

## Sources

- https://linear.app/changelog/2019-07-11-github-workflow-configuration (per team, PR open/merge statuses, custom In Review, skip step, multiple PRs)
- https://linear.app/changelog/2023-11-15-github-workflow-updates (ready for merge step, per team)
- https://linear.app/docs/github-integration (target-branch customisation, only via search snippet)
- https://linear.app/docs/code-and-reviews (search snippet only: auto-marking own drafts ready)
