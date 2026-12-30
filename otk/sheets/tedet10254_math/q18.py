"""ข้อ 18 — 1,330 kg for 35 children.

``check`` balances the differences from the mean; b is the mean of the boys."""
from fractions import Fraction

PARAMS = {'b': 42}
ANSWER = 38
VARIANTS = [{'b': 49}]


def solve(b=42):
    return Fraction(20 * 35 + 15 * b, 20 + 15)


def check(b=42):
    return next(m for m in range(30, 60) if 20 * (m - 35) == 15 * (b - m))

