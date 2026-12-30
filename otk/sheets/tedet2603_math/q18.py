"""ข้อ 18 — The lid holds 250, the cup 49h = 750, so the height is 5 + 750/49 = 995/49.

``check`` measures the cup by Simpson's rule, exact for squares; v is the volume in cm³."""
from fractions import Fraction

PARAMS = {'v': 1000}
ANSWER = 946
VARIANTS = [{'v': 740}]


def solve(v=1000):
    h = 5 + Fraction(v - 250, 49)
    return h.numerator - h.denominator


def check(v=1000):
    # the area of the slice at the fraction t of the height is 3(3 + 2t)^2
    per = sum(w * 3 * (3 + 2 * t) ** 2 for t, w in ((0, 1), (Fraction(1, 2), 4), (1, 1))) / 6
    lid = sum(w * 3 * (25 - z * z) for z, w in ((0, 1), (Fraction(5, 2), 4), (5, 1))) * Fraction(5, 6)
    h = (v - lid) / per + 5
    return h.numerator - h.denominator

