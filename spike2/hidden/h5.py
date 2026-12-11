import unittest
from shop.cart import Cart
from shop import stock
from shop.importer import load_cart

def snap(c): return (c.skus(), [c.quantity(s) for s in c.skus()], c.subtotal_cents())

class H(unittest.TestCase):
    def test_consts(self):
        self.assertEqual(stock.available("apple"), 5); self.assertEqual(stock.available("kiwi"), 0)
        self.assertTrue(issubclass(stock.OutOfStock, ValueError))
    def test_add_limit(self):
        c = Cart(); c.add("apple", 100, 5)
        with self.assertRaises(stock.OutOfStock): c.add("apple", 100)
        self.assertEqual(c.quantity("apple"), 5)
        c = Cart(); c.add("apple", 100, 2)
        with self.assertRaises(stock.OutOfStock): c.add("apple", 100, 4)
        self.assertEqual(snap(c), (["apple"], [2], 200))
        with self.assertRaises(stock.OutOfStock): Cart().add("apple", 1, 6)
    def test_unknown_sku(self):
        c = Cart(); c.add("pear", 10)
        with self.assertRaises(stock.OutOfStock): c.add("kiwi", 5)
        self.assertEqual(snap(c), (["pear"], [1], 10))
    def test_merge_atomic(self):
        a = Cart(); a.add("apple", 100, 2)
        b = Cart(); b.add("pear", 50, 3); b.add("apple", 100, 4)   # pear fits, apple does not
        before = snap(a)
        with self.assertRaises(stock.OutOfStock): a.merge(b)
        self.assertEqual(snap(a), before)
    def test_merge_ok(self):
        a = Cart(); a.add("apple", 100, 2); b = Cart(); b.add("apple", 100, 3); b.add("melon", 7)
        a.merge(b); self.assertEqual((a.quantity("apple"), a.quantity("melon")), (5, 1))
    def test_self_merge(self):
        a = Cart(); a.add("apple", 100, 3); before = snap(a)
        with self.assertRaises(stock.OutOfStock): a.merge(a)
        self.assertEqual(snap(a), before)
    def test_from_dict(self):
        with self.assertRaises(stock.OutOfStock): Cart.from_dict({"apple": {"price": 1, "qty": 6}})
        with self.assertRaises(stock.OutOfStock): Cart.from_dict({"kiwi": {"price": 1, "qty": 1}})
        c = Cart.from_dict({"apple": {"price": 1, "qty": 5}}); self.assertEqual(c.quantity("apple"), 5)
    def test_importer(self):
        with self.assertRaises(stock.OutOfStock): load_cart([("apple", 1, 3), ("apple", 1, 3)])
        with self.assertRaises(stock.OutOfStock): load_cart([("kiwi", 1, 1)])
        self.assertEqual(load_cart([("apple", 1, 2), ("apple", 1, 3)]).quantity("apple"), 5)
