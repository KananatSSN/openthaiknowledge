"""ข้อ 8 — a₄ = a₁(−2)³ = 4, so a₁ = −1/2.

``check`` steps back from a₄."""
from fractions import Fraction

PARAMS = {'r': -2, 'a4': 4}
ANSWER = Fraction(-1, 2)
VARIANTS = [{'r': 3}, {'a4': 40}, {'r': -5, 'a4': 50}]


def solve(r=-2, a4=4):
    return Fraction(a4, r ** 3)


def check(r=-2, a4=4):
    a = Fraction(a4)
    for _ in range(3):
        a /= r
    return a
