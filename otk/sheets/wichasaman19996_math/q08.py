"""ข้อ 8 — in 100, 101, 101, 102, 103, 104, 105 the mode is 101 but the median is 102; every other set has
median = mode.

The answer is the one data set whose median differs from its mode. ``check`` counts and sorts by hand."""

import statistics

PARAMS = {'sets': ((1.2, 1.3, 1.4, 1.7, 1.7, 1.8, 1.9), (11, 12, 13, 16, 16, 16, 17),
                   (15, 16, 17, 17, 17, 17, 18), (100, 101, 101, 102, 103, 104, 105),
                   (100, 101, 102, 102, 103, 104, 105))}
ANSWER = (100, 101, 101, 102, 103, 104, 105)
VARIANTS = [{'sets': ((1, 2, 2, 3, 4), (1, 1, 1, 2, 3, 4, 5))},
            {'sets': ((5, 6, 7, 7, 8), (1, 2, 3, 3, 3), (2, 2, 3, 4, 5))},
            {'sets': ((4, 4, 4, 5, 9), (1, 3, 5, 5, 7), (6, 6, 6, 8, 9, 9, 10))}]


def solve(sets=PARAMS['sets']):
    hits = [s for s in sets if len(statistics.multimode(s)) == 1
            and statistics.median(s) != statistics.mode(s)]
    return hits[0] if len(hits) == 1 else None


def check(sets=PARAMS['sets']):
    hits = []
    for s in sets:
        counts = {v: list(s).count(v) for v in s}
        top = max(counts.values())
        modes = [v for v, c in counts.items() if c == top]
        ordered = sorted(s)
        n = len(ordered)
        med = ordered[n // 2] if n % 2 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2
        if len(modes) == 1 and med != modes[0]:
            hits.append(s)
    return hits[0] if len(hits) == 1 else None
