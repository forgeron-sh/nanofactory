<!-- Template of the Calibration document: one document, fixed title `Calibration`, in the drive of the team NF's
     `Planning` system project (records.md, System projects, and ticket.md, Planned points). It serves every team of the
     workspace, and it is the only record of the formula of points (decision NF-75 point 7).
     Written by planning (`nf-plan`), never by the agent that codes a ticket. Read by `nf-session`
     (the formula of the Points comment), by `nf-wrapup` (the formula version and the bias) and by `nf-health`
     (the price per model of the bill).
     Versions, newest first. One section per version, titled `Version vN`, with its date, the data it was set on, why
     it changed, and its coefficients as a fenced JSON block. `plugin/scripts/ticket-points --calibration FILE`
     reads the first fenced JSON block of the file, so pass it the block of the version wanted, copied into a file,
     when the points to compute were measured under an older version. A version is never edited once used: a change
     is a new section above, and points already measured keep their version (a recomputation under the new one
     is shown beside, never in place).
     JSON keys: version, minutes_per_point, k_review, k_ci, k_error, cap_error, idle_cap; all numbers but the
     version are non-negative, and minutes_per_point is above zero.
     Anchors: one or two tickets per value of the scale 1, 2, 3, 5, 8, 13, 21, with their planned and measured points.
     A ticket is named as an anchor in the `Points` line of the details of the tickets it serves.
     Estimation quality: from 10 tickets with prospective planned points (never those marked `Planned afterwards`),
     from `scripts/velocity`; before that, the words `not enough data`.
     Price per model (NF-92 point 9): one row per model served, filled by the owner and never by an agent: the
     price of a million tokens of each kind, in the currency named, and the date the price was read. `nf-health`
     multiplies the tokens of the transcripts by it; a model with no row, or an empty cell, has its tokens shown and
     its cost said not measured. A price is never taken from memory. -->
## Calibration

## Version v1

- Date: 2026-12-10
- Set on: 22 tickets of team CB completed on 2026-12-10, measured under the formula below on whole-session durations, waits included (decision NF-75 point 5, calibration v1).
- Why: the first version. The research proposed 20 minutes per point; at that unit 17 of the 22 tickets fall to 1 point. At 5 minutes per point they spread over 1 to 13 and none reaches 21.
- Next recalibration: after 30 more tickets measured on active time, or earlier when the anchors drift by more than one scale step (NF-75 point 8).

```json
{
  "version": "v1",
  "minutes_per_point": 5,
  "k_review": 0.25,
  "k_ci": 0.15,
  "k_error": 0.5,
  "cap_error": 20,
  "idle_cap": 300
}
```

E = T x (1 + k_review x R + k_ci x C) + k_error x min(X, cap_error), and the measured points are the value of the scale nearest to E over minutes_per_point, in logarithmic distance, a tie to the larger. Only minutes_per_point is set on data; the others are guesses until 30 tickets with prospective planned points allow a refit.

## Anchors

| Scale value | Anchor | Planned | Measured | What it was like |
| --- | --- | --- | --- | --- |
| 3 | FOR-12 | 3 | 3 | a system project and its documents written into the method, setup and audit |

## Estimation quality

Not enough data: it is shown from 10 tickets with prospective planned points.

| Date | Tickets | Bias (median of log planned over measured) | Exact | Within one step |
| --- | --- | --- | --- | --- |
| YYYY-MM-DD | 12 | 0.0 | 40 % | 80 % |

## Price per model

Empty until the owner fills it: the bill says `not measured` for every model without a row.

| Model | Input per million tokens | Output per million tokens | Cache read per million tokens | Cache write per million tokens | Currency | Read on |
| --- | --- | --- | --- | --- | --- | --- |
