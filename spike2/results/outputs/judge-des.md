# Request and what the owner said
# Design request, and what the owner (Ely) already said

Feature to design for the shop library: "Saved carts". Context: the shop library has `Cart` (with `to_dict`/`from_dict`), a `python3 -m shop report` command (reads a cart JSON on stdin), no accounts, no database, standard library only, money in integer cents. This is a design for a Feature delivery (P-NF-12) that has not started.

The owner is away. What the owner has said, in their own words:
- "A shopper can put a cart aside and get it back later. Later means days, not minutes."
- "No accounts yet, so there is no login. Whoever has the code gets the cart."
- "I want a short code to give back, something a person can read out over the phone."
- "Carts older than 30 days disappear."
- "I do not want the stock rule to be broken when a cart comes back: a sku that is out of stock now must not slip in."
- Not decided / unknown (do NOT guess, write them as open questions): where the carts are stored (a folder of files? one file? something else); whether the code is typed on the command line or in some other way; what happens to a saved cart whose prices changed; whether a code can be used twice; whether the saved cart can be edited after saving.


=== CANDIDATE D1 ===
# Design: Saved carts (Feature delivery P-NF-12)

Status: draft, not started. The owner (Ely) is away. Anything the owner did not say is listed under Open questions and is not decided here.

## Context

The shop library has `Cart` with `to_dict`/`from_dict`, and a `python3 -m shop report` command that reads a cart JSON on stdin. There are no accounts and no database. The library uses the standard library only. Money is integer cents.

## Goals (from the owner)

1. A shopper can put a cart aside and get it back later. Later means days, not minutes.
2. There is no login. Whoever has the code gets the cart.
3. The code is short and a person can read it out over the phone.
4. Carts older than 30 days disappear.
5. The stock rule must not be broken when a cart comes back. A sku that is out of stock now must not slip in.

## Non-goals

- Accounts, login, ownership of a cart by a person.
- Anything the owner has not asked for (sharing, merging carts, notifications).

## Proposed design

These points follow from the owner's statements and the constraints. They do not depend on the open questions.

### Operations

- `save(cart) -> code`: serialises the cart with `Cart.to_dict`, stores it with a creation time, and returns a short code.
- `restore(code) -> Cart`: finds the saved cart, refuses it if it is older than 30 days, rebuilds it with `Cart.from_dict`, then applies the stock rule (below).

### Code

- Short and easy to say aloud. Use an alphabet without look-alike characters (no 0/O, 1/I/l) and no case sensitivity, so it can be read over the phone.
- It is the only secret, since whoever has it gets the cart. It therefore needs enough randomness to be hard to guess. Use `secrets` from the standard library. The length is a trade-off between ease of reading and guessability, and a length is proposed in the open questions rather than fixed here.
- A wrong or expired code returns the same error, so a caller cannot tell the two apart.

### Expiry

- Each saved cart carries its creation time. A cart older than 30 days is treated as gone on `restore`, whether or not it has been physically deleted yet.
- Physical deletion of expired carts happens on `save` and `restore`. There is no background process, since the library has none. This depends on the storage choice (open question 1).
- The clock is injectable so tests do not wait 30 days.

### Stock rule on restore

- Stock is checked at restore time against current stock, never against stock at save time.
- A sku that is out of stock now is not added to the restored cart. The rule that already applies when adding to a cart is reused, not copied, so the two cannot drift.
- How the shopper is told that a line was left out is not specified by the owner. The design returns the restored cart together with the list of skus that were left out, and leaves the wording to the caller.
- Quantities that exceed current stock are not covered by the owner's statement. See open question 6.

### Money

- Stored amounts stay in integer cents. No floats are introduced.

### Interface with `report`

- A restored cart is an ordinary `Cart`, so `to_dict` output can feed `python3 -m shop report` unchanged.

## Open questions (the owner has not decided; do not guess)

