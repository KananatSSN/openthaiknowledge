"""ข้อ 43 — 3² + (9 − 5)² = 25. Options 2, 3 and 4 all hold for 25; "more than 9" says the most.

``check`` works the sum out for two sets of data."""
from math import sqrt

PARAMS = {'mean': 9}
ANSWER = '4'
VARIANTS = [{'mean': 5}]


def _strongest(v):
    ok = [(3, '4')] * (v > 9) + [(2, '3')] * (v >= 9) + [(1, '2')] * (v > 5) + [(1, '1')] * (v < 3)
    return max(ok)[1] if ok else '5'


def solve(mean=9):
    return _strongest(9 + (mean - 5) ** 2)


def check(mean=9):
    a, b = 3 * sqrt(5 / 2), 3 * sqrt(5 / 4)
    v = {round(sum((mean + d - 5) ** 2 for d in D) / 5, 9) for D in ((a, -a, 0, 0, 0), (b, b, -b, -b, 0))}
    return _strongest(v.pop()) if len(v) == 1 else '5'
