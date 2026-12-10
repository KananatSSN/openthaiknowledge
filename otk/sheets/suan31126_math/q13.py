"""ข้อ 13 — 15 rai is 15 × 400 = 6000 square wa, so 10,500,000 baht is 1,750 baht a square wa.

The answer is the price per square wa. ``check`` sells plot by plot."""

from fractions import Fraction

PARAMS = {'rai': 15, 'plot': (3, 4), 'money': 10500000}
ANSWER = 1750
VARIANTS = [{'money': 12000000}, {'rai': 12}, {'plot': (1, 2)}]


def solve(rai=15, plot=(3, 4), money=10500000):
    v = Fraction(money, rai * 400)
    return int(v) if v.denominator == 1 else float(v)


def check(rai=15, plot=(3, 4), money=10500000):
    plots = Fraction(rai) / Fraction(*plot)
    per_plot = money / plots
    v = per_plot / (Fraction(*plot) * 400)
    return int(v) if v.denominator == 1 else float(v)
