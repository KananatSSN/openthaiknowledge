"""ข้อ 29 — the weights 149, 150, 150, 154, 154, 155, 155, 161, 161, 161 have mean 155 and squared deviations adding to 196, so
s = √(196/9) = 14/3 and (9/7)s = 6: the open interval (149, 161) holds 6 cans.

The answer is the count inside (x̄ − ks, x̄ + ks), s the sample standard deviation. ``solve`` works with exact
sums; ``check`` uses ``statistics`` on Fractions and compares squares."""

import statistics
from fractions import Fraction

PLOT = ((14, (9,)), (15, (0, 0, 4, 4, 5, 5)), (16, (1, 1, 1)))
PARAMS = {'plot': PLOT, 'k': Fraction(9, 7)}
ANSWER = 6
VARIANTS = [{'k': 1}, {'k': Fraction(3, 2)}, {'plot': ((1, (0, 2, 4)), (2, (0, 0, 9))), 'k': Fraction(1, 2)}]


def _data(plot):
    return [10 * s + leaf for s, leaves in plot for leaf in leaves]


def solve(plot=PLOT, k=Fraction(9, 7)):
    d = _data(plot)
    n = len(d)
    m = Fraction(sum(d), n)
    var = sum((x - m) ** 2 for x in d) / (n - 1)
    return sum(1 for x in d if (x - m) ** 2 < k * k * var)


def check(plot=PLOT, k=Fraction(9, 7)):
    d = [Fraction(x) for x in _data(plot)]
    m, var = statistics.mean(d), statistics.variance(d)
    lo2 = k * k * var
    return sum(1 for x in d if abs(x - m) ** 2 < lo2)
