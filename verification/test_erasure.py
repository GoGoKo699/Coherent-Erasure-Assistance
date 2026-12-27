"""Exact checks for the erasure isometry, coding steps and rate examples."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, log2
import unittest


def parity(x):
    return x.bit_count() % 2


def encode(rows, x):
    """A binary matrix is a list of row bitmasks."""
    return tuple(parity(row & x) for row in rows)


def rank(rows):
    span = {0}
    for row in rows:
        span |= {s ^ row for s in span}
    return len(span).bit_length() - 1


def transpose_product(rows, y):
    value = 0
    for row, bit in zip(rows, y):
        if bit:
            value ^= row
    return value


def route(word, mask):
    """The empty slot is orthogonal to both 0 and 1. One means lost."""
    b = tuple(None if m else x for x, m in zip(word, mask))
    e = tuple(x if m else None for x, m in zip(word, mask))
    return b, e


def reduce_equal(paths):
    """Partial trace of a uniform superposition of distinct basis paths.

    Each path is (kept basis label, traced basis label). Equal traced
    labels add coherently. Distinct ones contribute separate outer products.
    """
    groups = defaultdict(list)
    for kept, traced in paths:
        groups[traced].append(kept)
    counts = Counter(pair for v in groups.values() for pair in product(v, repeat=2))
    return {pair: F(n, len(paths)) for pair, n in counts.items()}


class QuantumChecks(unittest.TestCase):
    def test_irreversible_log(self):
        # Two zero inputs conditioned on exactly one loss. The two paths
        # have identical amplitudes for every 0 < p < 1.
        masks = [(0, 1), (1, 0)]
        for log, joint_plus in [(sum, F(1, 2)), (tuple, F(1, 4))]:
            paths = [(route((0, 0), m), log(m)) for m in masks]
            joint = reduce_equal(paths)
            # Both parties project on the equal sum of their two paths.
            self.assertEqual(sum(joint.values()) / 4, joint_plus)
            local = reduce_equal([(b, (e, z)) for (b, e), z in paths])
            self.assertEqual(list(local.values()), [F(1, 2)] * 2)

    def test_conditional_spectra(self):
        # Include one raw input bit and a redundant linear segment.
        g = (1, 2, 3, 1, 1, 4)
        cells = defaultdict(list)
        for m in product((0, 1), repeat=len(g)):
            b, e = (rank(row for row, bit in zip(g, m) if bit == i) for i in (0, 1))
            counts = tuple(sum(m[j:j+2]) for j in range(0, len(m), 2))
            cells[counts, b, e].append(m)
        self.assertEqual(sum(map(len, cells.values())), 64)
        self.assertTrue(any(len(c) > 1 for c in cells.values()))
        for (_, b, e), cell in cells.items():
            # Bell reference x is retained in the purification.
            state = [(x, *route(encode(g, x), m)) for m in cell for x in range(8)]
            for r, paths in [
                (b, [(y, (x, z)) for x, y, z in state]),
                (e, [(z, (x, y)) for x, y, z in state]),
            ]:
                rho = reduce_equal(paths)
                d = len(cell) * 2**r
                self.assertTrue(all(i == j for i, j in rho))
                self.assertEqual(len(rho), d)
                self.assertEqual(sum(v*v for v in rho.values()), F(1, d))

    def test_fourier_reports(self):
        # The helper keeps all outcomes. It sends the shorter of the
        # X-basis outcome and the two-bit phase label.
        g = (1, 2, 1, 2, 3)
        for m in product((0, 1), repeat=len(g)):
            b, e = (tuple(r for r, bit in zip(g, m) if bit == i) for i in (0, 1))
            decode = {encode(b, x): x for x in range(4)}
            if len(decode) < 4:
                continue  # This check concerns full-column-rank survivor maps.
            fidelity = F(0)
            reports = set()
            for y in product((0, 1), repeat=len(e)):
                report = y if len(e) <= 2 else transpose_product(e, y)
                reports.add(report)
                syndrome = transpose_product(e, report) if len(e) <= 2 else report
                overlap = 0
                for x in range(4):
                    phase = sum(a*t for a, t in zip(encode(e, x), y))
                    recovered = decode[encode(b, x)]
                    overlap += (-1)**(phase + parity(syndrome & recovered))
                fidelity += F(overlap**2, 16 * 2**len(e))
            self.assertEqual(fidelity, 1)
            self.assertLessEqual(len(reports), 2**min(2, len(e)))


class RateChecks(unittest.TestCase):
    def test_pair_counts(self):
        p, report = F(3, 4), F(1, 2)
        u = 1 - p
        # Both orderings are equally likely given a single loss.
        weights = {m: p**sum(m) * u**(2-sum(m)) for m in product((0, 1), repeat=2)}
        s = sum(w for m, w in weights.items() if sum(m) == 1) / 2
        self.assertEqual(s, F(3, 16))
        # Approach the boundary using one raw slot per four coded slots.
        raw = F(1, 5)
        q = raw + (1-raw) * u
        self.assertEqual(q, F(2, 5))
        self.assertEqual(raw * 2*p + (1-raw) * u, report)
        self.assertLess(q, u+s)
        self.assertEqual(q + (p-u)*(q-u)/p, report)  # Converse is tight.
        self.assertEqual(q/u, F(8, 5))  # Position logging caps the rate at u.

    def test_pair_dimension_cut(self):
        # Enumerate the physical paths of four pairs. Distinct masks
        # occupy orthogonal B sectors, each of dimension 2**survivors.
        p, pairs = F(3, 4), 4
        size, mass = Counter(), Counter()
        for mask in product((0, 1), repeat=2*pairs):
            z = tuple(sum(mask[j:j+2]) for j in range(0, len(mask), 2))
            size[z] += 2**mask.count(0)
            mass[z] += p**mask.count(1) * (1-p)**mask.count(0)
        a = 1-p*p
        for k in range(2*pairs+1):
            cap = sum(mass[z]*min(1, F(d, 2**k)) for z, d in size.items())
            law = sum(comb(pairs, j)*a**j*(1-a)**(pairs-j)
                      * min(1, F(4**j, 2**k)) for j in range(pairs+1))
            self.assertEqual(cap, law)

    def test_nonstationary_record(self):
        # First bit 0 reveals everything. First bit 1 reveals only itself.
        p = F(3, 4)
        h = -p*log2(p) - (1-p)*log2(1-p)
        for n in (2, 5, 9):
            weights = {m: p**sum(m) * (1-p)**(n-sum(m))
                       for m in product((0, 1), repeat=n)}
            def label(m):
                return m if m[0] == 0 else None

            mass = Counter()
            for m, w in weights.items():
                mass[label(m)] += w
            tail = sum(w for m, w in weights.items() if w == mass[label(m)])
            self.assertEqual(tail, 1-p)
            avg = sum(w*log2(mass[label(m)] / w) for m, w in weights.items())
            self.assertAlmostEqual(avg / n, float(p)*(n-1)*h/n, places=12)


if __name__ == "__main__":
    unittest.main()
