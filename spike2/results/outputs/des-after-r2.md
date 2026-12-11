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
