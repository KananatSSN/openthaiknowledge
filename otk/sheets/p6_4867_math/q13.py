"""ข้อ 13 — bought 3000, sold 3900: profit 900, 30% (option 1).

The answer is (profit, percentage); a loss is negative. ``check`` recomputes from the selling price."""

from fractions import Fraction

PARAMS = {'cost': 3000, 'sale': 3900}
ANSWER = (900, 30)
VARIANTS = [{'sale': 2700}, {'cost': 2000, 'sale': 2500}, {'cost': 800, 'sale': 600}]


def solve(cost=3000, sale=3900):
    g = sale - cost
    v = Fraction(100 * g, cost)
    return (g, int(v) if v.denominator == 1 else float(v))


def check(cost=3000, sale=3900):
    p = (sale / cost - 1) * 100
    return (sale - cost, int(round(p)) if abs(p - round(p)) < 1e-9 else p)
