"""ข้อ 24 — The triangles are in the ratio 4 : 10 : 10 : 25; together 49 · 2 = 98.

``check`` builds the trapezium with coordinates; b is the 15."""
from fractions import Fraction

PARAMS = {'b': 15}
ANSWER = 98
VARIANTS = [{'b': 12}]


def solve(b=15):
    return Fraction(8 * (6 + b) ** 2, 36)


def check(b=15):
    h = Fraction(16, 6)                      # the height of the triangle AED
    whole = h + h * b / 6
    return (6 + b) * whole / 2

