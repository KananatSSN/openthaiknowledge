"""ข้อ 24 — 1/x = 1/2 and 1/y = −1/3; then 2a + 3b = 3 and 2a − 3b = 5.

``check`` solves with exact fractions and puts the solution in; c is the 5."""
from fractions import Fraction

PARAMS = {'c': 5}
ANSWER = 5
VARIANTS = [{'c': 7}]


def solve(c=5):
    return Fraction(3 * (3 + c), 4) + Fraction(3 - c, 2)


def check(c=5):
    sols = [(x, y) for x in range(-20, 21) for y in range(-20, 21) if x and y and Fraction(4, x) - Fraction(3, y) == 3 and Fraction(2, x) + Fraction(6, y) == -1]
    (x, y), = sols
    out = {3 * (a + b) for a in (Fraction(i, 6) for i in range(-60, 61)) for b in (Fraction(i, 6) for i in range(-60, 61)) if a * x - b * y == 3 and a * x + b * y == c}
    return out.pop() if len(out) == 1 else None

