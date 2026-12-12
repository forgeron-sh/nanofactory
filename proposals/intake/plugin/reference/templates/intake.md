<!-- Template of an intake item: an issue in status Triage, kind Request, Defect, Risk, Debt or Question.
     Title: what is wrong or wanted, in a short sentence. Three to ten lines in all: a tiny item is two.
     When the route is a ticket, this description is rewritten from templates/ticket.md. -->
## Signal

What was seen or asked, where, and by whom. One to three lines; quote the person.

## Details

- Source: owner | user | error | bench | agent | review | research | metric
- Evidence: a link, a command, a run (none if the person's words are all there is)
- Dedupe: the key (the symptom, the signature, bench/case/metric)
- From: FOR-9 (when it comes from a ticket, a review or a spike)
- Route: ticket | delivery | initiative | duplicate | decline | ask | park (written by the sorter, with the flags: A+ B+ C- D+ E+)
