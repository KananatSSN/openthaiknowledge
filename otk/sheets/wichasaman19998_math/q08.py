"""ข้อ 8 — the stem-and-leaf plot lists 44 45 | 51 51 53 | 61 61 61 62 64 68 | 70 71 72 73 | 81 82 (17 values):
the mode is 61 and the median (9th value) is 62, so the median exceeds the mode by 1.

The answer is (median, mode). ``solve`` uses ``statistics``; ``check`` counts and sorts by hand."""

import statistics

PARAMS = {'plot': ((4, (4, 5)), (5, (1, 1, 3)), (6, (1, 1, 1, 2, 4, 8)), (7, (0, 1, 2, 3)), (8, (1, 2)))}
ANSWER = (62, 61)
VARIANTS = [{'plot': ((1, (2, 2, 5)), (2, (0, 3)))}, {'plot': ((3, (1, 4, 4, 4)), (4, (0, 0, 2, 9)), (5, (5,)))},
            {'plot': ((6, (0, 7, 7)), (7, (1, 1, 1, 6)), (8, (3, 3)))}]


def _data(plot):
    return [10 * stem + leaf for stem, leaves in plot for leaf in leaves]


def solve(plot=PARAMS['plot']):
    data = _data(plot)
    modes = statistics.multimode(data)
    return (statistics.median(data), modes[0]) if len(modes) == 1 else None


def check(plot=PARAMS['plot']):
    data = sorted(_data(plot))
    counts = {}
    for v in data:
        counts[v] = counts.get(v, 0) + 1
    top = max(counts.values())
    modes = [v for v, c in counts.items() if c == top]
    n = len(data)
    med = data[n // 2] if n % 2 else (data[n // 2 - 1] + data[n // 2]) / 2
    return (med, modes[0]) if len(modes) == 1 else None
