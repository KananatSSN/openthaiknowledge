"""ข้อ 18 — 6, 13 and 25.

``check`` tries the numbers; s lists the sums."""
from fractions import Fraction

PARAMS = {'s': (19, 31, 38)}
ANSWER = 6
VARIANTS = [{'s': (19, 33, 38)}]


def solve(s=(19, 31, 38)):
    a = Fraction(s[0] + s[1] - s[2], 2)
    b, c = s[0] - a, s[1] - a
    assert a < b < c
    return c - a - b


def check(s=(19, 31, 38)):
    return next(c - a - b for a in range(40) for b in range(a + 1, 40) for c in range(b + 1, 40) if (a + b, a + c, b + c) == tuple(s))

