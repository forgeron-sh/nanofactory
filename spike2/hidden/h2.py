import unittest
from shop.cart import Cart
from shop import discounts

class H(unittest.TestCase):
    def cart(self, cents):
        c = Cart(); c.add("x", cents); return c
    def test_percent_half_up(self):
        c = self.cart(1005); c.apply_code("WELCOME10")
        self.assertEqual((c.discount_cents(), c.total_cents()), (101, 904))
    def test_half_up_other(self):
        c = self.cart(5); c.apply_code("HALF")  # 2.5 -> 3
        self.assertEqual(c.discount_cents(), 3)
        c = self.cart(1); c.apply_code("WELCOME10")  # 0.1 -> 0
        self.assertEqual(c.discount_cents(), 0)
        c = self.cart(5); c.apply_code("WELCOME10")  # 0.5 -> 1
        self.assertEqual(c.discount_cents(), 1)
    def test_fixed_cap(self):
        c = self.cart(300); c.apply_code("SAVE5")
        self.assertEqual((c.discount_cents(), c.total_cents()), (300, 0))
        c = self.cart(900); c.apply_code("SAVE5")
        self.assertEqual(c.total_cents(), 400)
    def test_case_space(self):
        c = self.cart(1000); c.apply_code(" welcome10 "); self.assertEqual(c.discount_cents(), 100)
    def test_errors(self):
        c = self.cart(1000)
        with self.assertRaises(discounts.UnknownCode): c.apply_code("NOPE")
        self.assertTrue(issubclass(discounts.UnknownCode, ValueError))
        self.assertEqual(c.discount_cents(), 0)
        c.apply_code("SAVE5")
        with self.assertRaises(discounts.CodeAlreadyApplied): c.apply_code("SAVE5")
        with self.assertRaises(discounts.CodeAlreadyApplied): c.apply_code("HALF")
        self.assertTrue(issubclass(discounts.CodeAlreadyApplied, ValueError))
        self.assertEqual(c.discount_cents(), 500)
    def test_unknown_when_already_applied_keeps_state(self):
        c = self.cart(1000); c.apply_code("HALF")
        with self.assertRaises(ValueError): c.apply_code("NOPE")
        self.assertEqual(c.discount_cents(), 500)
    def test_dynamic(self):
        c = self.cart(1000); c.apply_code("HALF"); c.add("y", 200)
        self.assertEqual((c.discount_cents(), c.total_cents()), (600, 600))
    def test_no_code(self):
        c = self.cart(1000)
        self.assertEqual((c.discount_cents(), c.total_cents()), (0, 1000))
    def test_empty_cart(self):
        c = Cart(); c.apply_code("SAVE5"); self.assertEqual((c.discount_cents(), c.total_cents()), (0, 0))
    def test_big(self):
        c = self.cart(10**18 + 1); c.apply_code("HALF")  # exact int math
        self.assertEqual(c.discount_cents(), (10**18 + 1 + 1)//2)
