"""ข้อ 19 — buying at 80% and reselling at 120% of that is 96% of the tag: 4% below it.

The answer is the percentage below the tag. ``check`` uses a tag of 1000 baht."""

from fractions import Fraction

PARAMS = {'off': 20, 'up': 20}
ANSWER = 4
VARIANTS = [{'up': 25}, {'off': 10}, {'off': 30, 'up': 10}]


def solve(off=20, up=20):
    v = 100 - Fraction((100 - off) * (100 + up), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(off=20, up=20):
    tag = 1000
    bought = tag - tag * off / 100
    sold = bought + bought * up / 100
    v = 100 * (tag - sold) / tag
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
