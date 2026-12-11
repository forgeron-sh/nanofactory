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
