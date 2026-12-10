"""ข้อ 1.7 — 3 parts at 70% and 2 parts at 50% give (210 + 100)/5 = 62% copper.

The answer is the percentage. The scan is partly illegible: the 3 parts are read as the 70% alloy (the other way gives 58).
``check`` melts whole kilograms."""

from fractions import Fraction

PARAMS = {'p1': 70, 'p2': 50, 'w1': 3, 'w2': 2}
ANSWER = 62
VARIANTS = [{'w1': 2, 'w2': 3}, {'p1': 80}, {'p2': 40, 'w2': 1}]
NOTE = 'The stem is partly illegible; the 3 parts are read as the 70% alloy.'


def solve(p1=70, p2=50, w1=3, w2=2):
    v = Fraction(p1 * w1 + p2 * w2, w1 + w2)
    return int(v) if v.denominator == 1 else float(v)


def check(p1=70, p2=50, w1=3, w2=2):
    kg = 7
    copper = w1 * kg * Fraction(p1, 100) + w2 * kg * Fraction(p2, 100)
    v = 100 * copper / ((w1 + w2) * kg)
    return int(v) if v.denominator == 1 else float(v)
