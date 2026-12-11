# NF-3 Split a bill between payers without losing a cent

Labels: Task, afk, review:data
Estimate: 5

## What

A group wants to share a cart. Add `split_cents(total, weights)` in a new module `shop/split.py`, and `Cart.split_bill(weights)` in `shop/cart.py` that splits `subtotal_cents()` with it. Both return a list of integer cents, one per weight, in the order of the weights.

Rules of the split (largest remainder method, integers only, no floats anywhere):

1. The shares always add up to `total` exactly.
2. Each share is the floor of its exact proportional part, and the leftover cents go one each to the shares with the largest fractional remainders. Ties between equal remainders go to the larger weight first, then to the lowest index.
3. A weight of 0 always gets 0.
4. Negative totals (refunds) are supported and are the exact mirror of positive ones: `split_cents(-t, w) == [-s for s in split_cents(t, w)]` for every `t`.
5. Scaling every weight by the same positive integer never changes the result.
6. `weights` may be any iterable of ints (a list, a tuple, a generator); it is consumed once and never mutated.
7. Invalid input raises, even when `total` is 0: `ValueError` if `weights` is empty, contains a negative number, or sums to 0; `TypeError` if a weight is not an `int` (a `bool` or a `float` counts as not an `int`), or if `total` is not an `int`.
8. Works for any size of integer (a total of 10**20 is fine).

## Where

New `shop/split.py`; `shop/cart.py`; tests.

## Acceptance

- [ ] `split_cents(100, [1, 1, 1]) == [34, 33, 33]`; `split_cents(100, [1, 2]) == [33, 67]`; `split_cents(2, [1, 1, 1]) == [1, 1, 0]`.
- [ ] Ties: `split_cents(2, [1, 3]) == [0, 2]` (equal remainders, the larger weight first) and `split_cents(1, [1, 1]) == [1, 0]` (then the lowest index).
- [ ] `split_cents(-100, [1, 1, 1]) == [-34, -33, -33]` and the mirror rule holds for many (total, weights) pairs.
- [ ] A property test over many pseudo-random cases (seeded, up to 8 weights, zero weights allowed, totals positive, zero and negative) checks: sum equals total, zero weights get 0, each share is within 1 cent of its exact proportion, scale invariance, mirror.
- [ ] A generator passed as `weights` gives the same result as the same values in a list; an invalid input raises the right exception type even with `total == 0`.
- [ ] `Cart.split_bill([1, 1])` on a cart of subtotal 101 gives `[51, 50]`; on an empty cart with weights `[1, 1]` gives `[0, 0]`; with weights `[0, 0]` it raises `ValueError`.
- [ ] `./scripts/check` passes.

## Riskiest invariant

For every valid `(total, weights)`, the shares add up to `total` exactly and the rules above hold for negative totals and for scaled weights.

## Out of scope

Rounding policies other than the one above, currencies, tax, discounts, README changes.

## Details

- Budget: 60 min
- Scope: the split module, `Cart.split_bill`, tests.
- Areas: shop/split.py, shop/cart.py, tests
- Points: 5
