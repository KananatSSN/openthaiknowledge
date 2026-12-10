"""ข้อ 18 — with u = 2^|3x − 1|: u² − 6u − 16 = 0, u = 8 (u > 0), so |3x − 1| = 3, x = 4/3 or −2/3; the sum is 2/3.

The answer is the sum of the solutions of 4^|ax + b| − c = m·2^|ax + b|. ``check`` scans for sign changes
and bisects."""

import math

PARAMS = {'a': 3, 'b': -1, 'c': 16, 'm': 6}
ANSWER = 2 / 3
TOL = 1e-8
VARIANTS = [{'c': 27}, {'a': 2, 'b': 5}, {'a': 5, 'b': 2, 'c': 7, 'm': 6}]


def solve(a=3, b=-1, c=16, m=6):
    u = (m + math.sqrt(m * m + 4 * c)) / 2
    t = math.log2(u)                                  # |ax + b| = t
    if t < 0:
        return 0
    return -b / a if t == 0 else -2 * b / a


def check(a=3, b=-1, c=16, m=6):
    f = lambda x: 4 ** abs(a * x + b) - c - m * 2 ** abs(a * x + b)
    roots, x, step = [], -20.0, 0.0003
    while x < 20:
        if f(x) * f(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            roots.append(lo)
        x += step
    return sum(roots)
