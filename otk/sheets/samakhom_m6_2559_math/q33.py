"""ข้อ 33 — for n ≥ 2, 1/Pₙ = 1/(Pₙ − 1) − 1/(Pₙ₊₁ − 1), and P₂ − 1 = 2559: the sum is 2/2559.

``p`` is the 2559. ``check`` adds eight terms exactly."""
from fractions import Fraction

PARAMS = {'p': 2559}
ANSWER = Fraction(2, 2559)
VARIANTS = [{'p': 2}, {'p': 7}, {'p': 100}]


def solve(p):
    return Fraction(2, p)


def check(p):
    total, product = Fraction(1, p), p
    for _ in range(7):
        total += Fraction(1, product + 1)
        product *= product + 1
    return float(total)
