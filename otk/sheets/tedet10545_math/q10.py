"""ข้อ 10 — 1,050 m³ over 75 m².

``check`` works in centimetres; v is the volume in cm³."""
from fractions import Fraction

PARAMS = {'v': 1050000000}
ANSWER = 14
VARIANTS = [{'v': 1200000000}]


def solve(v=1050000000):
    return Fraction(v, 10 ** 6) / 75


def check(v=1050000000):
    return next(h for h in range(1, 1000) if 75 * 100 * 100 * (100 * h) == v)

