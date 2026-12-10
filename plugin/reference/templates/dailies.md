<!-- Template of the team's index of dailies: one document of the team, with the fixed title "Dailies"
     (METHOD section 2, Drives), beside Product, Architecture, Research and Deliveries (NF-67).
     `nf-daily` creates it when it is missing and adds one row, at the top, in the same step as the page it publishes.
     One table, newest row first, these columns in this order, no cell empty (`n/a` when a figure does not exist).
     The trend of the next daily of the same scope reads this table: the `to` of the Window is the next one's `from`.
     Scope: `Team FOR`, or the project's short name `P-FOR-2`.
     Window: `from → to`, ISO date and time with the time zone, as `2026-12-10 00:00 → 2026-12-10 20:40 (Europe/Paris)`.
     Values as the page shows them: Health `72`, Speed `4.4/h`, Quality `67 %`, Debt `45 %`.
     Page: a link, in the form `[Daily 2026-12-10](url)`. Nothing else: the record is the page. -->
## Dailies

| Date | Scope | Window | Health | Speed | Quality | Debt | Headline | Page |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD HH:MM | Team FOR | from → to (time zone) | 72 | 4.4/h | 67 % | 45 % | The day in one sentence | [Daily YYYY-MM-DD](url) |
