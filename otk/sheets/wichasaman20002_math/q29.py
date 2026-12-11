"""ข้อ 29 — the mode is 10 (three 10s); a median of 12 needs the 5th and 6th values to average 12, which happens only for x = 12.
The mean is (111 + 12)/10 = 12.3.

The answer is the mean. ``solve`` counts the mode and takes the middle pair by hand for each score x;
``check`` uses ``statistics`` for the same search."""

import statistics
from fractions import Fraction

PARAMS = {'data': (10, 11, 10, 15, 12, 14, 10, 13, 16), 'gap': 2, 'full': 20}
ANSWER = Fraction(123, 10)
VARIANTS = [{'data': (5, 5, 5, 7, 8, 9, 10, 12, 14), 'gap': 3}, {'data': (3, 3, 3, 6, 7, 8, 9, 10, 12), 'gap': 4},
            {'data': (6, 6, 6, 7, 9, 11, 12, 15, 18), 'gap': 3}]


def solve(data=PARAMS['data'], gap=2, full=20):
    hits = []
    for x in range(1, full + 1):
        d = sorted(data + (x,))
        c = {v: d.count(v) for v in d}
        top = max(c.values())
        modes = [v for v in c if c[v] == top]
        med = Fraction(d[4] + d[5], 2)
        if len(modes) == 1 and med - modes[0] == gap:
            hits.append(Fraction(sum(d), 10))
    hits = sorted(set(hits))
    return hits[0] if len(hits) == 1 else None


def check(data=PARAMS['data'], gap=2, full=20):
    hits = set()
    for x in range(1, full + 1):
        d = data + (x,)
        if len(statistics.multimode(d)) == 1 and statistics.median(d) - statistics.mode(d) == gap:
            hits.add(statistics.mean(d))
    return hits.pop() if len(hits) == 1 else None
