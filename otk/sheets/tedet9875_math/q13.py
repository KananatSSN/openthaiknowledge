"""ข้อ 13 — 8 ÷ 3 rounded down.

``check`` works with whole hundredths; d is the 34.8 in tenths."""
from fractions import Fraction
from math import ceil, floor

PARAMS = {'d': 348}
ANSWER = 2
VARIANTS = [{'d': 420}]


def solve(d=348):
    up = ceil(Fraction(d, 10) / Fraction(475, 100))
    low = floor(Fraction(896, 100) * Fraction(35, 100))
    return floor(Fraction(up, low))


def check(d=348):
    up = next(k for k in range(1, 100) if 475 * k >= 10 * d)
    low = max(k for k in range(100) if 10000 * k <= 896 * 35)
    return (up - up % low) / low

