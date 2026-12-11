# Draft: Design of delivery P-NF-12 "Saved carts" (Feature)

Source: owner (Ely), request for the shop library. Drafts only, nothing created in Linear. Everything the owner did not say is an open question, not a choice.

## Delivery details (Design line)

- Design: milestone
- Gate: no execution ticket of P-NF-12 is `Todo` until every issue of `Design` is closed with an answer. Execution tickets go in later milestones, in `Backlog`, each blocked by the design issue it builds on.

-----

## Milestone: Design

- Outcome: where saved carts live, what the code is and how it is checked, how expiry works, how a restored cart meets the stock rule, what the save and restore interface looks like, and the answers to the product questions the owner left open (price change, second use, edit) are all settled.
- Done when: every issue of `Design` is closed with an answer (decisions `Done` with their Delta applied; spike `Done` with its Verdict and its `Research` document).
- Holds no product code. Its issues carry no planned points.

## Facts given by the owner (inputs to every issue, not to be re-decided)

1. A shopper puts a cart aside and gets it back later; later means days, not minutes.
2. No accounts, no login: whoever has the code gets the cart.
3. A short code a person can read out over the phone.
4. A cart older than 30 days disappears.
5. The stock rule must not be broken when a cart comes back: a sku out of stock now must not slip in.
6. Context: `Cart` with `to_dict`/`from_dict`, `python3 -m shop report` reads a cart JSON on stdin, no database, standard library only, money in integer cents.

-----

# Issue 1 (decision, kind architecture) [In Review]

**Title:** Saved carts are kept in a store chosen by the owner, behind one small interface

*(Title to be finalised once the owner chooses; it must stay true once accepted.)*

## Context

"Saved carts" needs somewhere to keep a cart for days. The library has no accounts, no database and uses only the standard library. The owner has not said where carts are stored: a folder of files, one file, or something else. This is open and is not guessed here.

## Decision

1. OPEN, owner to choose: where saved carts are stored (see options).
2. OPEN, owner to choose: where the store is located (a path given by the caller, an environment variable, a default) and whether the caller can override it.
3. Whatever is chosen, the store is reached through one small interface (save a cart under a code, load by code, delete by code, list for expiry), so that the choice can change later without touching callers. (Proposed by the design; the owner may strike it.)
4. A saved cart is stored as the output of `Cart.to_dict` and rebuilt with `Cart.from_dict`; money stays in integer cents. (Follows from the existing library.)

## Options set aside

Nothing is set aside yet; the options below wait for the owner:

- A. A folder of files, one JSON file per code. Expiry by file age is easy; concurrent saves do not touch each other; a person can inspect or delete a file by hand.
- B. One file holding all carts. One place to look, but every save rewrites or locks the whole file; a corrupt write can lose every cart.
- C. Something else, to be named by the owner (for example the standard library `shelve` or `sqlite3`; this is an option to ask about, not a recommendation, and the owner said "no database").

## Consequences

Cannot be stated until the owner chooses. It fixes how expiry (issue 3) and the concurrent-use behaviour are built.

## Delta

- `+ FEAT-nnnn` Saved carts (store kind to be filled once chosen)
- `~ Architecture, section Components`: a cart store

## Details

- Kind: architecture
- Gain: carts survive for days with no account and no database.
- Risk: a store that loses or corrupts carts; a store location the shopper cannot reach.
- Size: S
- Review if: accounts or a database are introduced; the number of saved carts makes scanning slow.
- From: the owner (Ely)

**Open questions for the owner:** where are the carts stored (folder of files, one file, other)? Where is the location configured?

-----

# Issue 2 (decision, kind product) [In Review]

**Title:** A saved cart is retrieved with a short, readable code that is the only key

## Context

The owner said: no login, whoever has the code gets the cart; the code is short and a person can read it out over the phone. Not said: whether the code is typed on the command line or entered another way; the exact length and alphabet; whether a code can be used twice.

## Decision

1. The code is the only credential: anyone holding a valid code can load that cart. (Owner.)
2. The code is short and readable aloud over the phone. (Owner.) Exact form is a proposal to settle with the concept spike (issue 5) and the owner: an alphabet without look-alike or ambiguous characters when spoken (for example 0/O, 1/I/l), a fixed length, case-insensitive.
3. Codes are generated so that they cannot be guessed by trying a few; the length must be chosen with that in mind, since the code is the only protection. How many carts exist and what guessing rate is acceptable is OPEN and is a question for the owner (no figure is assumed here).
4. OPEN, owner to choose: can a code be used twice (restore without consuming it) or once only (restoring uses it up)?
5. OPEN, owner to choose: how the code is given to the program (a command line argument, standard input, or other). The concept spike shows the options.
6. A code that is unknown, expired or malformed gives the same kind of answer to the caller, which says it does not exist or has expired and nothing about other carts.

