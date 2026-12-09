<!-- Template of a bench: the description of an issue of kind Bench, and its document "Frame".
     Status: Backlog (asked), In Progress (researching, trying), Human (workshop), In Review (recommended),
     Done (decided), Canceled (dropped). The measuring script lives on the branch bench/<ID>-slug, linked. -->
```toml nanofactory
kind = "tech"               # tech | product | process
asked_by = "human"          # who asked
for = ""                    # the pitch, mission or feature it serves
decision = ""               # the decision it ends in, e.g. "FOR-9"
timebox = "1 day"
```

## Frame

The problem, in a few lines.

## Constraints

Taken from accepted decisions and the `Architecture` document. A candidate that breaks one is out.

## Criteria

| Criterion | Weight | How it is measured |
| --- | --- | --- |
| ... | must | ... |
| ... | high | ... |
| ... | low | ... |

## Options

| Option | Kept? | Why |
| --- | --- | --- |

## Try

The same small task for every option, measured by the script on the bench branch. Results:

| Option | Criterion | Result |
| --- | --- | --- |

## Recommend

One option, the confidence, and the evidence.
