# Intake

How what comes in is sorted and sent to the smallest path that fits. The place where it waits is the status `Triage` (`model.md`, Statuses of a ticket); no new entity, no new status.

## The item

An intake item is an issue in `Triage`, of kind `Task` (a wish or an idea), `Defect` or `Debt`, written from `templates/intake.md`. It is the first record of the work: when the route is a ticket, it becomes that ticket; otherwise it stays linked to what it produced.

Sources, each with the kind it takes by default and who writes it:

| Source | Default kind | Written by | Dedupe key |
| --- | --- | --- | --- |
| The owner's own note, a user's report | `Task`, or `Defect` if it says something is broken | the owner, or the agent from their words | the symptom |
| An error or an alert (Sentry, CI, a failing check) | `Defect` | a hook or a script | the error signature or the check name |
| A Factory Bench regression | `Defect` | the bench script, with the run link | bench, case, metric |
| A finding by an agent while working | by what it is | the agent, in its closing message (`New tickets`) | files and symptom |
| A non-blocking item of a review | `Debt` or `Defect` | the reviewer | the review, the line |
| A research outcome or spike verdict | `Task` | the author of the `Research` issue | the document |
| An indicator alert | `Task` | `indicators` (`indicators.md`) | the indicator and the delivery |

A style nit (a name, a blank line, a comment) with no effect on behaviour is not an item: the reviewer leaves it out (`nf-review`, Do not report). An item must be worth a coder's session; a nit that reaches intake is a **Decline** with that reason.

Anything else is a `Task` from the owner. Few sources are written by an agent, and a script or hook writes the rest: no agent runs only to capture a signal.

## The five flags

Read the item and, at most five minutes, the code or the Linear records it names. Answer yes or no:

- **A**: the acceptance can be written now, as a command or an observation.
- **B**: it is one concern, one pull request, within a budget of two hours.
- **C**: no choice remains that changes what a user, a person or an agent, sees or must learn, nor a shape of data, a contract or a dependency.
- **D**: nothing must be found out first (a fact, a measure, a trial).
- **E**: one delivery of at most 3 days of appetite is enough. A measure is needed only when several deliveries are (initiative).

## The route

| Flags | Route | What is written |
| --- | --- | --- |
| A, B, C, D all yes | **Ticket** | the item becomes a `Todo` ticket (`templates/ticket.md`); in an active delivery it joins it, otherwise it is a one-shot fix with no project |
| B or C or D no, E yes | **Delivery** | a delivery in `Backlog` (`templates/delivery.md`), its Brief started, the item linked as its origin; the gate lines Research, Design and Spec proposed (`frame.md`, Gates): a pool issue where D, C or a structure is no, `none, <why>` otherwise |
| E no | **Initiative** | an initiative `Proposed` (`templates/initiative.md`) with its pitch table to draft; the item linked as a resource |
| A, B, C yes or no, D no (a fact, a measure or a trial must come first) and E yes, when one answered question would settle the route | **Spike** (before Delivery) | a ticket of kind `Spike` with its question and a timebox (`templates/ticket.md`, Spike); its verdict comes back as a new item |
| a duplicate, or already settled by a decision | **Duplicate**, or **Decline** | status `Duplicate` or `Canceled`, with the link or the reason in one line |
| not enough to judge, and one fact would settle it | **Ask** | one question to the person, with a recommended answer (below) |
| true but not now | **Park** | snoozed (Linear's snooze) until a date or an event |

If an active delivery already covers the item, it becomes a ticket of that delivery (or a line of its description): no new delivery. If it contradicts a document of that delivery, ask the owner once.

Ties go to the smaller route and are corrected by escalation, never the other way: a ticket that grows is cheap to promote, a delivery opened for nothing costs its pool issues.

A proposed delivery or initiative is accepted only by the owner (`model.md`, Owner-only moves). A ticket is accepted (`Todo`) without asking when its source is the owner, a hook or a script, and when A to D are yes. Any other item keeps `Triage` with its proposed route in a comment, and goes to the owner in the digest. Intake does not set points: `nf-plan` does.

## Escalation and demotion

- A ticket that breaks its budget, or whose author stops with a question (`messages.md`, Stopped), returns to `Triage` with its flags re-answered and the route one step up. Its work is kept.
- A delivery whose breakdown gives more than 6 tickets, or more than 3 days of appetite, is an initiative of several deliveries.
- A delivery whose three gate lines all come out `none` was a ticket: demote it.
- A decision of the owner on a route is final for that item.

## Questions

At most two per item, asked once, in one message, each with a recommended answer and what follows from it. Ask only when the answer changes the route or the scope: "Is this one ticket (recommended) or part of the display rework?". While a question is open the item is `Human`. A ticket may include the same defect where it also occurs, never another concern. Never ask for what the code, Linear or the item already say. A tiny item gets none.

## Aging

- The steer digest (`nf-steer`) lists `Triage` items older than 7 days with their proposed route. At 14 days an item with no route is snoozed for 30 days with the comment `Aged: snoozed`. Nothing is declined by age.
- A parked item that wakes is sorted again from the flags.
- Nothing stays in `Triage` past the end of the delivery during which it was created: `indicators` lists it.

## Links

- The item is *related to* what it came from (ticket, review, spike) and carries `From:` in `Details`.
- A routed item gets `Routed: <NF-n | P-NF-n | initiative | this item>` and its flags in one comment and its status follows the route: `Todo` (it is the ticket), or `Canceled` with that comment (it produced a delivery or an initiative, whose description says `Origin: NF-n`).
- A duplicate is `Duplicate` of the earlier item, which gains a comment with the new evidence.

## Who does what

Deterministic (script or hook, 0 tokens): create the item from a source, fill `Source`, `Dedupe`, compute the age, search for an item with the same key, snooze, list the digest, write the `Routed` comment. The agent (Sonnet is enough) does only the five flags, the text of the item or ticket, and the question.
