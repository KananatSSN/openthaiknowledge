"""ข้อ 44 — the standard marks add to 0, so the marks add to 2x̄ = 4s, and s/x̄ = ½.

4 is ``k``. ``check`` takes two marks and looks for s."""
from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = Fraction(1, 2)
VARIANTS = [{'k': 10}, {'k': 5}, {'k': 1}]


def solve(k):
    return Fraction(2, k)


def check(k):
    mean = 60
    red, black = mean + 7, mean - 7                       # opposite standard marks for every s
    s = next(Fraction(n, 10) for n in range(1, 5000) if Fraction(n, 10) * k == red + black)
    assert (red - mean) / s + (black - mean) / s == 0
    return s / mean
