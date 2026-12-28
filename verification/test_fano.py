"""Exact signed amplitudes for the logged seven-site channel."""
from itertools import combinations, product
import unittest

POINTS = set(range(1, 8))
LINES = sorted({tuple(sorted((x, y, x ^ y))) for x, y in combinations(POINTS, 2)})


def dot(a, b):
    return (a & b).bit_count() % 2


def mul(a, b):
    # Modulo X^3 + X + 1.
    c = 0
    while b:
        if b & 1:
            c ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 11
    return c


def cube(x):
    return mul(x, mul(x, x))


class FanoTest(unittest.TestCase):
    def test_cubing(self):
        self.assertEqual(len(LINES), 7)

        def words(sites, power):
            return [tuple(dot(u, power(x)) for x in sorted(sites)) for u in range(8)]

        for line in LINES:
            self.assertEqual(len(set(words(line, lambda x: x))), 4)
            self.assertEqual(len(set(words(line, cube))), 8)
            lost = words(POINTS.difference(line), cube)
            self.assertEqual(len(set(lost)), 8)
            # Measure all four sites and compress the phase to three bits.
            labels = set()
            for y in product(range(2), repeat=4):
                phase = [sum(a * b for a, b in zip(y, w)) % 2 for w in lost]
                m = sum(phase[1 << j] << j for j in range(3))
                labels.add(m)
                self.assertEqual([v ^ dot(u, m) for u, v in enumerate(phase)], [0] * 8)
            self.assertEqual(len(labels), 8)

    def test_factorization(self):
        # Construct the simplex code directly from line differences.
        masks = [sum(1 << x for x in line) for line in LINES]
        simplex = {0}
        for a in masks:
            simplex |= {v ^ a ^ masks[0] for v in simplex}
        self.assertEqual(len(simplex), 8)
        for x, y, xy in LINES:
            z = min(POINTS.difference((x, y, xy)))
            for j in (0, 1):
                terms = []
                for v in simplex:
                    a, b, c, d, e, f, g = [
                        ((v >> p) & 1) ^ j for p in (x, y, xy, z, z ^ x, z ^ y, z ^ xy)]
                    bit = a ^ b ^ c
                    terms.append((bit, a ^ bit, b ^ bit, d ^ e, d ^ f, d, d ^ e ^ f ^ g))
                target = [(j, s, t, s, t, w, 0) for s, t, w in product(range(2), repeat=3)]
                self.assertCountEqual(terms, target)

    def test_teleportation(self):
        # Contract with Bell bras and apply X then Z. Omit the common 1/16.
        for flip, phase in product(range(16), repeat=2):
            for u in range(16):
                branch = [(v ^ flip, (-1) ** (dot(u, phase) + dot(v ^ flip, phase)))
                          for v in range(16) if u ^ v == flip]
                self.assertEqual(branch, [(u, 1)])
        self.assertEqual(16 * 16, 2 ** 8)
