<!-- Template of the index of wrap-ups: one document in the drive of the team's `Wrap-ups` system project, with the
     fixed title "Wrap-ups" (METHOD section 2, Drives, and section 3, System projects), not at the team's root.
     `nf-wrapup` creates it when it is missing and adds one row, at the top, in the same step as the page it
     publishes and the wrap-up's own Markdown document (templates/wrapup-document.md).
     One table, newest row first, these columns in this order, no cell empty (`n/a` when a figure does not exist).
     Scope: `Team FOR`, or the project's short name `P-FOR-2`.
     Window: `from → to`, ISO date and time with the time zone, as `2026-12-10 00:00 → 2026-12-10 20:40 (Europe/Paris)`.
     Points, Hours and Productivity are the day's figures of `scripts/factory-data` as the page shows them
     (productivity in points per agent hour).
     Page: a link, in the form `[Wrap-up 2026-12-10](url)`. Nothing else: the record is the wrap-up's document, whose
     first line links the same page.
     A document made before 0.19.0 holds the older table of the dailies (Health, Speed, Quality, Debt): it is kept
     under the heading `Before the wrap-up`, as history, and the audit reads only the first table. -->
## Wrap-ups

| Date | Scope | Window | Points | Hours | Productivity | Headline | Page |
| --- | --- | --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD HH:MM | Team FOR | from → to (time zone) | 3 | 2 | 1.5 | The day in one sentence | [Wrap-up YYYY-MM-DD](url) |
