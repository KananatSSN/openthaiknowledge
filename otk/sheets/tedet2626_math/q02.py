"""ข้อ 2 — b is as long as two c, so c = 2a, and four d are three c.

``check`` tries the lengths; a is the 2 cm."""
from fractions import Fraction

PARAMS = {'a': 2}
ANSWER = 3
VARIANTS = [{'a': 4}]


def solve(a=2):
    c = 2 * a
    return Fraction(3 * c, 4)


def check(a=2):
    for c in range(1, 60):
        if 2 * c + a + a == 3 * c:
            return next(d for d in range(1, 60) if 4 * d == 3 * c)
    return None

