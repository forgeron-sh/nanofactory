import random, unittest
from fractions import Fraction
from shop.split import split_cents
from shop.cart import Cart

def ref(total, w):
    w = list(w)
    if total < 0:
        return [-x for x in ref(-total, w)]
    S = sum(w)
    fl = [total * x // S for x in w]
    rem = [total * x % S for x in w]
    left = total - sum(fl)
    order = sorted(range(len(w)), key=lambda i: (-rem[i], -w[i], i))
    for i in order[:left]:
        fl[i] += 1
    return fl

class H(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(split_cents(100, [1,1,1]), [34,33,33])
        self.assertEqual(split_cents(100, [1,2]), [33,67])
        self.assertEqual(split_cents(2, [1,1,1]), [1,1,0])
        self.assertEqual(split_cents(2, [1,3]), [0,2])
        self.assertEqual(split_cents(1, [1,1]), [1,0])
        self.assertEqual(split_cents(-100, [1,1,1]), [-34,-33,-33])
    def test_ref_random(self):
        r = random.Random(7)
        for _ in range(3000):
            n = r.randint(1, 8)
            w = [r.choice([0,0,1,1,2,3,5,7,100]) for _ in range(n)]
            if sum(w) == 0: w[0] = 1
            t = r.randint(-500, 500)
            got = split_cents(t, w)
            self.assertEqual(got, ref(t, w), (t, w))
            self.assertEqual(sum(got), t)
            k = r.randint(2, 9)
            self.assertEqual(split_cents(t, [k*x for x in w]), got)
            self.assertEqual(split_cents(-t, w), [-x for x in got])
    def test_big(self):
        t = 10**20 + 3; w = [1, 2, 3, 0, 10**15]
        self.assertEqual(split_cents(t, w), ref(t, w))
        self.assertEqual(sum(split_cents(t, w)), t)
    def test_generator_and_no_mutation(self):
        w = [1,2,3]
        self.assertEqual(split_cents(10, (x for x in w)), split_cents(10, w))
        self.assertEqual(w, [1,2,3])
        self.assertEqual(split_cents(10, iter(w)), ref(10, w))
    def test_errors_even_zero_total(self):
        for t in (0, 5, -5):
            for bad in ([], [0,0], [1,-1], [-1,2]):
                with self.assertRaises(ValueError, msg=(t,bad)): split_cents(t, bad)
            for bad in ([1.0, 2], [True, 1], [1, "2"], [None]):
                with self.assertRaises(TypeError, msg=(t,bad)): split_cents(t, bad)
        for bad_t in (1.5, True, "3", None):
            with self.assertRaises(TypeError): split_cents(bad_t, [1,1])
        with self.assertRaises(ValueError): split_cents(0, (x for x in []))
        with self.assertRaises(TypeError): split_cents(0, (x for x in [1.5]))
    def test_cart(self):
        c = Cart(); c.add("a", 101)
        self.assertEqual(c.split_bill([1,1]), [51,50])
        self.assertEqual(Cart().split_bill([1,1]), [0,0])
        with self.assertRaises(ValueError): Cart().split_bill([0,0])
        with self.assertRaises(ValueError): c.split_bill([])
        self.assertEqual(c.split_bill(x for x in [1,3]), ref(101,[1,3]))
