"""ข้อ 27 — 39 scores; P₈₅ sits at position 0.85 · 40 = 34, the score 83. Those at or above it are 83, 85, 88, 89, 91, 92, mean 88.

The answer is the mean of the scores at or above the P-th percentile (position P(N + 1)/100, interpolated).
``solve`` uses the position rule; ``check`` uses ``statistics.quantiles`` (the same (N + 1) rule) on the
data."""

import math
import statistics
from fractions import Fraction

PLOT = ((3, (0, 4, 5, 6, 6)), (4, (1, 3, 3, 6, 7, 8, 8)), (5, (2, 4, 5, 5, 7)), (6, (0, 1, 1, 4, 4, 5, 9)),
        (7, (1, 2, 2, 3, 3, 6, 7, 7)), (8, (1, 3, 5, 8, 9)), (9, (1, 2)))
PARAMS = {'plot': PLOT, 'P': 85}
ANSWER = 88
VARIANTS = [{'P': 90}, {'P': 75}, {'plot': ((1, (2, 4, 6, 8)), (2, (0, 1, 3, 5, 7)), (3, (2, 9))), 'P': 70}]


def _data(plot):
    return sorted(10 * s + leaf for s, leaves in plot for leaf in leaves)


def solve(plot=PLOT, P=85):
    d = _data(plot)
    pos = Fraction(P * (len(d) + 1), 100)
    k = math.floor(pos)
    cut = d[k - 1] + (pos - k) * (d[k] - d[k - 1]) if pos != k else d[k - 1]
    top = [x for x in d if x >= cut]
    return Fraction(sum(top), len(top))


def check(plot=PLOT, P=85):
    d = _data(plot)
    cut = statistics.quantiles(d, n=100, method='exclusive')[P - 1]
    top = [x for x in d if x >= cut - 1e-9]
    return sum(top) / len(top)
