"""ข้อ 20 — 52 occurs three times, so there is a mode; the 10th and 11th of 20 values are 37 and 43, so the median is 40. Only (ข) is right.

The answer lists the right statements. ``check`` uses the statistics module."""
import statistics

PLOT = {2: (0, 0, 3, 5, 8), 3: (1, 4, 4, 6, 7), 4: (3, 3, 5, 7), 5: (1, 2, 2, 2), 6: (3, 5)}
PARAMS = {'plot': PLOT, 'claim': 40}
ANSWER = 'ข'
VARIANTS = [{'claim': 43}, {'plot': {1: (0, 2), 7: (0, 1)}, 'claim': 41}]


def solve(plot=PLOT, claim=40):
    d = sorted(10 * s + v for s, leaves in plot.items() for v in leaves)
    n = len(d)
    no_mode = len({d.count(v) for v in d}) == 1
    return ', '.join(k for k, t in (('ก', no_mode), ('ข', d[(n - 1) // 2] + d[n // 2] == 2 * claim)) if t) or 'ไม่มี'


def check(plot=PLOT, claim=40):
    d = [int(f'{s}{v}') for s in plot for v in plot[s]]
    true = ['ก'] if len(statistics.multimode(d)) == len(set(d)) else []
    if statistics.median(d) == claim:
        true.append('ข')
    return ', '.join(true) or 'ไม่มี'
