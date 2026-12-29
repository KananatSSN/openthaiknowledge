"""ข้อ 35 — the first three squares add to 3(9 + 64) = 219, leaving 348 for the others; 348/3 − 10² = 16.

``check`` uses actual numbers with the given means and spread."""
from math import sqrt

PARAMS = {'m1': 8, 's1': 3, 'm2': 10, 'total': 567}
ANSWER = 4
VARIANTS = [{'total': 594}, {'s1': 4}]


def solve(m1=8, s1=3, m2=10, total=567):
    return sqrt((total - 3 * (s1 * s1 + m1 * m1)) / 3 - m2 * m2)


def check(m1=8, s1=3, m2=10, total=567):
    w = s1 * sqrt(3 / 2)                # m − w, m, m + w has standard deviation s1
    left = total - sum(v * v for v in (m1 - w, m1, m1 + w))
    lo, hi = 0.0, 100.0
    for _ in range(100):
        u = (lo + hi) / 2
        lo, hi = (u, hi) if sum(v * v for v in (m2 - u, m2, m2 + u)) < left else (lo, u)
    return sqrt(2 * lo * lo / 3)
