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
