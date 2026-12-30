"""ข้อ 22 — 3 occurs seven times, 2 six times.

``check`` sorts the marks and looks for the longest run; last is the last mark."""
from itertools import groupby

PARAMS = {'last': 1}
ANSWER = 3
VARIANTS = [{'last': 2}]


def solve(last=1):
    v = [2, 2, 3, 1, 3, 3, 1, 4, 3, 2, 4, 3, 3, 2, 2, 4, 3, 1, 2, last]
    top = max(v.count(k) for k in v)
    m = tuple(k for k in (1, 2, 3, 4) if v.count(k) == top)
    return m[0] if len(m) == 1 else m


def check(last=1):
    v = sorted([2, 2, 3, 1, 3, 3, 1, 4, 3, 2, 4, 3, 3, 2, 2, 4, 3, 1, 2, last])
    runs = [(len(list(g)), k) for k, g in groupby(v)]
    m = tuple(k for n, k in runs if n == max(runs)[0])
    return m[0] if len(m) == 1 else m

