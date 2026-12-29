"""ข้อ 21 — Descartes: k = 1 + 1/2 + 1/3 + 2√(1/2 + 1/6 + 1/3) = 23/6, so r = 6/23 and p + q = 29.

``check`` places the three circles and bisects for the fourth radius."""
from fractions import Fraction
from math import hypot, isqrt, sqrt

PARAMS = {'radii': (1, 2, 3)}
ANSWER = 29
VARIANTS = [{'radii': (2, 4, 6)}]


def solve(radii=(1, 2, 3)):
    a, b, c = [Fraction(1, r) for r in radii]
    s = a * b + b * c + c * a
    r = 1 / (a + b + c + 2 * Fraction(isqrt(s.numerator), isqrt(s.denominator)))
    return r.numerator + r.denominator


def check(radii=(1, 2, 3)):
    r1, r2, r3 = radii
    d = r1 + r2
    x3 = ((r1 + r3) ** 2 - (r2 + r3) ** 2 + d * d) / (2 * d)
    y3 = sqrt((r1 + r3) ** 2 - x3 ** 2)

    def gap(r):
        x = ((r1 + r) ** 2 - (r2 + r) ** 2 + d * d) / (2 * d)
        y = sqrt(max(0.0, (r1 + r) ** 2 - x * x))
        return hypot(x - x3, y - y3) - (r + r3)
    lo, hi = 0.0, float(min(radii))
    for _ in range(100):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if gap(r) > 0 else (lo, r)
    r = Fraction(lo).limit_denominator(1000)
    return r.numerator + r.denominator
