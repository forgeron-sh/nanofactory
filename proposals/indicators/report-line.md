---
name: report-line
description: The one end-of-session line an agent writes, and the instruction to give it (PROPOSAL)
---
# The report line

The agent writes **one line**, last, in the Done comment of its ticket. At most five fields, fixed order, fixed words:

```text
Report: done · proof 4/4 · cause none · unverified 0 · new 0
```

| Field | Values | Meaning |
| --- | --- | --- |
| result | `done`, `partial`, `blocked` | where the ticket stands |
| proof | `n/m` | criteria of the contract that have a passing executable proof, over all criteria |
| cause | `none`, `contract`, `scope`, `infra`, `review-loop` | what cost the most time; `contract` = the contract was wrong or unclear, `scope` = the ticket was bigger than written |
| unverified | integer | things changed but not checked |
| new | integer | tickets created while working |

Never in the line: time, tokens, cost, confidence, a quality judgment. The scripts measure them.

## Instruction for the agent (to put in the coder and reviewer instructions)

> End your last message with one line `Report: <result> · proof <n/m> · cause <word> · unverified <n> · new <n>`.
> Use only the listed words. Do not add time, cost or opinion. If unsure of `cause`, write `none`.
> Reviewer: same line, with `result` = `done` for a valid verdict and `blocked` for an invalid one, `proof` = criteria you re-checked.

A line that does not parse is counted `unknown` and changes no indicator. The parser takes the last line starting
with `Report:`. It never blocks a status.
