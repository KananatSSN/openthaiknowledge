"""ข้อ 7 — 30% of 320,000 baht goes to the heads, leaving 224,000 for 20 staff: 11,200 baht each (option 2).

The answer is (100 − p)% of the total shared among k. ``check`` takes p% off, then deals the rest out in rounds."""

from fractions import Fraction

PARAMS = {'total': 320000, 'p': 30, 'k': 20}
ANSWER = 11200
VARIANTS = [{'k': 16}, {'p': 20}, {'total': 150000, 'p': 40, 'k': 12}]


def solve(total=320000, p=30, k=20):
    v = Fraction(total * (100 - p), 100 * k)
    return int(v) if v.denominator == 1 else float(v)


def check(total=320000, p=30, k=20):
    rest = total - total * p // 100
    each, r = divmod(rest, k)
    return each if r == 0 else rest / k
