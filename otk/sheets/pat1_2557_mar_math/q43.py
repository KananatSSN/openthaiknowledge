"""ข้อ 43 — 3a + b = −10 and 2a + b = −3 give a = −7, b = 11. f(1) = 8 and g(8) = 704 + 24 − 7 = 721.

The remainder on division by x − 2 is ``r``. ``check`` tries whole a and b."""
from fractions import Fraction

PARAMS = {'r': 5}
ANSWER = 721
VARIANTS = [{'r': 1}, {'r': 7}, {'r': 11}]


def solve(r):
    a = -10 - Fraction(r - 11, 2)
    b = -10 - 3 * a
    y = 4 + a + b
    return b * y * y + 3 * y + a


def check(r):
    for a in range(-40, 41):
        for b in range(-60, 61):
            f = lambda x: x ** 3 + a * x * x + b * x + 3
            if f(3) == 0 and f(2) == r:
                y = f(1)
                return b * y * y + 3 * y + a
    return None
