import unittest
from shop import tax
class H(unittest.TestCase):
    def test_all(self):
        self.assertEqual(tax.tax_cents(1005,"DE"),191)
        self.assertEqual(tax.tax_cents(1000," fr "),200)
        self.assertEqual(tax.tax_cents(1000,"US"),0)
        self.assertEqual(tax.tax_cents(5,"FR"),1)
        self.assertEqual(tax.tax_cents(3,"DE"),1)
        self.assertEqual(tax.tax_cents(0,"FR"),0)
        self.assertEqual(tax.tax_cents(1,"DE"),0)  # 0.19
        self.assertEqual(tax.tax_cents(10**12,"FR"),2*10**11)
    def test_err(self):
        with self.assertRaises(ValueError): tax.tax_cents(-1,"FR")
        with self.assertRaises(tax.UnknownCountry): tax.tax_cents(100,"XX")
        self.assertTrue(issubclass(tax.UnknownCountry, ValueError))
        with self.assertRaises(tax.UnknownCountry): tax.tax_cents(100,"")
