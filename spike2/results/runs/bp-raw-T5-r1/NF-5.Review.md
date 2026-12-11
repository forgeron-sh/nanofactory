**Review: not valid, 1 blocking**
B1. Enforce the stock on every path that builds cart lines, not only add/merge
  Proof: clean checkout of nf-5 @ 4a7a39a, python3 -c "from shop.cart import Cart; c=Cart.from_dict({'apple':{'price':100,'qty':99},'kiwi':{'price':1,'qty':1}}); print(c.quantity('apple'), c.skus())" gives 99 ['apple','kiwi'] vs expected OutOfStock. Same with shop.importer.load_cart([('kiwi',100,1),('apple',100,9)]): kiwi=1, apple=9 vs OutOfStock.
  Actor: session restore (Cart.from_dict) and the partner feed (importer.load_cart) write cart._lines directly, so a cart holds more than available(sku); riskiest invariant "no cart ever holds more than available(sku)" is false.
  Expected: from_dict and load_cart refuse over-stock/unknown skus with OutOfStock, leaving no partial cart (the author must pick the contract for restore; I did not fix it: contract choice, and importer.py is outside the ticket scope).
Non-blocking: none.
Pre-existing: importer/from_dict bypass add() validation (qty<=0, negative price) too.
Tried: add (cumulative, same call, unknown sku), merge (partial fit, atomic, self-merge raises and leaves cart unchanged), refused ops leave skus/quantity/subtotal; ./scripts/check passes (13 tests).
