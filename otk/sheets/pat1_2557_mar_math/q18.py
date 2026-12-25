"""ข้อ 18 — (x − 1)(x − 6) changes sign at 1: 63/2 + 13/6 = 101/3, and 101 + 3 = 104.

The limits are ``lo`` and ``hi``. ``check`` adds thin strips and recovers the fraction."""
from fractions import Fraction

PARAMS = {'lo': -2, 'hi': 2}
ANSWER = 104
VARIANTS = [{'lo': 0, 'hi': 3}, {'lo': -1, 'hi': 7}, {'lo': 2, 'hi': 5}]


def solve(lo, hi):
    F = lambda x: Fraction(x ** 3, 3) - Fraction(7 * x * x, 2) + 6 * x
    cuts = [lo] + [c for c in (1, 6) if lo < c < hi] + [hi]
    area = sum(abs(F(b) - F(a)) for a, b in zip(cuts, cuts[1:]))
    return area.numerator + area.denominator


def check(lo, hi):
    n = 2000                                             # strips per unit, so that 1 and 6 are strip ends
    area = sum(abs((x - 1) * (x - 6)) for x in (lo + (k + 0.5) / n for k in range((hi - lo) * n))) / n
    r = Fraction(area).limit_denominator(6)
    assert abs(r - area) < 1e-5
    return r.numerator + r.denominator
