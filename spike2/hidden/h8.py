import io, json, os, subprocess, sys, unittest
from shop import report
from shop.cart import Cart

def run(args, stdin):
    p = subprocess.run([sys.executable, "-m", "shop"] + args, input=stdin, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr

class H(unittest.TestCase):
    def test_example(self):
        c = '{"pear":{"price":150,"qty":2},"apple":{"price":99,"qty":1}}'
        rc, out, err = run(["report"], c)
        self.assertEqual((rc, err), (0, ""))
        self.assertEqual(out, "Cart report\napple 1 x 0.99 EUR = 0.99 EUR\npear  2 x 1.50 EUR = 3.00 EUR\nTotal: 3.99 EUR (3 units)\n")
    def test_alignment(self):
        c = Cart(); c.add("kiwi", 5, 12); c.add("a", 100000, 1)
        out = report.render(c)
        self.assertEqual(out, "Cart report\na     1 x 1000.00 EUR = 1000.00 EUR\nkiwi 12 x    0.05 EUR =    0.60 EUR\nTotal: 1000.60 EUR (13 units)\n")
    def test_empty(self):
        rc, out, err = run(["report"], "{}")
        self.assertEqual((rc, out, err), (0, "Cart report\n(empty)\n", ""))
    def test_one_sku_sorted(self):
        c = Cart(); c.add("b", 1, 1); c.add("B", 2, 1)
        self.assertEqual(report.render(c).splitlines()[1].split()[0], "B")
    def test_invalid(self):
        for bad in ["", "nope", "[1]", '{"a": 1}', '{"a": {"price": 1}}']:
            rc, out, err = run(["report"], bad)
            self.assertEqual((rc, out, err), (2, "", "error: invalid cart\n"), bad)
    def test_usage(self):
        for args in ([], ["other"]):
            rc, out, err = run(args, "{}")
            self.assertEqual((rc, out, err), (2, "", "usage: python3 -m shop report\n"))
    def test_main_streams(self):
        out, err = io.StringIO(), io.StringIO()
        rc = report.main(["report"], io.StringIO('{"x":{"price":7,"qty":3}}'), out, err)
        self.assertEqual((rc, out.getvalue(), err.getvalue()), (0, "Cart report\nx 3 x 0.07 EUR = 0.21 EUR\nTotal: 0.21 EUR (3 units)\n", ""))
    def test_source_rules(self):
        src = open(os.path.join(os.path.dirname(report.__file__), "report.py")).read()
        self.assertNotIn("_lines", src); self.assertNotIn("float", src)
