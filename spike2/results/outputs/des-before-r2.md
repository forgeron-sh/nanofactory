# Design drafts for P-NF-12 "Saved carts" (Feature delivery). Drafts, nothing created in Linear.

Everything the owner said is taken as written. Everything the owner did not say is an open question inside the issue that needs it. No recommendation is made on those: the options are listed so the owner can choose. I have not read the shop code, so what it does today (stock check, `Cart.from_dict`) is stated as "to be checked", never assumed.

-----

## Delivery details (P-NF-12, to add to its description)

- Design: milestone
- Appetite: not set here (the owner's to set when they start the delivery).
- Exit criteria, design part: every issue of `Design` is closed with an answer.
- Last exit criterion, Updates: Product, feature `Saved carts` (finished) and its proofs; glossary terms `saved cart`, `cart code`; Architecture, section `Components` (the saved-cart store). To be confirmed by planning once the decisions are accepted.

-----

## Milestone: Design (first in the project's order)

- Outcome: the choices the Saved carts delivery builds on are settled: where saved carts are stored, how the code is made and given, how long a cart lives, what a restore does about stock and prices, whether a code or a cart can be used again or edited, and what the commands and the stored record look like.
- Done when: every issue of `Design` is closed with an answer (decisions `Done` with their Delta applied; the spike `Done` with its Verdict and its Research document).
- Holds no product code. Its issues carry no planned points.
- The execution tickets go in later milestones, in `Backlog`, each blocked by the design issue it builds on. They are not drafted here.
- Order of work: the spike (DES-8) and the decisions can run together; DES-2 and DES-3's open points wait for the owner's answers; the spike is *related to* DES-1, DES-2, DES-4, DES-5, DES-6, DES-7 and feeds them.

Design issues of this milestone:

| Id (draft) | Kind | Title |
| --- | --- | --- |
| DES-1 | Decision, architecture | Saved carts are stored in [to choose: a folder of files, one file, or other] |
| DES-2 | Decision, product | Whoever has the code gets the saved cart, and the code is short enough to read out over the phone |
| DES-3 | Decision, product | A saved cart older than 30 days disappears |
| DES-4 | Decision, product | A restored cart never contains a sku that is out of stock now |
| DES-5 | Decision, product | A code can be used [to choose: once or more than once] |
| DES-6 | Decision, product | A saved cart [to choose: can or cannot] be edited after saving |
| DES-7 | Decision, product | A restored cart whose prices changed [to choose: keeps the saved prices, takes the current prices, or other] |
| DES-8 | Spike, concept | What should saving and getting back a cart look like on the command line and in the stored record? |

No bench: no choice here depends on a measurement the owner asked for. If the owner wants the storage options measured, DES-1 gets a bench first.

-----

## DES-1 Saved carts are stored in [to choose: a folder of files, one file, or other]

Kind: Decision, status In Review (proposed). Milestone: Design. Related to: DES-8, DES-3.

## Context

A saved cart must outlive the process that saved it, for days (owner: "Later means days, not minutes"). The library has no accounts and no database and uses the standard library only (given in the request). The owner has not decided where saved carts are stored: this decision is open until they choose.

## Decision

Open. The owner chooses; nothing below is chosen yet.

1. Saved carts are stored in: [to choose].
2. Fixed by what the owner already said, whatever is chosen: no database, standard library only, no accounts; the cart is kept as `Cart.to_dict` gives it and read back with `Cart.from_dict` (to be checked in the code); money stays integer cents; storage must let a cart be found by its code and let carts older than 30 days disappear (DES-3).
3. Open sub-question, to answer with the choice: where the store lives (a path given by the caller, a default path, an environment variable) and who may write there.

## Options set aside

None set aside yet. Options named by the owner or the request: a folder of files (one per cart); one file holding all carts. Other options are not excluded: "something else" is the owner's word. Each option's consequence is listed below so the choice can be made; none is recommended.

## Consequences

- Folder of files: a cart is found by file name; removing an old cart is removing a file; two saves at once do not touch the same file (to verify).
- One file: one place to look at; every save rewrites or locks the whole file; two saves at once need care (to verify).
- Either way the store is a format other programs may read (see DES-8).

## Delta

- `+ ARC-nnnn` Component: saved-cart store, with its location and its record format (once chosen)

## Details

- Kind: architecture
- Gain: carts survive days with no database and no new dependency.
- Risk: lost or corrupted carts if concurrent saves are not handled (depends on the choice).
- Size: S, meaning one small module and its tests.
- Review if: accounts or a database arrive.
- From: the owner

-----

## DES-2 Whoever has the code gets the saved cart, and the code is short enough to read out over the phone

Kind: Decision, status In Review. Milestone: Design. Related to: DES-1, DES-8.

## Context

Owner: "No accounts yet, so there is no login. Whoever has the code gets the cart." and "I want a short code to give back, something a person can read out over the phone."

## Decision

1. Saving a cart gives back a code.
2. The code is the only thing needed to get the cart back: no login, no other proof.
3. The code is short and can be read out over the phone.
4. Open, not decided by the owner: the exact form of the code (length, which characters; for example whether characters that sound or look alike are left out); how many carts the store may hold without codes colliding; whether the code is typed on the command line or given in some other way (the spike DES-8 shows the options, the owner chooses).
5. Consequence the owner should see: anyone who learns or guesses a code gets that cart. The shorter the code, the easier to guess. This is why point 4 matters; it is not decided here.

## Options set aside

None yet: the forms of the code are open (point 4).

## Consequences

Easier: no account system needed. Harder: no way to tell who is asking; no way to list "my carts".

## Delta

- `+ FEAT-nnnn` Saved carts: save a cart and get a code; get the cart back with the code
- `+ GLO-nnnn` term `cart code`

## Details

- Kind: product
- Gain: a shopper can come back with nothing but a code.
- Risk: a short code can be guessed or collide.
- Size: S, one small module.
- Review if: accounts exist.
- From: the owner

-----

## DES-3 A saved cart older than 30 days disappears

Kind: Decision, status In Review. Milestone: Design. Related to: DES-1.

## Context

Owner: "Carts older than 30 days disappear."

## Decision

1. A saved cart older than 30 days disappears: its code no longer gives a cart.
2. Open, not said by the owner: what "older" counts from (the time of saving is the plain reading; whether a restore or an edit restarts it is not said); whether "disappear" means the record is deleted, or only that it can no longer be restored; when it happens (at the moment someone asks for it, in a clean-up run by someone, or both); what a person who asks with an expired code is told, and whether that differs from a code that never existed.

## Options set aside

None yet.

## Consequences

The store does not grow without limit. Whether expiry needs a scheduled job depends on the open points above and on DES-1.

## Delta

- `~ FEAT-nnnn` Saved carts: a cart older than 30 days disappears

## Details

- Kind: product
- Gain: bounded storage, nothing kept for ever.
- Risk: a shopper loses a cart on day 31 without warning.
- Size: XS.
- Review if: the owner wants another duration or a warning.
- From: the owner

-----

## DES-4 A restored cart never contains a sku that is out of stock now

Kind: Decision, status In Review. Milestone: Design. Related to: DES-7, DES-8.

## Context

Owner: "I do not want the stock rule to be broken when a cart comes back: a sku that is out of stock now must not slip in."

## Decision

1. Getting a cart back applies the same stock rule as adding to a cart today, using the stock as it is at the moment of the restore, not at the moment of the save.
2. A sku that is out of stock at the restore is not in the restored cart.
3. To be checked in the code before the tickets are written (not known to this design): where the stock rule lives today, and whether `Cart.from_dict` can bypass it. If it can, restore must not go through a path that bypasses it.
4. Open, not said by the owner: what the shopper gets when some lines are refused (the cart without those lines and a message naming them; or the whole restore refused); what happens to a line whose quantity is only partly in stock (kept at the available quantity, or dropped); whether the refused lines stay in the saved cart for a later restore.

## Options set aside

None yet for point 4.

## Consequences

A restored cart can differ from the saved one. The shopper must be told, or the difference is silent (the spike DES-8 shows the output).

## Delta

- `~ FEAT-nnnn` Saved carts: restore applies the stock rule of the moment

## Details

- Kind: product
- Gain: the stock rule holds on every path into a cart.
- Risk: a path into a cart that bypasses the rule.
- Size: S.
- Review if: the stock rule changes.
- From: the owner

-----

## DES-5 A code can be used [to choose: once or more than once]

Kind: Decision, status In Review. Milestone: Design. Related to: DES-2, DES-3.

## Context

The owner has not said whether a code can be used twice. The answer changes what the store does after a restore and what a lost or shared code allows.

## Decision

Open. The owner chooses.

1. A code can be used: [to choose].
2. Consequence to read before choosing: if a code works once, a restore removes (or marks) the saved cart, so a failed restore must not lose it; if it works many times, the cart stays until it disappears after 30 days (DES-3), and anyone with the code can restore it again.

## Options set aside

None yet. Options: once; more than once until it disappears.

## Consequences

See point 2. Not chosen by this design.

## Delta

- `~ FEAT-nnnn` Saved carts: a code is used [once | many times]

## Details

- Kind: product
- Gain: fixed by the choice.
- Risk: a lost cart (once) or a cart anyone can take again (many).
- Size: XS.
- Review if: accounts exist.
- From: the owner (open question)

-----

## DES-6 A saved cart [to choose: can or cannot] be edited after saving

Kind: Decision, status In Review. Milestone: Design. Related to: DES-3, DES-5.

## Context

The owner has not said whether the saved cart can be edited after saving (for example by saving again under the same code).

## Decision

Open. The owner chooses.

1. After saving, the saved cart [to choose: can or cannot] be changed.
2. If it can: by what means is open (same code overwritten, or a new code), and whether a change restarts the 30 days (DES-3).
3. If it cannot: a changed cart is saved as a new cart with a new code.

## Options set aside

None yet.

## Consequences

Not chosen by this design.

## Delta

- `~ FEAT-nnnn` Saved carts: a saved cart [can | cannot] be edited

## Details

- Kind: product
- Gain: fixed by the choice.
- Risk: overwriting a cart by someone else who has the code (if it can be edited).
- Size: XS.
- Review if: accounts exist.
- From: the owner (open question)

-----

## DES-7 A restored cart whose prices changed [to choose: keeps the saved prices, takes the current prices, or other]

Kind: Decision, status In Review. Milestone: Design. Related to: DES-4.

## Context

The owner has not said what happens when prices changed between the save and the restore. Money is in integer cents (given).

## Decision

Open. The owner chooses.

1. A restored cart is priced with: [to choose].
2. Open with it: whether the shopper is told of a difference.
3. Where prices come from today is to be checked in the code: if a cart stores only skus and quantities, there may be nothing to keep (to verify; not assumed).

## Options set aside

None yet. Options: the prices saved with the cart; the current prices; the current prices with a notice of the difference.

## Consequences

Not chosen by this design.

## Delta

- `~ FEAT-nnnn` Saved carts: restore prices [saved | current]

## Details

- Kind: product
- Gain: fixed by the choice.
- Risk: a total the shopper did not expect.
- Size: XS.
- Review if: prices become dated or per customer.
- From: the owner (open question)

-----

## DES-8 What should saving and getting back a cart look like on the command line and in the stored record?

Kind: Spike, type `concept`. Status: Backlog (asked). It becomes `Todo` when its criteria are approved by the owner if the team is in `hitl` mode, and in any case when everything below is written. Milestone: Design. Related to: DES-1, DES-2, DES-4, DES-5, DES-6, DES-7 (feeds them).

## Question

What should the commands to save a cart and to get it back look like (flags, input, output, messages), and what record does the store hold, so that the owner can choose the open points of DES-1, DES-2, DES-4, DES-5, DES-6 and DES-7?

## Hypothesis

A person can save a cart and get it back with the code alone, with one command each, and every case the decisions leave open (expired code, unknown code, sku out of stock, price changed, second use of a code) can be shown in the output of those commands in a few lines.

## Baseline

Today: `python3 -m shop report` reads a cart JSON on stdin and nothing is saved. The result is compared with that: saving and restoring by hand with `Cart.to_dict` and `Cart.from_dict` in a file.

## Criteria

| Criterion | Kind | Threshold | How it is measured |
| --- | --- | --- | --- |
| Research document shows, as text, the commands to save and to get back a cart, with their flags, input and output | gate | passes or fails | read by the owner |
| It shows the case of a code typed on the command line AND at least one other way to give it (which ones is for the spike to propose; the owner has not chosen) | gate | passes or fails | read by the owner |
| It shows the output for each case: success, unknown code, expired cart, a sku out of stock, a price that changed, a second use of the code | gate | passes or fails | read by the owner |
| It shows the stored record for each storage option the owner named (a file per cart, one file), as readable text | gate | passes or fails | read by the owner |
| It shows 3 example codes in each form proposed, written so they can be read aloud | gate | passes or fails | read by the owner |
| Each variant shown for an open point is labelled as an option, not as the choice | gate | passes or fails | read by the owner |
| The code of the prototype uses the standard library only and money in integer cents | gate | passes or fails | read of the branch |

## Protocol

Build a throwaway prototype of the two commands on the branch `spike/<ID>-saved-carts-interface`, one folder per variant, with sample carts written by hand (a cart with an in-stock sku, one out of stock, one whose price differs). Record the real output of each variant for each case in the `Research` document. Nothing is merged. The stock rule and price source are used as the shop code has them; if they cannot be called from the prototype, the spike says so as a finding. Machine and versions are recorded with the outputs.

## Out of scope

Choosing for the owner. Changing product code. Accounts, a database, a network service. Deciding the code's final length or alphabet beyond the examples. Writing the execution tickets.

## Details

- Type: concept
- Budget: 90 min
- Feeds: DES-1, DES-2, DES-4, DES-5, DES-6, DES-7
- From: the owner

Its result is a document `Research: Saved carts interface` (kind `concept`) in the drive of P-NF-12, with the Verdict label, and each condition of a `conditional` verdict becomes a ticket in `Triage` or a proposed decision related to the spike.