## Options set aside

- Long unreadable identifiers (for example a full UUID): rejected, they fail the "read out over the phone" need.
- Codes derived from the cart content: not proposed, two shoppers with the same cart would share a code, which breaks "whoever has the code gets the cart" in the wrong direction.
- Single use versus reusable: wait for the owner.

## Consequences

Easier: no accounts needed. Harder: anyone who learns a code reads the cart; a code seen over the phone cannot be revoked by identity. A short code has a small space, so guessing resistance is a real design limit that the owner must accept knowingly.

## Delta

- `+ FEAT-nnnn` Saved cart code
- `+ glossary` saved cart code

## Details

- Kind: product
- Gain: a shopper can come back with nothing but a code.
- Risk: a guessed or leaked code gives access to a cart.
- Size: S
- Review if: accounts are added; any abuse of guessing is seen.
- From: the owner (Ely)

**Open questions for the owner:** reuse of a code; how the code is typed; acceptable guessing risk.

-----

# Issue 3 (decision, kind architecture) [In Review]

**Title:** Saved carts older than 30 days are no longer returned and are removed

## Context

The owner said carts older than 30 days disappear. Not said: from when the 30 days count (save time only, or last restore), who removes the file or entry and when (on each access, on each save, by a separate command), and which clock.

## Decision

1. A cart is expired when its age exceeds 30 days. (Owner.)
2. A cart that is expired is never returned, even if its entry has not yet been physically removed. (Follows from "disappear".)
3. OPEN, owner to confirm: age is counted from the moment of saving. (Counting from last use would let a cart live for ever; the owner said 30 days, so saving time is the reading that matches the words, but it is not confirmed.)
4. OPEN: the moment of physical removal (at access, at save, or by a separate cleaning command). Depends on issue 1.
5. The save time is stored with the cart, and the current time is passed in or read in one place only, so that expiry can be tested without waiting 30 days.
6. The exact boundary (day 30 exactly) is fixed in the ticket that builds it, with a test, and is OPEN to the owner if it matters.

## Options set aside

Never removing carts, or counting from last use: they contradict "disappear after 30 days" or are unconfirmed.

## Consequences

Tests must control time. A store that is never read keeps expired data unless a cleaning step exists.

## Delta

- `+ FEAT-nnnn` Saved cart expiry (30 days)

## Details

- Kind: architecture
- Gain: bounded storage, and the owner's retention rule is kept.
- Risk: an expired cart returned by mistake, or a cart lost earlier than 30 days through a time error.
- Size: S
- Review if: the owner changes the 30 days.
- From: the owner (Ely)

-----

# Issue 4 (decision, kind product) [In Review]

**Title:** A restored cart is checked against current stock and a sku out of stock is not put back

## Context

The owner said: the stock rule must not be broken when a cart comes back; a sku out of stock now must not slip in. Not said: what the shopper sees when a line is refused (a whole restore refused, or the line dropped with a message); what happens to a line whose quantity is partly available; what happens when the saved cart's prices changed; whether a restored cart can be edited after.

## Decision

1. Restoring goes through the same stock rule as adding to a cart, not through a path that skips it. A sku out of stock at restore time is never in the restored cart. (Owner.)
2. The check is made at restore time with the stock of that moment, not at save time. (Follows from "now".)
3. OPEN, owner to choose: when a line cannot be restored, is the cart restored without that line and the shopper told which lines were left out, or is the whole restore refused?
4. OPEN, owner to choose: a line whose sku is in stock but not in the saved quantity: reduced to what is available, or left out, or refused?
5. OPEN, owner to choose: a saved cart whose prices changed: keep the saved price, use the current price (and tell the shopper), or refuse? Money stays in integer cents in every case.
6. OPEN, owner to choose: can the saved cart be edited after saving (the stored copy changed), or is it only a snapshot that is restored into an ordinary editable cart?
7. The result of a restore tells the caller what was kept and what was left out, so nothing disappears silently. (Proposed, owner may strike.)

## Options set aside

Skipping the check to restore the cart exactly as saved: contradicts the owner.

## Consequences

The restore needs access to the stock source the library already uses; how the stock rule is exposed to the restore is to be read from the existing code by the ticket that builds it (not looked at in this design).

## Delta

- `+ FEAT-nnnn` Restored cart respects stock
- `~ CNV-nnnn` stock rule applies also on restore (if the stock rule is in Product)

## Details

- Kind: product
- Gain: the stock rule has no way around it.
- Risk: a shopper finds fewer lines than they saved.
- Size: M
- Review if: the stock rule changes.
- From: the owner (Ely)

