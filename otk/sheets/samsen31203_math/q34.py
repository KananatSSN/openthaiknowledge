"""ข้อ 34 — of 36 pupils the days had 25, 32, 24, 33 and 30 present, so 11, 4, 12, 3 and 6 absent; more than 20% (7.2) were absent on
2 days.

The answer is the number of days. ``check`` compares whole numbers."""

from fractions import Fraction

PARAMS = {'boys': (15, 20, 10, 18, 21), 'girls': (10, 12, 14, 15, 9), 'total': (21, 15), 'pct': 20}
ANSWER = 2
VARIANTS = [{'pct': 10}, {'girls': (10, 12, 14, 15, 5)}, {'total': (25, 15)}]


def solve(boys=(15, 20, 10, 18, 21), girls=(10, 12, 14, 15, 9), total=(21, 15), pct=20):
    T = sum(total)
    return sum(1 for b, g in zip(boys, girls) if T - b - g > Fraction(pct * T, 100))


def check(boys=(15, 20, 10, 18, 21), girls=(10, 12, 14, 15, 9), total=(21, 15), pct=20):
    T = sum(total)
    return sum(1 for b, g in zip(boys, girls) if 100 * (T - b - g) > pct * T)
