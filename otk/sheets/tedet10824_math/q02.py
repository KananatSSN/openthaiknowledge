"""ข้อ 2 — The first and third equations give (3, 4).

``check`` tries whole points; c is the 5 of the second equation."""
from fractions import Fraction

PARAMS = {'c': 5}
ANSWER = 3
VARIANTS = [{'c': 11}]


def solve(c=5):
    # 5x − 3y = 3 and 2x + y = 10
    x = Fraction(3 + 30, 11)
    return (c + 10 - 2 * x) / x


def check(c=5):
    out = [Fraction(c + y, x) for x in range(1, 30) for y in range(-30, 30) if 5 * x - 3 * y == 3 and 2 * x + y == 10]
    return out[0] if len(out) == 1 else None

