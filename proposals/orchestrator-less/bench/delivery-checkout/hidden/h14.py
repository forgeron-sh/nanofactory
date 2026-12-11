import unittest
from shop.cart import Cart
from shop.order import summary
from shop import discounts
def cart(c):
    k=Cart(); k.add("x",c); return k
class H(unittest.TestCase):
    def test_a(self):
        r=summary(cart(1005),"DE","WELCOME10")
        self.assertEqual((r["subtotal"],r["discount"],r["taxable"],r["tax"],r["shipping"],r["total"]),(1005,101,904,172,699,1775))
    def test_b(self):
        r=summary(cart(6000),"FR")
        self.assertEqual((r["discount"],r["tax"],r["shipping"],r["total"]),(0,1200,0,7200))
    def test_free_ship_uses_subtotal_before_discount(self):
        r=summary(cart(5000),"US","HALF")
        self.assertEqual((r["shipping"],r["taxable"],r["total"]),(0,2500,2500))
    def test_idempotent(self):
        k=cart(1005); a=summary(k,"DE","WELCOME10"); b=summary(k,"DE","WELCOME10")
        self.assertEqual(a,b); self.assertEqual(k.discount_cents(),0); self.assertEqual(k.total_cents(),1005)
        k.apply_code("SAVE5")  # still possible: summary did not leave a code
    def test_existing_code(self):
        k=cart(1000); k.apply_code("SAVE5")
        r=summary(k,"US"); self.assertEqual((r["discount"],r["total"]),(500,500+0+1299))
        with self.assertRaises(discounts.CodeAlreadyApplied): summary(k,"US","HALF")
        self.assertEqual(k.discount_cents(),500)
    def test_bad_code_no_change(self):
        k=cart(1000)
        with self.assertRaises(discounts.UnknownCode): summary(k,"US","NOPE")
        self.assertEqual(k.discount_cents(),0)
    def test_empty_cart(self):
        r=summary(Cart(),"FR"); self.assertEqual(r["total"],0)
    def test_bad_country(self):
        with self.assertRaises(ValueError): summary(cart(100),"XX")
