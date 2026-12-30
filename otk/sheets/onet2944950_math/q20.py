"""ข้อ 20 — The numbers are 2, 4, 6, 6 with the sum 18: 36.

``check`` tries all sets of four; m is the median."""
from itertools import combinations_with_replacement

PARAMS = {'m': 5}
ANSWER = 36
VARIANTS = [{'m': 5.5}]


def solve(m=5):
    # lowest 2, then the two middle numbers, then 6: the mode is the largest number
    return round(2 * (2 + 2 * m + 6))


def check(m=5):
    found = {2 * sum(v) for v in combinations_with_replacement(range(1, 21), 4)
             if v[3] - v[0] == 4 and v[1] + v[2] == 2 * m and all(v.count(6) > v.count(w) for w in v if w != 6)}
    return found.pop() if len(found) == 1 else tuple(sorted(found))
