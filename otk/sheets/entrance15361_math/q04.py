"""ข้อ 4 — with t = 2^(x − 1): t² + t + p = 2ᵐ(t + 1); the x's add to 2 + log₂(product of the t's).

``check`` finds the sign changes of the equation in x."""
from math import log2

PARAMS = {'p': 6, 'm': 2}
ANSWER = 3
VARIANTS = [{'p': 5}, {'p': 12, 'm': 3}]


def solve(p=6, m=2):
    return 2 + log2(p - 2 ** m)


def check(p=6, m=2):
    def f(x):
        t = 2 ** (x - 1)
        return log2(t * t + t + p) - m - log2(t + 1)
    total, x, step = 0, -8.0, 0.00937
    while x < 8:
        if f(x) * f(x + step) < 0:
            lo, hi = x, x + step
            for _ in range(80):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
            total += lo
        x += step
    return total
