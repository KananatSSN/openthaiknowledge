"""ข้อ 12 — a discount of 20 on 400 is 5% (option 1).

The answer is the discount percentage. ``check`` tries percentages."""

from fractions import Fraction

PARAMS = {'tag': 400, 'paid': 380}
ANSWER = 5
VARIANTS = [{'paid': 360}, {'tag': 500, 'paid': 425}, {'tag': 250, 'paid': 200}]


def solve(tag=400, paid=380):
    v = Fraction(100 * (tag - paid), tag)
    return int(v) if v.denominator == 1 else float(v)


def check(tag=400, paid=380):
    for p in range(0, 101):
        if tag * (100 - p) == paid * 100:
            return p
    return None
