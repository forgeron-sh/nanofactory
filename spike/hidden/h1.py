import unittest
from shop.cart import Cart

class H(unittest.TestCase):
    def mk(self):
        c = Cart(); c.add("a", 250, 3); c.add("b", 100, 1); return c
    def test_whole_line(self):
        c = self.mk(); c.remove("a"); self.assertEqual(c.skus(), ["b"]); self.assertEqual(c.subtotal_cents(), 100)
    def test_partial(self):
        c = self.mk(); c.remove("a", 2); self.assertEqual(c.quantity("a"), 1)
    def test_to_zero(self):
        c = self.mk(); c.remove("a", 3); self.assertEqual(c.skus(), ["b"]); self.assertEqual(c.quantity("a"), 0)
    def test_missing(self):
        c = self.mk()
        with self.assertRaises(KeyError): c.remove("zz")
        with self.assertRaises(KeyError): c.remove("zz", 1)
    def test_bad_qty_unchanged(self):
        c = self.mk()
        for q in (0, -1, 4):
            with self.assertRaises(ValueError): c.remove("a", q)
        self.assertEqual(c.quantity("a"), 3); self.assertEqual(c.subtotal_cents(), 850)
    def test_readd_after_zero_other_price(self):
        c = self.mk(); c.remove("a"); c.add("a", 999); self.assertEqual(c.quantity("a"), 1)
