"""ข้อ 34 — 80% of 36 pupils is 28.8; the days had 25, 32, 24, 33 and 30, so 3 days.

The answer is the number of days. ``check`` compares counts with whole numbers."""

from fractions import Fraction

PARAMS = {'boys': (15, 20, 10, 18, 21), 'girls': (10, 12, 14, 15, 9), 'total': (21, 15), 'pct': 80}
ANSWER = 3
VARIANTS = [{'pct': 70}, {'girls': (10, 12, 14, 15, 5)}, {'total': (21, 20)}]


def solve(boys=(15, 20, 10, 18, 21), girls=(10, 12, 14, 15, 9), total=(21, 15), pct=80):
    T = sum(total)
    return sum(1 for b, g in zip(boys, girls) if Fraction(b + g) > Fraction(pct * T, 100))


def check(boys=(15, 20, 10, 18, 21), girls=(10, 12, 14, 15, 9), total=(21, 15), pct=80):
    T = sum(total)
    return sum(1 for b, g in zip(boys, girls) if 100 * (b + g) > pct * T)
