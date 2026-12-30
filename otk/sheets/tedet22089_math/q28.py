"""ข้อ 28 — 28 · 5/9 = 15.55…, rounded up.

``check`` goes up in whole degrees; f is the temperature on Saturday."""
from fractions import Fraction

PARAMS = {'f': 60}
ANSWER = 16
VARIANTS = [{'f': 66}]


def solve(f=60):
    return -(-(f - 32) * 5 // 9)


def check(f=60):
    return next(c for c in range(100) if 32 + Fraction(212 - 32, 100) * c >= f)

