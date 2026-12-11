import unittest
from shop.cart import Cart
from shop import limits
from shop.importer import load_cart

def snap(c): return (c.skus(), [c.quantity(s) for s in c.skus()], c.subtotal_cents())

class H(unittest.TestCase):
    def test_consts(self):
        self.assertEqual((limits.MAX_PER_SKU, limits.MAX_TOTAL), (10, 50))
        self.assertTrue(issubclass(limits.LimitExceeded, ValueError))
    def test_per_sku(self):
        c = Cart(); c.add("a", 5, 10)
        with self.assertRaises(limits.LimitExceeded): c.add("a", 5)
        c2 = Cart(); c2.add("a", 5, 6)
        with self.assertRaises(limits.LimitExceeded): c2.add("a", 5, 5)
        self.assertEqual(c2.quantity("a"), 6)
        with self.assertRaises(limits.LimitExceeded): Cart().add("a", 5, 11)
    def test_total(self):
        c = Cart()
        for i in range(5): c.add("s%d" % i, 10, 10)
        self.assertEqual(c.total_quantity(), 50)
        before = snap(c)
        with self.assertRaises(limits.LimitExceeded): c.add("new", 1)
        self.assertEqual(snap(c), before)
    def test_unchanged_new_sku(self):
        c = Cart(); c.add("a", 5, 10)
        with self.assertRaises(limits.LimitExceeded): c.add("b", 7, 99)
        self.assertEqual(c.skus(), ["a"])
    def test_importer_per_sku(self):
        with self.assertRaises(limits.LimitExceeded): load_cart([("a", 1, 6), ("a", 1, 5)])
    def test_importer_total(self):
        rows = [("s%d" % i, 1, 10) for i in range(6)]
        with self.assertRaises(limits.LimitExceeded): load_cart(rows)
    def test_importer_ok(self):
        c = load_cart([("a", 100, 2), ("b", 50, 1), ("a", 100, 1)])
        self.assertEqual((c.quantity("a"), c.total_quantity()), (3, 4))
    def test_total_quantity_empty(self):
        self.assertEqual(Cart().total_quantity(), 0)
