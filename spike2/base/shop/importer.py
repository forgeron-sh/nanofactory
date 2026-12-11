"""Bulk import of cart rows from a partner feed."""
from shop.cart import Cart


def load_cart(rows):
    """rows: iterable of (sku, price_cents, qty). Same sku twice adds up."""
    cart = Cart()
    for sku, price, qty in rows:
        line = cart._lines.setdefault(sku, [price, 0])
        line[1] += qty
    return cart
