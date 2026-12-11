# The proof

## The proof: the end of a delivery or an initiative

A delivery does not close with an update left undone (NF-66). Before its `Delivery summary`, its landing (`nf-land`, NF-111) reads its **Updates** line item by item: each feature row, each proof page (made first if still `owed`), each glossary term and each section of `Architecture` is either applied, with where, or the delivery stays open and the owner is told what is left. The summary's `Updates` section keeps the result.

A delivery ends with two versions of one proof (NF-61): its `Delivery summary`, the record, written for agents; and a **proof page**, a visual page for people and management, built from `templates/proof.html`. The summary's first line links the page. The page shows the summary and carries nothing that Linear lacks; it is not deep technical, and it is not a slide deck. An initiative that is completed ends the same way: an `Initiative summary` in its drive (`templates/initiative-summary.md`), whose first line links its proof page, at the level of the outcome: its measure, its deliveries, one proof for each.

The page keeps the art direction of the template: white ground, emerald for what is proved, pale pink for what fails safely, black ink, Schibsted Grotesk for the text, a monospace face for terminals. Its sections, in order: the outcome in one sentence and up to four key figures; one diagram of what was delivered; two to four proofs, each a claim with its evidence beside it; how the work went, as a timeline of the tickets; what comes next, including what is not delivered; the sources. It is written in the language `Configuration` names, and published where `Configuration` says (`setup.md`, Where things are).

The evidence follows four rules:

- **A capture is real**: made from the default branch, after the merge (for a delivery, the landing's merge), at a named commit, and never edited. It is a terminal output rerun with its colours (converted by `ansi2html.py`, never retyped), a screenshot of an interface, or a rendered output. An excerpt is cut at whole lines and says so.
- **Every figure gives its source, its date and its scope.** A figure without them is left out.
- **What cannot be shown is said, never drawn**: on the page and in the summary.
- **The summary keeps the same proofs as text**: the claim, the command, the commit, and the output in a code block.

The team's drive keeps the `Deliveries` index (`templates/deliveries-index.md`): one line per completed delivery and initiative, newest first, with its date, its name, its outcome in one sentence, and links to its summary and its proof page. Planning adds the line in the same step as the summary.

## The feature proof

A delivery proof shows what a delivery changed; nothing shows what a feature is today. For each **finished** feature of `Product` there is a **feature proof** (NF-66): a page built from `templates/feature-proof.html`, in the language `Configuration` names, published where it says. It has the art direction and the four rules of the delivery proof above (real captures from the default branch at a named commit, converted by `ansi2html.py`; figures with source, date and scope; gaps said, never drawn; checked at 1280 and 400 px), and carries nothing that Linear and the repository lack.

**When.** It is made when the feature is finished, and remade when a change to the feature is finished; at no other time. It is made after the merge, on the default branch, never on a ticket's or a delivery's branch. A ticket that finishes or changes a feature therefore names `Proof owed: <feature>` in its **Done**, with its delta; the delivery's landing (`nf-land`) sets the `Proof` cell to `owed` with the delta, makes the page after the landing's merge and writes its link, the commit and the date in the cell, before the delivery is `Completed` (its **Updates** line names it).

**The schema.** The same six sections in the same order, whatever the feature:

- **A. Identity card**: name, kind, status, verified at (default branch, commit, date), tests (command, counts, same commit), for whom.
- **B. In 30 seconds**: how one uses it, in at most three steps.
- **C. Demonstration**: one to four modules, chosen from the catalogue by the feature's kind. The modules used are shown as chips, and the unused ones greyed.
- **D. Guarantees**: what tests verify, each with its ticket; what is not guaranteed yet.
- **E. History**: the deliveries and tickets that built or changed the feature, newest first, each with its merge commit; a delivery links its own proof page.
- **F. Sources.**

**The module catalogue:**

| Module | Content |
| --- | --- |
| terminal | real captures |
| states | the outcomes side by side (exit codes, results), the safe failures in pale pink |
| contract | an excerpt of a machine format and its version |
| configuration | what a user writes |
| screen | screenshots |
| measure | before and after, each figure with its source, date and scope |
| flow | the steps of a process, with a link to a real example artefact |

**Kind to modules** (the default; another choice is said in the page):

| Kind | Modules |
| --- | --- |
| command | terminal, states, contract, configuration |
| interface | screen, flow, states |
| optimisation | measure, terminal |
| library or API | contract, terminal |
| organisation or method | flow, plus an example artefact |
