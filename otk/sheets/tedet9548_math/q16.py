"""ข้อ 16 — 348.58 m/s.

``check`` tries the temperature; s is the distance in cm."""
from fractions import Fraction

PARAMS = {'s': 104574}
ANSWER = 28
VARIANTS = [{'s': 104025}]


def solve(s=104574):
    return (Fraction(s, 300) - Fraction(3315, 10)) / Fraction(61, 100)


def check(s=104574):
    return next(t for t in range(100) if 3 * (33150 + 61 * t) == s)

