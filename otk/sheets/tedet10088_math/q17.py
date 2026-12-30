"""ข้อ 17 — 16 + 12/4.

``check`` uses coordinates; b is the 28."""
from fractions import Fraction

PARAMS = {'b': 28}
ANSWER = 19
VARIANTS = [{'b': 36}]


def solve(b=28):
    return 16 + Fraction(b - 16, 4)


def check(b=28):
    # A = (3, 4), D = (19, 4), B = (0, 0), C = (b, 0)
    t = Fraction(1, 4)
    p = 3 + t * (0 - 3)
    r = 19 + t * (b - 19)
    return r - p

