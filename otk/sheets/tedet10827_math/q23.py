"""ข้อ 23 — 360° − 120° − 120° − 108°.

``check`` turns around the point; n is the number of sides 5 of the black pieces."""
from fractions import Fraction

PARAMS = {'n': 5}
ANSWER = 12
VARIANTS = [{'n': 4}]


def solve(n=5):
    inner = lambda k: 180 - Fraction(360, k)
    return 360 - 2 * inner(6) - inner(n)


def check(n=5):
    corner = lambda k: Fraction((k - 2) * 180, k)
    free = Fraction(360)
    for k in (6, 6, n):
        free -= corner(k)
    return free

