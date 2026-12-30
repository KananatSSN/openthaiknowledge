"""ข้อ 1 — (y + x)/(y − x) = 20/21 gives 41x = −y, so x/y = −1/41.

``check`` puts the ratio back into the fraction; p/q is the given value."""
from fractions import Fraction

PARAMS = {'p': 20, 'q': 21}
ANSWER = -1 / 41
VARIANTS = [{'p': 5, 'q': 2}]


def solve(p=20, q=21):
    return (p - q) / (p + q)


def check(p=20, q=21):
    r = Fraction(solve(p, q)).limit_denominator(1000)           # x = r, y = 1
    assert (1 / r + 1) / (1 / r - 1) == Fraction(p, q)
    return float(r)

