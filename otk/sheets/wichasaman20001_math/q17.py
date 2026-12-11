"""ข้อ 17 — with L = log x: (2 + L)² + L + 2 = 0, L² + 5L + 6 = 0, L = −2 or −3, so x = 1/100 or 1/1000 and the sum is 11/1000.

The answer is the sum of the solutions of (log kx)² + 2 log₁₀₀ x + c = 0, k a power of 10. ``check`` scans
log x for sign changes of the original expression."""

import math
from fractions import Fraction

PARAMS = {'e': 2, 'c': 2}
ANSWER = Fraction(11, 1000)
TOL = 1e-9
VARIANTS = [{'c': 0}, {'e': 3, 'c': 1}, {'e': 1, 'c': -1}]


def solve(e=2, c=2):
    # (e + L)² + L + c = 0  →  L² + (2e + 1)L + e² + c = 0
    B, C = 2 * e + 1, e * e + c
    d = B * B - 4 * C
    r = math.isqrt(d)
    assert r * r == d
    Ls = {Fraction(-B + s * r, 2) for s in (1, -1)}
    return sum(Fraction(10) ** L for L in Ls)


def check(e=2, c=2):
    f = lambda L: (e + L) ** 2 + L + c               # log₁₀₀ x = L/2, so 2 log₁₀₀ x = L
    roots, L, step = [], -30.0 + 1e-5, 0.0007
    while L < 30:
        if f(L) * f(L + step) < 0:
            lo, hi = L, L + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if f(lo) * f(mid) <= 0 else (mid, hi)
            roots.append(lo)
        L += step
    return sum(10 ** r for r in roots)
