import unittest
from shop import shipping as s
class H(unittest.TestCase):
    def test_all(self):
        self.assertEqual(s.shipping_cents(1000,"FR"),499)
        self.assertEqual(s.shipping_cents(1000," de"),699)
        self.assertEqual(s.shipping_cents(1,"US"),1299)
        self.assertEqual(s.shipping_cents(5000,"US"),0)
        self.assertEqual(s.shipping_cents(4999,"US"),1299)
        self.assertEqual(s.shipping_cents(0,"FR"),0)
    def test_err(self):
        with self.assertRaises(ValueError): s.shipping_cents(-1,"FR")
        with self.assertRaises(s.UnknownDestination): s.shipping_cents(9999,"XX")
        with self.assertRaises(s.UnknownDestination): s.shipping_cents(0,"XX")
        self.assertTrue(issubclass(s.UnknownDestination, ValueError))
