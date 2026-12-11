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
