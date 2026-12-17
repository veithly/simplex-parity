import unittest
from random import Random
from simplex_parity import contract, delta, primitive


def reference(n, w):
    out = 0
    for s in range(1 << n):
        out |= (sum((w >> (s ^ (1 << v))) & 1
                    for v in range(n) if (s >> v) & 1) % 2) << s
    return out


class TestSimplexParity(unittest.TestCase):
    def test_all_small(self):
        for n in range(4):
            words = range(1 << (1 << n))
            attainable = {reference(n, w) for w in words}
            for w in words:
                self.assertEqual(delta(n, w), reference(n, w))
                if w in attainable:
                    self.assertEqual(delta(n, primitive(n, w)), w)
                else:
                    with self.assertRaises(ValueError):
                        primitive(n, w)

    def test_linear(self):
        rnd = Random(212)
        for n in range(1, 13):
            for _ in range(20):
                a, b = rnd.getrandbits(1 << n), rnd.getrandbits(1 << n)
                self.assertEqual(delta(n, a ^ b), delta(n, a) ^ delta(n, b))
                self.assertEqual(delta(n, delta(n, a)), 0)

    def test_contract(self):
        rnd = Random(321)
        for n in range(1, 10):
            for _ in range(8):
                a = rnd.getrandbits(1 << n)
                self.assertEqual(delta(n, a), reference(n, a))
                for v in range(n):
                    b = contract(n, a, v)
                    self.assertEqual(contract(n, b, v), 0)
                    self.assertEqual(delta(n, b) ^ contract(n, delta(n, a), v), a)
                    self.assertEqual(delta(n, primitive(n, delta(n, a), v)), delta(n, a))

    def test_invalid(self):
        for n, w in [(25, 0), (-1, 0), (True, 1), (2, 16), (1, -1), (2, '1')]:
            with self.assertRaises(ValueError):
                delta(n, w)
        for v in (-1, 2, False, 0.5):
            with self.assertRaises(ValueError):
                contract(2, 1, v)
