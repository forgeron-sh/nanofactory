# comments of NF-5 (append only)

**Started**

I'm taking this ticket on the branch nf/NF-5-never-sell-more-than-the-stock.

Branch: nf/NF-5-never-sell-more-than-the-stock, from 72dafe3
Pull request: NF-5.PR.md, draft
Budget: 45 min

**Progress**

The stock module and the tests are written and fail as expected, before any change to the cart: the 10 refusal tests fail because nothing raises OutOfStock yet. They cover add (same call, later call, cumulative, unknown sku), merge (each sku, other lines that fit, unknown sku, other cart untouched) and the importer, the other way into a cart.

Commit: 71efbe1
Command: ./scripts/check (20 tests, 10 failed, as intended)

**Progress**

The cart now refuses, with OutOfStock, any add or merge that would pass the stock, and a refused merge changes nothing (all lines are checked before any is applied). The check is green. Two changes beyond the cart: the importer put units in a cart without going through add, so it now uses add (outside the scope, otherwise the invariant would not hold); and the old cart tests used skus the warehouse does not know ("a", "b", "x"), so they now use apple, pear and apple, with the same assertions.

Commit: see branch head
Command: ./scripts/check (20 tests, OK)

**Progress**

A finding outside this ticket's work is filed as NF-6: Cart.from_dict restores lines without checking the stock. What to do with a restored cart over its stock is a choice for the owner, so it is left out of NF-5.

Commit: 4829369

**Progress**

The work is done and the check is green, so I am asking for the targeted review required by the label review:data. The pull request is out of draft and its body rewritten. The riskiest invariant to check: no cart ever holds more of a sku than available(sku), and a refused operation changes nothing.

Commit: 4829369
Command: ./scripts/check (20 tests, OK)
