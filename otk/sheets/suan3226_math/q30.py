"""ข้อ 30 — art takes 100 − 20 − 45 = 35% of 400: 140 pupils.

The answer is the art club's members. ``check`` counts the other clubs first."""

from fractions import Fraction

PARAMS = {'n': 400, 'pct': (20, 45)}
ANSWER = 140
VARIANTS = [{'n': 600}, {'pct': (25, 45)}, {'n': 200, 'pct': (30, 30)}]


def solve(n=400, pct=(20, 45)):
    v = Fraction(n * (100 - sum(pct)), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(n=400, pct=(20, 45)):
    return n - sum(n * p // 100 for p in pct)
