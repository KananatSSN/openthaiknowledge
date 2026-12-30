"""ข้อ 4 — AE = EG = 5, so AD = 5 + 13.

``check`` reflects B onto D for many widths; h is the 12 cm."""
from fractions import Fraction
from math import isqrt

PARAMS = {'h': 12}
ANSWER = 18
VARIANTS = [{'h': 5}]


def solve(h=12):
    return isqrt(169 - h * h) + 13


def check(h=12):
    for w in range(h + 1, 60):
        # B = (0, 0), D = (w, h); the fold is the perpendicular bisector of BD
        x = Fraction(w * w + h * h, 2 * w) - Fraction(h * h, w)
        if w - x == 13:
            return w
    return None

