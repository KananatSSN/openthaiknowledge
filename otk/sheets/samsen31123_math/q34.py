"""ข้อ 34 — supplies are 10% of income and earn 18·140 = 2520, so income is 25200; fresh food (63%) is 15876 and canned (8%) 2016.
Costs: (15876 − 8000) + (2016 − 850) = 9042.

The answer is the cost. ``check`` scales the pie to baht."""

from fractions import Fraction

PARAMS = {'pct': (63, 19, 10, 8), 'items': (18, 140), 'profit': (8000, 850)}
ANSWER = 9042
VARIANTS = [{'items': (20, 140)}, {'profit': (7000, 500)}, {'pct': (60, 22, 10, 8)}]


def solve(pct=(63, 19, 10, 8), items=(18, 140), profit=(8000, 850)):
    total = Fraction(items[0] * items[1] * 100, pct[2])
    v = total * (pct[0] + pct[3]) / 100 - sum(profit)
    return int(v) if v.denominator == 1 else float(v)


def check(pct=(63, 19, 10, 8), items=(18, 140), profit=(8000, 850)):
    unit = Fraction(items[0] * items[1], pct[2])        # baht per percent
    fresh, canned = unit * pct[0], unit * pct[3]
    v = (fresh - profit[0]) + (canned - profit[1])
    return int(v) if v.denominator == 1 else float(v)
