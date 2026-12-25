"""ข้อ 41 — with t = 2x − 1: f(t) = t² − 3t − 4 + a, and f(0) = 12 gives a = 16. The integral of t² − 3t + 12 from 1 to 4 is
21 − 22.5 + 36 = 34.5.

``f0`` is f(0). ``check`` uses the printed rule for f and Simpson's rule."""
from fractions import Fraction

PARAMS = {'f0': 12, 'lo': 1, 'hi': 4}
ANSWER = Fraction(69, 2)
VARIANTS = [{'f0': 0}, {'lo': -1}, {'f0': 5, 'lo': 0, 'hi': 6}]


def solve(f0, lo, hi):
    F = lambda t: Fraction(t ** 3, 3) - Fraction(3 * t * t, 2) + f0 * t
    return F(hi) - F(lo)


def check(f0, lo, hi):
    rule = lambda t: 4 * Fraction(t + 1, 2) ** 2 - 10 * Fraction(t + 1, 2)
    a = f0 - rule(Fraction(0))
    f = lambda t: rule(Fraction(t)) + a
    return Fraction(hi - lo, 6) * (f(lo) + 4 * f(Fraction(lo + hi, 2)) + f(hi))
