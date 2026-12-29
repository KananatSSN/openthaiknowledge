"""ข้อ 30 — The marks are x, 48, x + 12 with sum 150: 45, 48, 57. The variance is (25 + 4 + 49)/3 = 26.

The three people are the whole group (population variance). ``check`` tries whole marks."""
import statistics
from fractions import Fraction

PARAMS = {'mean': 50, 'median': 48, 'spread': 12}
ANSWER = 26
VARIANTS = [{'mean': 51, 'spread': 9}, {'mean': 49, 'spread': 15}, {'mean': 60, 'median': 62, 'spread': 10}]


def solve(mean=50, median=48, spread=12):
    x = Fraction(3 * mean - median - spread, 2)
    return Fraction((x - mean) ** 2 + (median - mean) ** 2 + (x + spread - mean) ** 2, 3)


def check(mean=50, median=48, spread=12):
    data, = [(x, median, x + spread) for x in range(median - spread, median + 1)
             if 2 * x + spread + median == 3 * mean]
    return statistics.pvariance([Fraction(v) for v in data])
