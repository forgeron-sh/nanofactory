**Review: not valid, 1 blocking** (round 1, commit 4829369)

B1. Make Cart.from_dict respect the stock
  Proof: `Cart.from_dict({"apple":{"price":100,"qty":9},"kiwi":{"price":10,"qty":1}})` at 4829369: expected OutOfStock (or a cart within stock) vs got a cart with quantity("apple")=9 (stock 5) and quantity("kiwi")=1 (stock 0).
  Actor: any caller restoring a saved session (`to_dict` then `from_dict`, after the stock changed or from tampered data); the same path reaches the cart state the ticket's riskiest invariant forbids ("no cart ever holds more of a sku than available(sku)"). Cart methods are in scope.
  Expected: every way of building a cart (add, merge, importer, from_dict) enforces `available`; a refused restore returns no partial cart. The author filed this as NF-6 and left it out; the choice refuse vs trim is the owner's, but the invariant cannot hold while it is open (refusing with OutOfStock is the minimal fit with the ticket).
Non-blocking: none.
Pre-existing: none found.
Tried: add (same call, cumulative, unknown sku), merge (partial fits, self-merge, other cart untouched, atomicity), importer, snapshots after refusal, tests assert real before/after state, `./scripts/check` green (20 tests); only from_dict escapes.
