# comments of NF-5 (append only)

**Started**

I'm taking this ticket on the branch nf/NF-5-never-sell-more-than-stock.

Branch: nf/NF-5-never-sell-more-than-stock, from 3347507
Pull request: linear/NF-5.PR.md, draft
Budget: 45 min

**Progress**

The stock tests are written and fail as expected, before any cart code: 12 fail because OutOfStock is not raised. shop/stock.py is in this commit only so the tests build; the Cart and importer code comes next. The existing cart tests used skus the warehouse does not know (a, b, x), so I renamed those skus to apple and pear in them, assertions unchanged. The importer writes carts without going through Cart.add, so it is a second path to the rule: its tests are included, which puts shop/importer.py outside the Scope.

Commit: 6fc9c9f
Command: ./scripts/check (12 failed, as intended)

**Progress**

The code is in and the check is green: Cart.add, Cart.merge, Cart.from_dict and the importer now refuse any quantity over available(sku), and merge checks every line before it changes anything, so a refused merge leaves the cart as it was. The importer and from_dict are outside the Scope but are paths to the same invariant.

Commit: ffb4fd6
Command: ./scripts/check (23 tests, OK)

**Progress**

A review is asked (label review:data): the pull request is out of draft with its body rewritten, and the ticket is In Review. The riskiest invariant to check is that no cart holds more of a sku than available(sku) by any path, and that a refused operation changes nothing.

Commit: ffb4fd6
Command: ./scripts/check (23 tests, OK)
