"""ข้อ 2.6 — five scores total 150 and seven average 28 (196), so the two add to 46 and differ by 2: 24 and 22.

The answer is the higher score. ``check`` tries scores."""

from fractions import Fraction

PARAMS = {'n': 5, 'mean': 30, 'drop': 2, 'diff': 2}
ANSWER = 24
VARIANTS = [{'drop': 3, 'diff': 5}, {'mean': 40}, {'n': 8, 'drop': 1}]


def solve(n=5, mean=30, drop=2, diff=2):
    two = (n + 2) * (mean - drop) - n * mean
    v = Fraction(two + diff, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(n=5, mean=30, drop=2, diff=2):
    return next((h for h in range(0, 1000) if n * mean + h + (h - diff) == (n + 2) * (mean - drop)), None)
