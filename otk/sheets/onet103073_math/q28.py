"""ข้อ 28 — The data are 6, 6, 8, 14, 16 (mean 10): s² = 88/4 = 22, so s = √22.

The mode comes at least twice below the median, the largest is 6 + 10. ``check`` searches all sets of five whole numbers."""
import statistics
from itertools import combinations_with_replacement

PARAMS = {'mode': 6, 'median': 8, 'spread': 10, 'mean': 10}
ANSWER = 22 ** 0.5
VARIANTS = [{'median': 9}, {'mode': 5, 'mean': 9}, {'spread': 12, 'mean': 11}]


def solve(mode=6, median=8, spread=10, mean=10):
    top = mode + spread
    data = [mode, mode, median, 5 * mean - 2 * mode - median - top, top]
    return (sum((x - mean) ** 2 for x in data) / 4) ** 0.5


def check(mode=6, median=8, spread=10, mean=10):
    found = {statistics.stdev(d) for d in combinations_with_replacement(range(0, 31), 5)
             if d[2] == median and d[4] - d[0] == spread and sum(d) == 5 * mean and statistics.multimode(d) == [mode]}
    value, = found
    return value
