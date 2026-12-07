<!-- Template of the Report document of a mission issue. Every field is required (METHOD section 8). -->
```toml nanofactory
mission = "FOR-n"
date = "YYYY-MM-DD"         # the day it closed
minutes = 0                 # session time, measured or declared
budget = 0                  # copied from the contract
budget_exceeded = false
review = []                 # the triggers, as in the contract
verdict = ""                # valid | not_valid | "" without review
blocking = 0                # blocking findings of the review
cause = "none"              # what cost time: contract | infra | scope | review-loop | none
verified = []               # checks that passed, one short string each
not_verified = []           # what was not checked
deviations = []             # files outside touches, tests changed after their commit, other departures
tickets_created = []        # identifiers of the tickets this mission created
pull_request = ""           # URL
commit = ""                 # head commit of the pull request when the mission closed
```

## Summary

What changed, in a few lines. If the budget was exceeded: where the work stands and what is left.

## Acceptance

| Check | Result | How it was checked |
| --- | --- | --- |
| ... | pass | command or observation |

## Notes

Anything the fields cannot say: why a deviation was needed, what the next mission should know.
