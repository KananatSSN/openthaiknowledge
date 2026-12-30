"""ข้อ 22 — 2a − 3b = 5 and a − b = 3.

``check`` searches the whole numbers; c is the 32."""
from fractions import Fraction

PARAMS = {'c': 32}
ANSWER = 12
VARIANTS = [{'c': 8}]


def solve(c=32):
    e = c.bit_length() - 1
    b = 6 - e
    return 3 * (b + 3) * b


def check(c=32):
    return next(3 * a * b for a in range(-20, 21) for b in range(-20, 21) if Fraction(4) ** (a + b) / Fraction(2) ** (5 * b) == c and Fraction(9) ** a / Fraction(3) ** (a + b) == 27)

