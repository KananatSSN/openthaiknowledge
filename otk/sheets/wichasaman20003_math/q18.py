"""ข้อ 18 — with t = 3^(log x): t² − 10t + 9 = 0, t = 1 or 9, so log x = 0 or 2 and x = 1 or 100: sum 101.

The answer is the sum of the solutions of 9^(log x) − s·3^(log x) + p = 0 where the roots in t are powers of 3.
``check`` scans log x for sign changes."""

import math

PARAMS = {'s': 10, 'p': 9}
ANSWER = 101
TOL = 1e-6
VARIANTS = [{'s': 28, 'p': 27}, {'s': 12, 'p': 27}, {'s': 82, 'p': 81}]


def solve(s=10, p=9):
    d = math.isqrt(s * s - 4 * p)
    ts = {(s + d) // 2, (s - d) // 2}
    total = 0
    for t in ts:
        k = round(math.log(t, 3))
        assert 3 ** k == t
        total += 10 ** k
    return total


def check(s=10, p=9):
    g = lambda L: 9 ** L - s * 3 ** L + p
    roots, L, step = [], -10.0 + 1e-6, 0.0003
    while L < 10:
        if g(L) * g(L + step) < 0:
            lo, hi = L, L + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
            roots.append(lo)
        L += step
    return sum(10 ** r for r in roots)
