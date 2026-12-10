"""ข้อ 3 — 12,000 plus 12% is 13,440 baht.

The answer is the price. ``check`` adds the profit separately."""

from fractions import Fraction

PARAMS = {'cost': 12000, 'pct': 12}
ANSWER = 13440
VARIANTS = [{'pct': 20}, {'cost': 15000}, {'cost': 8000, 'pct': 5}]


def solve(cost=12000, pct=12):
    v = Fraction(cost * (100 + pct), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(cost=12000, pct=12):
    v = cost + cost * pct / 100
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
