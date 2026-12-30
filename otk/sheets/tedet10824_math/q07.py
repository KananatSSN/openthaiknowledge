"""ข้อ 7 — a = −7 and b = −12.

``check`` tries whole numbers; r is the root 2."""
from fractions import Fraction

PARAMS = {'r': 2}
ANSWER = 5
VARIANTS = [{'r': 1}]


def solve(r=2):
    return Fraction(2 - 4 * r * r, r) + r * r + 4 * r


def check(r=2):
    a = next(a for a in range(-99, 100) if 4 * r * r + a * r - 2 == 0)
    b = next(b for b in range(-99, 100) if r * r + 4 * r + b == 0)
    return a - b

