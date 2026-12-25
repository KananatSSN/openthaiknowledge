"""ข้อ 28 — 3 + 3 = 6 women and 3 + 1 = 4 men in 3 + 3 runs; C(5, 2)·C(3, 2)/3 patterns, so C(5, 2)·4!·6! = 172,800.

``wm``, ``mm`` and ``ww`` are the three printed counts. ``check`` tries all patterns with one woman in a fixed seat."""
from itertools import combinations
from math import comb, factorial

PARAMS = {'wm': 3, 'mm': 1, 'ww': 3}
ANSWER = 172800
VARIANTS = [{'wm': 2, 'mm': 0, 'ww': 1}, {'wm': 1, 'mm': 2, 'ww': 3}, {'wm': 2, 'mm': 2, 'ww': 2}]


def solve(wm, mm, ww):
    w, m = wm + ww, wm + mm
    return comb(w - 1, wm - 1) * comb(m - 1, wm - 1) * factorial(w) * factorial(m) // wm


def check(wm, mm, ww):
    w, m = wm + ww, wm + mm
    n, good = w + m, 0
    for rest in combinations(range(1, n), w - 1):
        seat = [k == 0 or k in rest for k in range(n)]    # True for a woman; the seat k + 1 is on the right of k
        good += (sum(seat[k] and not seat[(k + 1) % n] for k in range(n)) == wm
                 and sum(not seat[k] and not seat[k - 1] for k in range(n)) == mm
                 and sum(seat[k] and seat[k - 1] for k in range(n)) == ww)
    return good * factorial(w - 1) * factorial(m)
