"""A shopping cart. All money is integer cents."""


class Cart:
    def __init__(self):
        self._lines = {}  # sku -> [price_cents, quantity]

    def add(self, sku, price_cents, qty=1):
        if qty <= 0:
            raise ValueError("qty must be positive")
        if price_cents < 0:
            raise ValueError("price must not be negative")
        if sku in self._lines:
            self._lines[sku][1] += qty
        else:
            self._lines[sku] = [price_cents, qty]

    def skus(self):
        return list(self._lines)

    def quantity(self, sku):
        line = self._lines.get(sku)
        return line[1] if line else 0

    def subtotal_cents(self):
        return sum(p * q for p, q in self._lines.values())

    def merge(self, other):
        """Add every line of another cart to this one."""
        for sku, (price, qty) in other._lines.items():
            self.add(sku, price, qty)

    def to_dict(self):
        return {sku: {"price": p, "qty": q} for sku, (p, q) in self._lines.items()}

    @classmethod
    def from_dict(cls, data):
        """Rebuild a cart from `to_dict` output (used to restore a saved session)."""
        cart = cls()
        for sku, line in data.items():
            cart._lines[sku] = [line["price"], line["qty"]]
        return cart
