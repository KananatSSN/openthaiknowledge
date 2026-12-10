"""ข้อ 26 — the stem-and-leaf plot gives 47 47 49 | 51 51 51 51 52 53 53 53 53 55 57 57 grams: x̄ = 52 and the
sample standard deviation (dividing by n − 1, as the printed key does) is s = 3, so [49, 55] keeps 11 limes.
With the population deviation (2.90) the count would be 9, which is not an option.

The answer is how many values lie in [x̄ − s, x̄ + s]. ``solve`` uses ``statistics.stdev``; ``check`` works
with exact sums of squares and compares squared distances."""

import statistics
from fractions import Fraction

PARAMS = {'plot': ((4, (7, 7, 9)), (5, (1, 1, 1, 1, 2, 3, 3, 3, 3, 5, 7, 7)))}
ANSWER = 11
VARIANTS = [{'plot': ((1, (0, 2, 4, 6, 8)), (2, (0, 2, 4)))}, {'plot': ((3, (1, 5, 5, 5, 9)), (4, (2, 3)))},
            {'plot': ((6, (0, 1, 1, 2)), (7, (0, 9)), (8, (5,)))}]


def _data(plot):
    return [10 * stem + leaf for stem, leaves in plot for leaf in leaves]


def solve(plot=PARAMS['plot']):
    data = _data(plot)
    m, s = statistics.fmean(data), statistics.stdev(data)
    return sum(1 for x in data if m - s - 1e-9 <= x <= m + s + 1e-9)


def check(plot=PARAMS['plot']):
    data = _data(plot)
    n = len(data)
    m = Fraction(sum(data), n)
    var = sum((x - m) ** 2 for x in data) / (n - 1)
    return sum(1 for x in data if (x - m) ** 2 <= var)
