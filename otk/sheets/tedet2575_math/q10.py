"""ข้อ 10 — 9y = 5(5y − 32) gives y = 10.

``check`` tries the temperatures; k is the 5 times."""
from fractions import Fraction

PARAMS = {'k': 5}
ANSWER = 50
VARIANTS = [{'k': 3}]


def solve(k=5):
    y = Fraction(160, 5 * k - 9)
    return k * y


def check(k=5):
    return next(Fraction(i, 3) for i in range(1, 3000) if Fraction(i, 3) == k * Fraction(5, 9) * (Fraction(i, 3) - 32))

