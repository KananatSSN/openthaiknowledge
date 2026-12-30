"""ข้อ 4 — Only (3) holds: both sides have the logarithm (log m)(log n).

``check`` tests the statements at many values; plus = True writes a sum on the right side of (2)."""
from math import log

PARAMS = {'plus': False}
ANSWER = '3'
VARIANTS = [{'plus': True}]


def solve(plus=False):
    return '2, 3' if plus else '3'


def check(plus=False):
    good = [True] * 3
    for a in (0.5, 2, 3, 10):
        for m in (0.3, 1, 2, 7):
            for n in (0.6, 1, 4, 9):
                p, q = log(m) / log(a), log(n) / log(a)
                good[0] &= abs(log(m + n) / log(a) - p - q) < 1e-9
                good[1] &= abs(log(m * n) / log(a) - (p + q if plus else p * q)) < 1e-9
                good[2] &= abs(m ** q / n ** p - 1) < 1e-9
    return ', '.join(k for k, ok in zip('123', good) if ok)
