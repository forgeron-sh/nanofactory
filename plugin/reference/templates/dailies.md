<!-- Template of the index of dailies: one document in the drive of the team's `Dailies` system project, with the
     fixed title "Dailies" (METHOD section 2, Drives, and section 3, System projects), not at the team's root (NF-69).
     `nf-daily` creates it when it is missing and adds one row, at the top, in the same step as the page it
     publishes and the daily's own Markdown document (templates/daily-document.md).
     One table, newest row first, these columns in this order, no cell empty (`n/a` when a figure does not exist).
     The trend of the next daily of the same scope reads this table: the `to` of the Window is the next one's `from`.
     Scope: `Team FOR`, or the project's short name `P-FOR-2`.
     Window: `from → to`, ISO date and time with the time zone, as `2026-12-10 00:00 → 2026-12-10 20:40 (Europe/Paris)`.
     Values as the page shows them: Health `72`, Speed `4.4/h`, Quality `67 %`, Debt `45 %`.
     Page: a link, in the form `[Daily 2026-12-10](url)`. Nothing else: the record is the daily's document, whose
     first line links the same page. -->
<!-- THE WRAP-UP REPLACES THE DAILY (NF-100, METHOD section 4): this template serves the wrap-up, which keeps its
     content without the section on the decisions for the next working day, and without the allocation rows and the
     shares of the position lines, which no longer exist; its milestone lines replace the position lines. Documents
     are titled `Wrap-up · scope · YYYY-MM-DD`. Until the template is rewritten for `nf-wrapup`, leave those parts
     out. Existing `Daily · ...` documents stay as they are. -->
## Dailies

| Date | Scope | Window | Health | Speed | Quality | Debt | Headline | Page |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD HH:MM | Team FOR | from → to (time zone) | 72 | 4.4/h | 67 % | 45 % | The day in one sentence | [Daily YYYY-MM-DD](url) |