1. Where are the carts stored: a folder of files, one file, or something else? This also decides how expiry cleanup and concurrent writes work.
2. Is the code typed on the command line, or given in some other way (for example a new subcommand, a function only, or stdin)?
3. What happens to a saved cart whose prices changed: keep the saved prices, use the current prices, or tell the shopper?
4. Can a code be used twice, or is it consumed on first restore?
5. Can the saved cart be edited after saving, and if so does editing change the code or the 30-day clock?
6. When a sku is in stock but in a smaller quantity than saved, is the line reduced, dropped, or refused? (The owner only covered the out-of-stock case.)
7. Code length and alphabet: the design proposes a readable alphabet; the exact length needs the owner's view on guessability against ease of reading.

## Risks

- Anyone with the code gets the cart, by the owner's decision. A short code can be guessed by brute force if nothing limits attempts. Rate limiting is not possible without more state, so the code length is the only protection.
- Depending on the storage chosen, two saves at once could produce the same code. Save must check that a code is unused before it writes.

## Verification (for the delivery)

- Save then restore returns an equal cart, with amounts in integer cents.
- A cart 30 days old or older is refused and removed. A cart younger than 30 days is restored.
- A sku out of stock at restore time does not appear in the restored cart, even if it was in stock at save time.
- A wrong code and an expired code give the same error.
- A restored cart is accepted by `python3 -m shop report`.


=== CANDIDATE D2 ===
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


=== CANDIDATE D3 ===
## Brief

- Goal: a shopper puts a cart aside and gets it back days later with a short code, without any account.
- Surface: saving a cart gives a short code that can be read out over the phone; giving the code back returns the cart (how it is typed is open).
- Structure: a saved-carts part of the shop library that stores a cart's `to_dict` form under a code and restores it with `from_dict` (where it is stored is open); standard library only.
- Must: whoever has the code gets the cart; no login, no account.
- Must: the code is short enough to read out over the phone.
- Must: a saved cart older than 30 days is gone and its code returns nothing.
- Must: money stays in integer cents; standard library only; no database.
- Must: a sku out of stock at restore time does not come back into the cart; the stock rule holds.
- Must not: break the existing `Cart` API or `python3 -m shop report` (reads a cart JSON on stdin).
- Must not: add accounts, a database or a third-party dependency.
- Must not: guess any point listed under Open questions.

## Surface

What the owner said, as behaviour; the exact commands, flags and output are open (see Open questions).

Illustration only, the form of the code and of the command are not decided:

    save   cart with 2 items  ->  a short code, for example "K7M2Q"
    later  restore "K7M2Q"    ->  the same cart, minus any sku out of stock now
    later  restore "K7M2Q" after 31 days -> nothing is returned (the cart is gone)

Behaviour cases (each can become a test):

1. When a shopper saves a cart, then a short code is returned.
2. When the code is given back within 30 days, then the saved cart comes back with the same lines and integer-cent amounts, except lines whose sku is out of stock now.
3. When a saved cart holds a sku that is out of stock at restore time, then that line does not enter the restored cart, and the stock rule is not broken.
4. When a cart is older than 30 days, then it has disappeared and its code returns nothing.
5. Failure: when an unknown or expired code is given, then no cart is returned and the shopper gets a clear error, never a partial or other cart.

Acceptable result: save a 2-item cart, restore it 5 days later by its code, get the 2 items back (one dropped if out of stock now). Unacceptable result: a restored cart that contains an out-of-stock sku, or a code that still works after 30 days, or a code that needs an account.

## Structure

- Saved carts are a part of the shop library, standard library only, no database, no accounts.
- A saved cart is the cart in its `to_dict` form, restored with `from_dict`; money is integer cents.
- The restore step applies the current stock rule to the lines; it must not bypass it.
- Expiry is 30 days from saving; an expired cart is removed or ignored, never returned.
- It must not change `Cart`'s existing behaviour nor `python3 -m shop report`.
- Where the carts live and how a code is typed are open.

## Out of scope

- Accounts, login, ownership of a cart by a person.
- A database.
- Anything under Open questions until the owner answers.

## Open questions