**Open questions for the owner:** whole refusal or partial restore; partial quantity; price changed; editing the saved cart.

-----

# Issue 5 (spike, type concept) [Backlog until the owner approves criteria in hitl mode; Todo when framed]

**Title:** What should saving a cart and getting it back look like?

## Question

What are the commands, flags, inputs, outputs and stored file format by which a shopper saves a cart and gets it back with a code?

## Hypothesis

A save step that prints one short code, and a restore step that takes that code and prints the cart, fit with the existing `python3 -m shop report` (cart JSON on stdin), and a person can read the code aloud without error.

## Baseline

Today: `Cart` with `to_dict`/`from_dict` and `python3 -m shop report` reading a cart JSON on stdin; there is no way to keep a cart. The baseline for the interface is "the shopper keeps the cart JSON themselves".

## Criteria

| Criterion | Kind | Threshold | How it is measured |
| --- | --- | --- | --- |
| Each of save and restore is shown as a command with its flags, its input, its output and its errors (unknown code, expired code, out-of-stock line, bad input) | gate | passes or fails | the Research document lists each, with a sample run written as text |
| The mock-up shows at least two ways of giving the code (the owner has not chosen), for example an argument and standard input | gate | passes or fails | the Research document shows both |
| The code candidates are readable aloud: no two characters of the alphabet are easily confused when spoken | gate | passes or fails | the alphabet is listed and each ambiguous pair is checked by reading, and called a judgement |
| The restore output shows what was kept and what was left out because of stock | gate | passes or fails | mock-up output for a cart with one out-of-stock line |
| The saved file format is shown with its fields (cart as `to_dict`, save time, code) | gate | passes or fails | a sample file written in the document |
| The way the restored cart feeds `python3 -m shop report` is shown | gate | passes or fails | a mock-up pipeline |
| The mock-up changes no product code | gate | passes or fails | the diff of the spike branch under the product paths is empty |

## Protocol

Write the interface as text mock-ups (commands, outputs, a sample stored file) in a throwaway folder on the branch `spike/<ID>-saved-carts-interface`, one folder per variant of how the code is given. No product code is touched. Run each sample by reading it against the existing `report` command's input format. Nothing is measured; every result is a judgement and is called one. Present the variants to the owner for a choice.

## Out of scope

Choosing the storage (issue 1); deciding single versus repeat use (issue 2); building any command in the library; accounts.

## Details

- Type: concept
- Budget: 60 min
- Feeds: issues 2 and 4, and the execution tickets of the interface
- From: the owner (Ely)

-----

# Issue 6 (spike, type feasibility) [Backlog; only if the owner picks a store whose behaviour is unknown]

**Title:** Can two shoppers save carts at the same time without losing either?

## Question

Does the store chosen in issue 1 keep both carts when two saves run at the same time?

## Hypothesis

With one file per code, two saves do not touch each other; with one shared file they can overwrite each other.

## Baseline

A single save at a time, with no concurrency handled.

## Criteria

| Criterion | Kind | Threshold | How it is measured |
| --- | --- | --- | --- |
| After N concurrent saves, every code loads its own cart | gate | passes or fails | a script saves N carts from N processes and loads each |
| No two saves return the same code | gate | passes or fails | the same script, codes compared |
| No partial or corrupt entry is left | gate | passes or fails | every entry parses with `from_dict` |

N is OPEN: it depends on how many shoppers the owner expects at once, which was not said. It must be written before this spike is `Todo`.

## Protocol

Throwaway code on `spike/<ID>-store-concurrency`, standard library only, one folder per store option under test, the machine and versions noted with every result.

## Out of scope

Changing product code; network storage.

## Details

- Type: feasibility
- Budget: 45 min
- Feeds: issue 1
- From: the owner (Ely)

**Note:** if the owner's choice makes concurrency a non-issue, this spike is `Canceled` with one line of why.

-----

# Execution tickets (not written; they wait for the gate)

Listed only to show the order. Each is created in `Backlog`, blocked by the design issue it builds on, after `Design` closes:

- the store (blocked by issue 1)
- code generation and checks (blocked by issues 2 and 5)
- expiry (blocked by issue 3)
- restore with the stock rule (blocked by issue 4)
- the commands (blocked by issue 5)

# Open questions, all in one place (to be put to the owner)

1. Where are carts stored: a folder of files, one file, or something else? Where is it configured?
2. Is the code typed on the command line or given another way?
3. What happens to a saved cart whose prices changed?
4. Can a code be used twice?
5. Can the saved cart be edited after saving?
6. Partial stock: refuse the restore, drop the line, or reduce the quantity?
7. Does the 30 days count from the save only?
8. How many carts and how many simultaneous shoppers are expected, and what guessing risk for the code is acceptable?
