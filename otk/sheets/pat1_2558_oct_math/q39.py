"""ข้อ 39 — the slope is (8·270 − 40·48)/(8·210 − 40²) = 3 and ŷ(4) = 6 + 3(4 − 5) = 3.

Σx = 40 and Σx² = 210 stay. ``check`` minimises the sum of squared errors, written with the sums, by nested search."""
from fractions import Fraction

PARAMS = {'sy': 48, 'sxy': 270, 'ask': 4}
ANSWER = 3
TOL = 1e-5
VARIANTS = [{'ask': 7}, {'sxy': 250}, {'sy': 64, 'sxy': 335, 'ask': 6}]


def solve(sy, sxy, ask):
    return Fraction(sy, 8) + Fraction(8 * sxy - 40 * sy, 80) * (ask - 5)


def check(sy, sxy, ask):
    def least(h, lo, hi):
        for _ in range(80):
            p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, q) if h(p) < h(q) else (p, hi)
        return (lo + hi) / 2
    error = lambda m, c: 210 * m * m + 80 * m * c + 8 * c * c - 2 * m * sxy - 2 * c * sy        # less Σy²
    best_c = lambda m: least(lambda c: error(m, c), -100.0, 100.0)
    m = least(lambda m: error(m, best_c(m)), -20.0, 20.0)
    return m * ask + best_c(m)
