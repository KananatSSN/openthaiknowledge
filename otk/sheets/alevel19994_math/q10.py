"""ข้อ 10 — 2(a + 5b) = 3a + 7b gives a = 3b, and (ab)² = ab gives ab = 1: b² = 1/3, a² = 3, sum 10/3.

``m`` is the 5 in a + 5b. ``check`` halves an interval for b."""
from fractions import Fraction

PARAMS = {'m': 5}
ANSWER = Fraction(10, 3)
VARIANTS = [{'m': 4}, {'m': 6}, {'m': 7}]


def solve(m=5):
    # a + 2b, a + mb, 2a + mb: a = (m − 2)b
    k = m - 2
    return Fraction(k * k + 1, k)


def check(m=5):
    def a_of(b):                                 # equal steps of the arithmetic sequence
        return (m * b - 2 * b)
    lo, hi = 0.0, 10.0
    for _ in range(100):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if a_of(b) * b < 1 else (lo, b)
    a, b = a_of(lo), lo
    assert abs((a + m * b) - (a + 2 * b) - ((2 * a + m * b) - (a + m * b))) < 1e-9
    return a * a + b * b
