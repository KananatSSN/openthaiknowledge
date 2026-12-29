"""ข้อ 29 — Mode 74 (two eggs) and two heavier eggs, 77 and 81, so "more" is false; mean and median are both 69.5.

The answer lists the false options by number. ``check`` uses the statistics module."""
import statistics

PLOT = {5: (7, 8), 6: (7, 8, 9), 7: (0, 4, 4, 7), 8: (1,)}
PARAMS = {'plot': PLOT}
ANSWER = '4'
VARIANTS = [{'plot': {**PLOT, 8: (1, 3)}}, {'plot': {**PLOT, 6: (7, 7, 9)}}]


def solve(plot=PLOT):
    d = sorted(10 * s + v for s, leaves in plot.items() for v in leaves)
    n, top = len(d), max(d.count(v) for v in d)
    modes = sorted({v for v in d if d.count(v) == top})
    options = (len(modes) == 1, 2 * sum(d) == n * (d[(n - 1) // 2] + d[n // 2]), sum(v < 70 for v in d) == 5,
               sum(v > modes[-1] for v in d) > top)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if not t) or 'ไม่มี'


def check(plot=PLOT):
    d = [int(f'{s}{v}') for s in plot for v in plot[s]]
    modes = statistics.multimode(d)
    heavy = [v for v in d if v > max(modes)]
    options = (len(modes) < 2, statistics.mean(d) == statistics.median(d), len(plot[5]) + len(plot[6]) == 5,
               len(heavy) > d.count(max(modes)))
    return ', '.join(str(i) for i, t in enumerate(options, 1) if not t) or 'ไม่มี'
