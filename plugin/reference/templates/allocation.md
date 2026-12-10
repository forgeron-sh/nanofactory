<!-- Template of the Allocation document: one document, fixed title `Allocation`, in the drive of the team's
     `Planning` system project (METHOD section 3, System projects, and Planned points). It holds the working
     calendar, the shares the owner gives to the active projects, and the pilot orders applied (decisions NF-75
     point 10 and NF-78 points 1, 2 and 6). The owner's choices are written by planning (`nf-pilot`) on his request.
     Calendar: the days that count. A day that is not worked counts neither in velocity, nor in the remaining working
     days of a required rate, nor in the straight line of planned-to-date. The next working day is the first day
     after today that the calendar says is worked. Working weekdays: numbers from 1 (Monday) to 7 (Sunday), as in the
     planning snapshot (protocol section 8, calendar); days off and skipped days: dates `YYYY-MM-DD`, comma-separated,
     `none` when empty. Skipped days are the ones an applied order skipped. Time zone: an IANA name; it decides
     which day a completion belongs to.
     Shares: one row per project and week (`week YYYY-MM-DD`, the Monday) or per project and day (`day YYYY-MM-DD`,
     a share that holds for that day only, set by a pilot order). Project: its identifier. Share: 0 to 1. Total: the
     total allocation of that week or day, 0 to 1, the same on every row of it; the shares of a week sum to at most
     the total. Set by: a person's name, or the order that set it. Why: one sentence. A week with no row keeps the
     latest earlier week's rows; a project with no share gets an equal part of what the set shares leave of the total
     (protocol section 8, allocation).
     Applied orders: newest first, one subsection per target day, holding the text of the order exactly as
     `nf-pilot` applied it, then one line for what it changed. `nf-daily` reads the latest one for its section on the
     decisions of the next working day. -->
## Allocation

## Calendar

- Working weekdays: 1, 2, 3, 4, 5
- Days off: none
- Skipped days: none
- Time zone: Europe/Paris

## Shares

| Week or day | Project | Share | Total | Set by | Why |
| --- | --- | --- | --- | --- | --- |
| week YYYY-MM-DD | P-FOR-2 | 0.6 | 1 | the owner | the delivery that comes first this week |
| week YYYY-MM-DD | P-FOR-3 | 0.4 | 1 | the owner | the rest of the factory |

## Applied orders

No order applied yet.

### YYYY-MM-DD

The order, as applied, in a fenced block.

Applied on YYYY-MM-DD: what it changed, in one line.
