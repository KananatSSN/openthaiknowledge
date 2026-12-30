"""ข้อ 4 — 14x/3 = 4a/3 − 8 is negative for a < 6.

``check`` solves the equation for each a; r is the 8."""
from fractions import Fraction

PARAMS = {'r': 8}
ANSWER = 15
VARIANTS = [{'r': 12}]


def solve(r=8):
    n = -(-3 * r // 4) - 1
    return n * (n + 1) // 2


def check(r=8):
    return sum(a for a in range(1, 200) if (Fraction(4 * a, 3) - r) / Fraction(14, 3) < 0)

