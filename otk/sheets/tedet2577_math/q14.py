"""ข้อ 14 — A cone of 12π and half a ball of 18π, with 3.1 for π.

``check`` adds thin discs; r is the 3 cm."""
from fractions import Fraction

PARAMS = {'r': 3}
ANSWER = 93
VARIANTS = [{'r': 6}]


def solve(r=3):
    return Fraction(31, 10) * (Fraction(4 * r * r, 3) + Fraction(2 * r ** 3, 3))


def check(r=3):
    n = 20000
    cone = sum((r * (k + 0.5) / n) ** 2 for k in range(n)) * 4 / n
    ball = sum(r * r - (r * (k + 0.5) / n) ** 2 for k in range(n)) * r / n
    return round(3.1 * (cone + ball), 4)

