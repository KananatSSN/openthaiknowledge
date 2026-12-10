"""ข้อ 15 — 860 eggs are 80% of the hens: 1075 hens.

The answer is the hens. ``check`` tries flock sizes."""

from fractions import Fraction

PARAMS = {'eggs': 860, 'pct': 80}
ANSWER = 1075
VARIANTS = [{'eggs': 900}, {'pct': 86}, {'eggs': 600, 'pct': 75}]


def solve(eggs=860, pct=80):
    v = Fraction(eggs * 100, pct)
    return int(v) if v.denominator == 1 else float(v)


def check(eggs=860, pct=80):
    return next(n for n in range(1, 10 ** 5) if n * pct == eggs * 100)
