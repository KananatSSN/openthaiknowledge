"""ข้อ 40 — P₅₀ of 32 scores is at place 16.5: the 16th is 54 and the 17th 56, so it is 55.

``check`` uses the statistics module."""
import statistics

PLOT = {3: '049', 4: '077888', 5: '00122346677889', 6: '0233689', 7: '01'}
PARAMS = {'plot': PLOT}
ANSWER = 55
VARIANTS = [{'plot': {**PLOT, 3: '9'}}, {'plot': {**PLOT, 7: '01234567'}}]


def solve(plot=PLOT):
    d = sorted(10 * s + int(v) for s, leaves in plot.items() for v in leaves)
    whole, part = divmod(50 * (len(d) + 1), 100)
    return d[whole - 1] + part / 100 * (d[whole] - d[whole - 1])


def check(plot=PLOT):
    return statistics.median([int(f'{s}{v}') for s in plot for v in plot[s]])
