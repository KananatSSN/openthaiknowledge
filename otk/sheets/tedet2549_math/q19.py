"""ข้อ 19 — A number stands in the table once for each divisor: 4, 9, 25 and 49.

``check`` writes the table; h is the bound 100."""
from math import isqrt

PARAMS = {'h': 100}
ANSWER = 4
VARIANTS = [{'h': 200}]


def solve(h=100):
    return sum(all(p % d for d in range(2, p)) for p in range(2, isqrt(h) + 1))


def check(h=100):
    times = {}
    for row in range(1, h + 1):
        for n in range(row, h + 1, row):
            times[n] = times.get(n, 0) + 1
    return sum(v == 3 for v in times.values())

