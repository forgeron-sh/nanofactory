<!-- Test of nf-initiative on a real goal of this project. Simulated: nothing written in Linear. -->
# Initiative: Agents finish a ticket for little more than the raw ticket's cost

## Outcome

A ticket worked under the Nanofactory method costs close to the raw ticket, with the same tests passing and a human-readable record.

## Measure

Median tokens per ticket, as a ratio to the raw ticket on Factory Bench: from 1.57 (old, 102.7k/65.3k) to at most 1.15 by 2027-01-09, read from the bench report. Guard-rail: hidden-test pass rate not lower than old.

## Why now

The audit found a 20-25k token coder harness. Factory Bench on 6 tasks gives new 69.6k vs old 102.7k vs raw 65.3k tokens, messages 4x shorter (rapport-factory-bench.md). Quality is not yet shown: pass rate is 12/12 everywhere (ceiling effect).

## Out of scope

Frame flow and gates (initiative "Frame before build", PR 65 flow v2), the orchestrator-less dispatcher (PR 68), Linear write protocol rewrite beyond the message templates.

## Pitches

| # | Pitch | Type | Appetite | Needs | Cut |
| --- | --- | --- | --- | --- | --- |
| 1 | Bench shows whether the light method keeps quality: harder tasks, 3 reruns, a seeded review defect | Study | 3d | | must |
| 2 | A coder follows the light method: TODO with one proof per criterion, 4 message templates of 80 words | Feature | 3d | 1 | must |
| 3 | A reviewer gives a short structured verdict and fixes standard cases itself | Feature | 3d | 1 | must |
| 4 | Telemetry is written by a hook or CI, not by the agent | Feature | 2d | | nice |
| 5 | A real delivery runs on the new method and its numbers are compared with the bench | Feature | 3d | 2, 3 | must |

## Unknowns and risks

1. Quality is untested (ceiling effect, 0 review defects found): settled by pitch 1.
2. The reviewer fixing alone could hide defects the author should learn from: settled by pitch 3, with seeded defects.
3. Migration of existing repositories: a section of `nf-migrate`, inside pitches 2 and 3.

## Details

- Owner: Ely
- Period: 4 weeks (about 14 days of appetite, 5 pitches, 2 in parallel)
- Decided by: none yet
