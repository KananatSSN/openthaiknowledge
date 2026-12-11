"""ข้อ 9 — the 20 values from the stem-and-leaf plot put 58 and 60 in 10th and 11th place, so the median is 59.

The answer is the median. ``solve`` uses ``statistics``; ``check`` sorts and averages the middle pair by hand."""

import statistics

PARAMS = {'plot': ((4, (2, 4, 5, 6)), (5, (1, 1, 2, 3, 5, 8)), (6, (0, 1, 1, 3)), (7, (0, 1, 2)), (8, (1, 2, 3)))}
ANSWER = 59
VARIANTS = [{'plot': ((4, (2, 4)), (5, (1, 5, 8)))}, {'plot': ((1, (0, 0, 9)), (2, (3, 3, 4, 7)))},
            {'plot': ((6, (1,)), (7, (2, 2, 8)), (8, (0, 4)), (9, (9,)))}]


def _data(plot):
    return [10 * s + leaf for s, leaves in plot for leaf in leaves]


def solve(plot=PARAMS['plot']):
    return statistics.median(_data(plot))


def check(plot=PARAMS['plot']):
    d = sorted(_data(plot))
    n = len(d)
    return d[n // 2] if n % 2 else (d[n // 2 - 1] + d[n // 2]) / 2
