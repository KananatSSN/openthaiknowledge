"""ข้อ 28 — The limits are −a₁/r = −3 and a₁/(r − 1) = 4, so r = 4, a₁ = 12 and a₃ − a₂ = 192 − 48 = 144.

``check`` tries each whole r with 80 terms."""
from fractions import Fraction

PARAMS = {'first': 3, 'second': 4}
ANSWER = 144
VARIANTS = [{'first': 1, 'second': 2}, {'first': 2, 'second': 3}, {'first': 4, 'second': 5}]


def solve(first=3, second=4):
    r = Fraction(second, second - first)
    return first * r * (r * r - r)


def check(first=3, second=4):
    n = 80
    for r in range(2, 30):
        a1 = Fraction(first * (r ** n - 1), r ** (n - 1))        # a_n/(1 − rⁿ) = −first
        total = a1 * Fraction(r ** n - 1, r - 1)
        if abs(total / r ** n - second) < 1e-9:
            return a1 * r * r - a1 * r
