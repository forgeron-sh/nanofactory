import unittest

from shop.cart import Cart


class CartTest(unittest.TestCase):
    def test_add_and_subtotal(self):
        c = Cart()
        c.add("a", 250, 2)
        c.add("b", 100)
        self.assertEqual(c.subtotal_cents(), 600)
        self.assertEqual(c.skus(), ["a", "b"])

    def test_add_same_sku_accumulates(self):
        c = Cart()
        c.add("a", 250)
        c.add("a", 250, 2)
        self.assertEqual(c.quantity("a"), 3)

    def test_bad_qty(self):
        with self.assertRaises(ValueError):
            Cart().add("a", 1, 0)

    def test_merge(self):
        a, b = Cart(), Cart()
        a.add("x", 10)
        b.add("x", 10, 2)
        a.merge(b)
        self.assertEqual(a.quantity("x"), 3)

    def test_roundtrip(self):
        c = Cart()
        c.add("x", 10, 2)
        self.assertEqual(Cart.from_dict(c.to_dict()).quantity("x"), 2)


if __name__ == "__main__":
    unittest.main()
