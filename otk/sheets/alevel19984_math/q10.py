"""ข้อ 10 — a₃₀ = a₁ + (1 + 2 + … + 29)/2 = a₁ + 217.5, so a₁ = 3/2.

``check`` steps back from a₃₀."""
from fractions import Fraction

PARAMS = {'n': 30, 'value': 219}
ANSWER = Fraction(3, 2)
VARIANTS = [{'n': 20}, {'value': 300}, {'n': 11, 'value': 30}]


def solve(n=30, value=219):
    return value - Fraction(n * (n - 1), 4)


def check(n=30, value=219):
    a = Fraction(value)
    for k in range(n - 1, 0, -1):
        a -= Fraction(k, 2)
    return a
