"""ข้อ 3 — bought at 4,000 and sold at 3,500: a loss of 500/4000 = 12.5%.

The answer is the loss percentage. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'buy': 4000, 'sell': 3500}
ANSWER = 12.5
VARIANTS = [{'sell': 3600}, {'buy': 5000}, {'buy': 2500, 'sell': 2000}]


def solve(buy=4000, sell=3500):
    v = Fraction(100 * (buy - sell), buy)
    return int(v) if v.denominator == 1 else float(v)


def check(buy=4000, sell=3500):
    v = (1 - sell / buy) * 100
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