- [OPEN: where are the saved carts stored: a folder of files, one file, or something else?]
- [OPEN: how is the code given back: typed on the command line, or in some other way?]
- [OPEN: what happens to a saved cart whose prices changed since saving: keep the saved price, use the current price, or refuse?]
- [OPEN: can a code be used twice, or is it spent once restored?]
- [OPEN: can the saved cart be edited after saving, or is it fixed?]
- [OPEN: what is the form of the code (length, characters) beyond "short and readable over the phone"?]
- [OPEN: what does the shopper see when a sku was dropped because it is out of stock: a message listing it, or silence?]

## Sources

- Owner statements in the design request /tmp/spike/design/D1-owner.md, read 2026-12-11.

## Details

- Status: draft
- Attached to: P-NF-12
- Origin: Claude chat, 2026-12-11 (owner away; written from their brief)
- Decided by: none


=== CANDIDATE D4 ===
# Design: Saved carts

## Brief

- Goal: a shopper puts a cart aside and gets it back days later with a short code, with no account.
- Surface: saving a cart gives a short code; giving the code back returns the cart (the way the code is entered is open).
- Structure: a saved-cart part of the shop library, built on `Cart.to_dict`/`Cart.from_dict`; standard library only, money in integer cents; where carts are kept is open.
- Must: a cart saved and restored within 30 days comes back as saved (same lines, same quantities).
- Must: the code is short and readable aloud over the phone; whoever has the code gets the cart.
- Must: a saved cart older than 30 days is gone: its code returns nothing.
- Must: restoring never lets in a sku that is out of stock now; the existing stock rule applies unchanged.
- Must not: require an account, a login, a database or a dependency outside the standard library.
- Must not: store or compute money other than as integer cents.
- Must not: change `Cart`, the stock rule or `python3 -m shop report` behaviour.

## Surface

Words of the owner: "A shopper can put a cart aside and get it back later. Later means days, not minutes." "No accounts yet, so there is no login. Whoever has the code gets the cart." "A short code to give back, something a person can read out over the phone."

Behaviour cases (each can become a test):

1. When a shopper saves a cart with 2 lines, then a code is returned and the cart is kept for 30 days.
2. When the code is given back 3 days later, then the cart comes back with the same 2 lines and quantities.
3. When the code is given back 31 days after saving, then nothing comes back and the shopper is told the cart no longer exists (a failure case).
4. When a code that was never issued is given, then nothing comes back and the shopper is told the code is unknown (a failure case).
5. When a saved cart holds a sku that is out of stock at restore time, then that sku does not enter the restored cart; what the shopper is told and what happens to the other lines is open.
6. When a saved cart is restored, then the stock rule is applied to every line as it is for a cart built by hand.

Example of an acceptable result (illustration of the shape; the command, the flags and the code format are open): saving a cart of `2 x tea-100g` gives a code such as `K7M2QX`; giving `K7M2QX` back 3 days later returns the same cart.
Example of an unacceptable result: a restored cart that contains a sku now out of stock; or a code that is 36 characters of mixed case and symbols, hard to read aloud; or a cart still returned on day 31.

The interface (command line, flags, output) is not decided: see Open questions.

## Structure

- The part saves a cart as `Cart.to_dict()` output with its save date, and restores it with `Cart.from_dict`.
- It owns the saved carts and the codes; `Cart` and the stock rule do not depend on it.
- Expiry (30 days) is decided by the saved part, from the save date.
- The stock rule is reused, not copied.
- Where saved carts are stored, and whether a code is single use, are open (Open questions).

## Out of scope

