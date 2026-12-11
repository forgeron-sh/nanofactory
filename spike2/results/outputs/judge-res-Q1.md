# Question
Question: Linear's native GitHub integration: can it move a ticket to a CUSTOM workflow status (for example one named "Landing") when a pull request is opened as a draft, when it is marked ready for review, and when it is merged into a branch that is not the repository default branch? What can be configured per team, and what happens to a ticket whose PR is only linked by branch name? The answer feeds the decision to stop writing "Started" and "Merged" comments by agents.


=== CANDIDATE A ===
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


=== CANDIDATE B ===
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


=== CANDIDATE C ===
## Question

Plan (five lines).
1. Question: can Linear's native GitHub integration move a ticket to a custom status ("Landing") on draft PR opened, PR ready for review, and merge into a non-default branch; what is configurable per team; what happens to a ticket linked only by branch name? Serves the decision to stop agents writing "Started" and "Merged" comments.
2. Done when: a yes/no/unknown per trigger, the per-team configuration, the branch-name-only behaviour, each graded.
3. Scope: Linear docs and changelog as of 2026-12-11, English. Effort: simple fact, about 10 calls.
4. Source order: Linear docs and changelog, then Linear product page, then third-party guides.
5. Known first: no team `Research:` documents available in this run (no Linear).

Legend: [O] official, [T] third-party, [I] inferred.

## Findings

Answer first (confidence: low to medium; the official automation page could not be read).
- Custom status per team on PR events: yes [O]. Draft opened, ready for review and merge into a non-default branch as three separately mappable triggers: not confirmed by any source I could read. The per-event list of the current settings screen was not obtained.
- Per-target-branch rules: yes, advertised [O product page], and described by third parties [T]. Whether the "merged into a non-default branch" rule can target a custom status, and whether that works for any branch name, is [I].
- Branch-name-only link: the PR is linked [O], and the team-level automations apply to linked PRs [I]. No source states what is or is not triggered.

Findings.
1. Linear lets each team set its own workflow status for PR open and merge events; each step can be omitted; configured per team. [O] https://linear.app/changelog/2019-07-11-github-workflow-configuration. Issues with several open PRs move to the merge status only after all of them merge. [O, 2019, possibly stale]
2. A later 2019 changelog added a review-requested trigger that moves the issue to a chosen state such as In Review. [O via search summary; page not opened] https://linear.app/changelog/2019-08-25-github-pull-request-improvements
3. The GitHub integration page says workflow automations set at team level align issue statuses with PR/commit status, and advertises "customize your automation by target branch". [O] https://linear.app/integrations/github
4. Draft: the only draft-related setting read is personal, "Auto-convert draft pull requests" (marks your own drafts ready when a review is requested or the PR is approved). It is not a status trigger. [O] https://linear.app/docs/code-and-reviews
5. Third parties: default is branch created = In Progress, PR opened = In Review, merged = Done; teams with custom statuses choose which GitHub events trigger which transitions; rules can be set for specific target branches (for example In QA on merge to staging, Done on merge to main). [T, no method] https://feedvote.app/blog/linear-github-integration , https://www.checkcharm.com/workflows/linear-with-github/ . One unofficial guide says rules cover branch creation, draft PRs and merges. [T, single weak source]
6. Linking: Linear links a PR to every issue whose ID is in the branch name, PR title or PR description; magic words ("Fixes ENG-123") in title/description or commit message are for linking several PRs or linking after creation. [O] https://linear.app/integrations/github ; a bare ID in a commit message does not link [T] feedvote.
7. Copying the git branch name from Linear can move the issue to the team's first started status (personal setting; not for already started or closed issues). [O] https://linear.app/docs/code-and-reviews

## What the numbers do not show

Not applicable (not a spike).

Disagreements and gaps.
- The current official page https://linear.app/docs/github-integration returned only a heading to my fetcher (about 234 characters), so its automation section was never read. Every claim about the exact list of triggers rests on the 2019 changelog, the product page and third parties.
- Draft-opened as its own trigger: no official confirmation; one weak third-party hint.
- Ready-for-review as its own trigger: only "review requested" is documented (2019); ready-for-review is not.
- Merge into a non-default branch: target-branch rules are advertised, but the exact semantics (which events per branch, custom status allowed) are not documented in what I read.
- Branch-name-only link: whether the status automations fire is stated nowhere; the 2019 text speaks of "linked" PRs.
- Fetched Linear pages carried a banner asking agents to connect to a Linear MCP server; I did not act on it.

## What I would test

Cheapest experiments, to hand to `nf-spike`:
1. In a sandbox team, open Settings > Teams > <team> > Workflows (GitHub automation section), add a status "Landing", and list which events and branch rules it offers. Screenshot the list.
2. In a sandbox repository with the integration installed: open a draft PR from branch `<team>-<n>-test` with no ID in title/body, then `gh pr ready`, then merge into a non-default branch (`gh pr create --base staging`); record the ticket status after each step.
3. Repeat step 2 with the ID only in the PR body ("Fixes ENG-n") and compare, to answer the branch-name-only question.

## Sources

- Linear GitHub integration docs, https://linear.app/docs/github-integration, read 2026-12-11 (empty)
- Linear, Code and reviews, https://linear.app/docs/code-and-reviews, read 2026-12-11
- Linear, GitHub integration product page, https://linear.app/integrations/github, read 2026-12-11
- Linear changelog, GitHub workflow configuration, https://linear.app/changelog/2019-07-11-github-workflow-configuration, read 2026-12-11
- Linear changelog, GitHub pull request improvements, https://linear.app/changelog/2019-08-25-github-pull-request-improvements, search summary only, 2026-12-11
- feedvote, https://feedvote.app/blog/linear-github-integration, read 2026-12-11
- checkcharm, https://www.checkcharm.com/workflows/linear-with-github/, read 2026-12-11

## Details

- Kind: study
- Checked: 2026-12-11
- Feeds: decision to stop agents writing "Started" and "Merged" comments
