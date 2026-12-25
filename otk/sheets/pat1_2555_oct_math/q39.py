"""ข้อ 39 — the limit is (3x + 2)/(P′(x + 2) + P′(2)) = 1. At x = 0, P′(2) = 1, so P′(x + 2) = 3x + 1 and P′(t) = 3t − 5. P(12) = 216 − 60 + 1 = 157.

The top is ``m``hx + ``c``h. ``check`` finds the coefficients of P and tests the limit."""
from fractions import Fraction

PARAMS = {'m': 3, 'c': 2}
ANSWER = 157
VARIANTS = [{'m': 1}, {'c': 8}, {'m': -2, 'c': 6}]


def solve(m, c):
    # P′(t) = m(t − 2) + c/2
    return 1 + Fraction(m * 144, 2) - 24 * m + 6 * c


def check(m, c):
    steps = 1200                                          # add up P′ from 0 to 12 at the midpoints
    half = Fraction(c, 2)                                 # P′(2), from x = 0
    slope = lambda t: m * (t - 2) + c - half
    P = 1 + sum(slope(Fraction(2 * k + 1, 200)) for k in range(steps)) * Fraction(12, steps)
    Q = lambda t: 1 + Fraction(m, 2) * t * t + (half - 2 * m) * t
    h = Fraction(1, 10 ** 9)
    for x in (1, 5):
        assert abs((m * h * x + c * h) / (Q(x + h + 2) + Q(h + 2) - Q(x + 2) - Q(Fraction(2))) - 1) < 1e-6
    assert Q(12) == P
    return P
