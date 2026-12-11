"""ข้อ 25 — in 5, 6, 7, 7, 7, 8, 9 the mode, median and mean are all 7; each other option breaks one of them.

The answer is the data set. ``solve`` uses ``statistics``; ``check`` counts and averages by hand."""

import statistics
from fractions import Fraction

PARAMS = {'sets': ((3, 3, 3, 5, 7, 7), (2, 2, 3, 3, 3, 4), (4, 4, 4, 5, 5, 6, 6), (5, 6, 7, 7, 7, 8, 9),
                   (2, 2, 2, 2, 2, 3, 4))}
ANSWER = (5, 6, 7, 7, 7, 8, 9)
VARIANTS = [{'sets': ((1, 2, 2, 3), (1, 1, 2, 5))}, {'sets': ((4, 5, 5, 6), (4, 4, 5, 9), (1, 2, 3))},
            {'sets': ((0, 3, 3, 3, 6), (0, 3, 3, 4, 6))}]


def solve(sets=PARAMS['sets']):
    hits = [s for s in sets if len(statistics.multimode(s)) == 1
            and statistics.mode(s) == statistics.median(s) == statistics.mean(s)]
    return hits[0] if len(hits) == 1 else None


def check(sets=PARAMS['sets']):
    hits = []
    for s in sets:
        c = {v: s.count(v) for v in s}
        top = max(c.values())
        modes = [v for v in c if c[v] == top]
        d = sorted(s)
        n = len(d)
        med = Fraction(d[n // 2]) if n % 2 else Fraction(d[n // 2 - 1] + d[n // 2], 2)
        if len(modes) == 1 and modes[0] == med == Fraction(sum(s), n):
            hits.append(s)
    return hits[0] if len(hits) == 1 else None
