"""ข้อ 8 — 360 − 108 − 120.

``check`` uses the outer angles; n is the number of sides of the second shape."""
from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 132
VARIANTS = [{'n': 8}]


def solve(n=6):
    inner = lambda k: Fraction(180 * (k - 2), k)
    return 360 - inner(5) - inner(n)


def check(n=6):
    # the outer angles of both shapes lie beside the common side
    return 360 / 5 + 360 / n

