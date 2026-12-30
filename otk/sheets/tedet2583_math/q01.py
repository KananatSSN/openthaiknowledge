"""ข้อ 1 — 8 · plane = 32 · ball, so the lower bar weighs 5 balls.

``check`` tries the weights; r is the 32."""
from fractions import Fraction

PARAMS = {'r': 32}
ANSWER = 5
VARIANTS = [{'r': 24}]


def solve(r=32):
    return Fraction(r, 8) + 1


def check(r=32):
    plane = next(Fraction(i, 8) for i in range(1, 999) if 8 * Fraction(i, 8) == r * 1)
    return next(Fraction(i, 8) for i in range(1, 999) if 40 * Fraction(i, 8) == 40 * (plane + 1))

