"""ข้อ 9 — 10p + 400 < 5000 gives p ≤ 459; 15·0.88p + 500 > 6000 gives p ≥ 417: 43 prices.

The answer is the count. ``check`` tests each whole price."""

from fractions import Fraction

PARAMS = {'lim10': 5000, 'lim15': 6000, 'off': 12}
ANSWER = 43
VARIANTS = [{'lim10': 4800}, {'off': 10}, {'lim15': 5800}]


def solve(lim10=5000, lim15=6000, off=12):
    import math
    hi = math.ceil(Fraction(lim10 - 400, 10)) - 1
    lo = math.floor(Fraction(lim15 - 500, 1) / (15 * Fraction(100 - off, 100))) + 1
    return max(0, hi - lo + 1)


def check(lim10=5000, lim15=6000, off=12):
    return sum(1 for p in range(1, 10000) if 10 * p + 400 < lim10 and Fraction(15 * p * (100 - off), 100) + 500 > lim15)