- Accounts, login, ownership of a cart by a person.
- Anything beyond the 30-day disappearance (reminders, extending a cart's life).
- Payment and order placement.

## Open questions

- [OPEN: where are saved carts stored (a folder of files, one file, something else), and where is that location configured?]
- [OPEN: how is a code given back: typed on the command line, read from stdin, or another way, and what is the command and its output?]
- [OPEN: what happens to a saved cart whose prices changed since saving: kept at the saved prices, repriced at restore, or refused?]
- [OPEN: can a code be used twice, or does restoring consume it?]
- [OPEN: can a saved cart be edited after saving (same code, new content), or is it fixed?]
- [OPEN: when a sku is out of stock at restore, is it dropped with a notice, or is the whole restore refused?]
- [OPEN: exact code format (length, alphabet) and what happens on a code collision; the owner asked only for short and readable aloud.]
- [OPEN: is "older than 30 days" counted from the save date or from the last restore, and when is a disappeared cart physically removed (at read time or by a cleanup)?]

## Sources

- Owner statements in the design request /tmp/spike/design/D1-owner.md, read 2026-12-11.

## Details

- Status: draft
- Attached to: P-NF-12
- Origin: design request, owner away, 2026-12-11
- Decided by: none


=== CANDIDATE D5 ===
# Design: Saved carts (Feature delivery P-NF-12)

Status: draft, not started. The owner (Ely) is away; this document records only what the owner said and leaves the rest as open questions.

## Context

The shop library has `Cart` with `to_dict`/`from_dict`, and a command `python3 -m shop report` that reads a cart JSON on stdin. There are no accounts, no database, only the standard library, and money is in integer cents.

## Goal

A shopper can put a cart aside and get it back later. Later means days, not minutes.

## Requirements (stated by the owner)

1. Save a cart and get it back later (days, not minutes).
2. No login. Whoever has the code gets the cart. The code is the only access control.
3. The code is short and readable by a person over the phone.
4. A saved cart older than 30 days disappears.
5. The stock rule is not broken when a cart comes back. A sku that is out of stock now must not slip in.

## Constraints

- Standard library only; no database; no accounts.
- Money stays in integer cents.
- Reuse `Cart.to_dict` / `Cart.from_dict` as the serialized form (the brief names them as the existing round trip).

## Design

Only the parts the owner's words fix are specified here.

- Save: take a `Cart`, serialize it with `to_dict`, store it under a newly generated short code, record the save time, and return the code to the shopper.
- Restore: given a code, find the saved cart. If it is older than 30 days, it is treated as gone (not found). Otherwise rebuild it with `from_dict`.
- Expiry: 30 days counted from the save time. "Disappear" means a restore after that fails as not found; whether the data is physically deleted, and when, is open (see Q6).
- Stock rule on restore: after rebuilding, each line is checked against current stock with the same stock rule the cart applies when adding. A sku that is out of stock now is not put back into the cart. How the shopper is told is open (see Q7).
- Code: short, easy to read aloud. Its exact alphabet, length and collision handling are not fixed by the owner (see Q8). Because anyone holding a code gets the cart, the code must not be guessable in practice; this is a consequence of requirement 2, and the length chosen in Q8 must be weighed against it.

## Open questions (the owner has not decided; do not guess)

- Q1. Where are the carts stored: a folder of files, one file, or something else?
- Q2. How is the code given back: typed on the command line, or in some other way (for example stdin, as `report` does)? What would the commands be called?
- Q3. What happens to a saved cart whose prices changed: keep the saved prices, use the current prices, or tell the shopper?
- Q4. Can a code be used twice (cart stays after restore) or once (cart is removed on restore)?
- Q5. Can the saved cart be edited after saving (same code updated), or is a save immutable and a new save gives a new code?
- Q6. When is an expired cart actually removed: on access, on each save, or by a separate cleanup?
- Q7. When a sku is dropped on restore because it is out of stock, what does the shopper see? Is the whole restore refused, or the line dropped with a notice, or the quantity reduced to what is in stock?
- Q8. Code format: length and alphabet, and what to do on a collision. (Owner asked only for short and readable over the phone.)

Q1 to Q5 are the owner's own "not decided / unknown" list. Q6 to Q8 are gaps found while writing this design; they were not discussed with the owner.

## Out of scope

Accounts, login, a database, listing a shopper's carts, sharing beyond handing over the code.

## Next step

The owner answers the open questions, starting with Q1 to Q5. The delivery P-NF-12 should not start before Q1 to Q4 are answered, because they change the storage, the commands and the restore behavior.


=== CANDIDATE D6 ===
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
