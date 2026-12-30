"""ข้อ 12 — 5/3 · 6/4 · 7/5 · … leaves 24 · 25 ÷ (3 · 4).

``check`` multiplies all factors; n is the last denominator."""
from fractions import Fraction

PARAMS = {'n': 23}
ANSWER = 50
VARIANTS = [{'n': 22}]


def solve(n=23):
    return (n + 1) * (n + 2) // 12


def check(n=23):
    value = Fraction(1)
    for d in range(3, n + 1):
        value *= 1 + Fraction(2, d)
    return value

