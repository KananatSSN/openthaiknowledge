"""ข้อ 1.6 — 2(−8) + 4 − 2a − 2 = 0 gives a = −7, so (a² + 2a)/5 = 35/5 = 7. None of the printed choices (−7, 0, 2, 4) is 7.

The answer is (a² + 2a)/5 for 2x³ + x² + ax − 2 divisible by x + r (r = 2). ``check`` divides with remainder for integer a."""

from fractions import Fraction

PARAMS = {'r': 2}
ANSWER = 7
VARIANTS = [{'r': 1}, {'r': -1}, {'r': -2}]
NOTE = 'The answer 7 is not among the printed choices; the scan was checked for the polynomial.'


def solve(r=2):
    x = Fraction(-r)
    a = -(2 * x ** 3 + x * x - 2) / x
    v = (a * a + 2 * a) / 5
    return int(v) if v.denominator == 1 else float(v)


def check(r=2):
    for a in range(-500, 501):
        # synthetic division by x + r
        q = 0
        for co in (2, 1, a, -2):
            q = q * (-r) + co
        if q == 0:
            v = Fraction(a * a + 2 * a, 5)
            return int(v) if v.denominator == 1 else float(v)
    return None
