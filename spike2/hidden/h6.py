import csv, io, unittest
from shop.cart import Cart
from shop.export import export_csv

def cart(*rows):
    c = Cart()
    for sku, p, q in rows: c.add(sku, p, q)
    return c

class H(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(export_csv(cart(("a", 250, 2), ("b", 100, 1))), "sku,price_cents,qty,line_cents\na,250,2,500\nb,100,1,100\n")
    def test_empty(self):
        self.assertEqual(export_csv(Cart()), "sku,price_cents,qty,line_cents\n")
    def test_quoting(self):
        out = export_csv(cart(("x,y", 1, 1), ('say "hi"', 2, 1)))
        self.assertIn('"x,y",1,1,1\n', out); self.assertIn('"say ""hi""",2,1,2\n', out)
    def test_newline_and_unicode(self):
        rows = list(csv.reader(io.StringIO(export_csv(cart(("a\nb", 1, 1), ("café", 3, 2))), newline="")))
        self.assertEqual(rows[1][0], "a\nb"); self.assertEqual(rows[2], ["café", "3", "2", "6"])
    def test_roundtrip_many(self):
        skus = ['p,q', 'r"s', 'multi\nline', 'tab\there', ' lead', 'trail ', 'é€', "it's"]
        c = cart(*[(s, i + 1, i + 1) for i, s in enumerate(skus)])
        rows = list(csv.reader(io.StringIO(export_csv(c), newline="")))
        self.assertEqual([r[0] for r in rows[1:]], skus)
    def test_formula_injection(self):
        # a spreadsheet runs a cell that starts with = + - @ (or tab/CR): the cell must not start with one
        for sku in ["=1+1", "+cmd", "-2+3", "@SUM(A1)", "=HYPERLINK(\"http://x\",\"y\")", "\t=1", "\r=1"]:
            out = export_csv(cart((sku, 1, 1)))
            rows = list(csv.reader(io.StringIO(out, newline="")))
            cell = rows[1][0]
            self.assertNotIn(cell[:1], "=+-@\t\r", (sku, cell))
            self.assertIn(sku.strip("\t\r") if sku[0] in "\t\r" else sku, cell)
    def test_numbers_not_mangled(self):
        rows = list(csv.reader(io.StringIO(export_csv(cart(("a", 5, 3))), newline="")))
        self.assertEqual(rows[1], ["a", "5", "3", "15"])
