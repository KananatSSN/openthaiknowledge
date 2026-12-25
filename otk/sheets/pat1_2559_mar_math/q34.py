"""ข้อ 34 — for x < −2 the denominator is −2(x² + x + 1), so the integrand is −x/2 and the integral is (16 − 4)/4 = 3.

The limits are lo and hi, both at most −2. ``check`` uses Simpson's rule on the printed integrand."""
from fractions import Fraction

PARAMS = {'lo': -4, 'hi': -2}
ANSWER = 3
VARIANTS = [{'lo': -6}, {'hi': -3}, {'lo': -10, 'hi': -5}]


def solve(lo, hi):
    return Fraction(lo * lo - hi * hi, 4)


def check(lo, hi):
    f = lambda x: Fraction(x ** 3 + x * x + x) / (x * abs(x + 2) - x * x - 2)
    return Fraction(hi - lo, 6) * (f(Fraction(lo)) + 4 * f(Fraction(lo + hi, 2)) + f(Fraction(hi)))
