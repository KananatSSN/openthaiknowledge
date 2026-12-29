"""ข้อ 14 — Whole speeds up to 40 fill the first three bars: 12 + 10 + 7 = 29 of 50 cars, or 58%.

Bars read from the histogram: width 3 from 31.5. ``limit`` is the last whole speed of a bar.
``check`` spreads the cars over whole speeds and counts them."""
from fractions import Fraction

PARAMS = {'counts': (12, 10, 7, 4, 9, 0, 5, 3), 'limit': 40}
ANSWER = 58
VARIANTS = [{'limit': 37}, {'limit': 46}, {'counts': (5, 5, 6, 10, 8, 2, 3, 1), 'limit': 43}]


def solve(counts=(12, 10, 7, 4, 9, 0, 5, 3), limit=40):
    bars = (2 * limit + 1 - 63) // 6             # (limit + 0.5 − 31.5) / 3
    return Fraction(100 * sum(counts[:bars]), sum(counts))


def check(counts=(12, 10, 7, 4, 9, 0, 5, 3), limit=40):
    speeds = [32 + 3 * bar + car % 3 for bar, k in enumerate(counts) for car in range(k)]
    return Fraction(100 * sum(s <= limit for s in speeds), len(speeds))
