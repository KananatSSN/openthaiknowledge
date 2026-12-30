"""ข้อ 24 — a + b + c + d + e = 62 and e = 14; the median can be 12, 13 or 14.

``check`` tests all data; m is the mean 12."""
from itertools import combinations_with_replacement
from statistics import median, multimode

PARAMS = {'m': 12}
ANSWER = 39
VARIANTS = [{'m': 11}]


def solve(m=12):
    # with e = 14 the others add to 7m - 36
    s = 7 * m - 36
    return sum({t[2] for t in ((a, b, c, s - a - b - c) for a in range(8, 15) for b in range(a, 15) for c in range(b, 15)) if t[2] <= t[3] <= 14 and all((8, *t, 14, 14).count(v) < (8, *t, 14, 14).count(14) for v in range(8, 14))})


def check(m=12):
    out = set()
    for t in combinations_with_replacement(range(8, 15), 5):
        d = (8, *t, 14)
        if sum(d) == 7 * m and multimode(d) == [14]:
            out.add(median(d))
    return sum(out)

