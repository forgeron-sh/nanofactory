<!-- Template of the Report document of a mission issue. Every field is required (METHOD section 8). -->
```toml nanofactory
mission = "FOR-n"
date = "YYYY-MM-DD"         # the day it closed
minutes = 0                 # agent time, all sessions together, measured or declared
sessions = 1                # how many sessions worked on it
budget = 0                  # copied from the contract
budget_exceeded = false
review = []                 # the triggers, as in the contract
verdict = ""                # valid | not_valid | "" without review
blocking = 0                # blocking findings of the review
cause = "none"              # what cost time: contract | infra | scope | review-loop | none
verified = []               # checks that passed, one short string each
not_verified = []           # what was not checked
tickets = []                # each ticket and its outcome: "FOR-7 done", "FOR-8 backlog: why"
deviations = []             # changes outside the scope and why, tests changed after their commit, other departures
tickets_created = []        # identifiers of the tickets this mission created
deliverables = []           # documents produced, each "title (drive)", e.g. "Deliverable: config format (FOR-7)"
pull_request = ""           # URL
commit = ""                 # head commit of the pull request when the mission closed
```

## Summary

What changed, in a few lines. If the budget was exceeded: where the work stands and what is left.

## Acceptance

| Ticket | Check | Result | How it was checked |
| --- | --- | --- | --- |
| FOR-7 | ... | pass | command or observation |

## Notes

Anything the fields cannot say: why a change went outside the scope, what the next session or mission should know.
