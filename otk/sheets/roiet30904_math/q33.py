"""ข้อ 33 — 10 ÷ [9 ÷ (8 ÷ 7 ÷ (6 ÷ 5 ÷ 4 ÷ 3) ÷ 2 ÷ 1)] = 400/63 = 6 22/63.

The answer is the value. ``solve`` uses exact fractions; ``check`` floats."""

from fractions import Fraction

PARAMS = {'top': 10}
ANSWER = 400 / 63
VARIANTS = [{'top': 20}, {'top': 63}, {'top': 1}]
TOL = 1e-12


def solve(top=10):
    inner = Fraction(6) / 5 / 4 / 3
    mid = Fraction(8) / 7 / inner / 2 / 1
    return float(Fraction(top) / (Fraction(9) / mid))


def check(top=10):
    inner = 6 / 5 / 4 / 3
    mid = 8 / 7 / inner / 2 / 1
    return top / (9 / mid)
