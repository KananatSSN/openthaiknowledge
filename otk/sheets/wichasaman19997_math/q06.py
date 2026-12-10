"""ข้อ 6 — log_a b = 3 makes b = a³, so log a + 3 log a = 2, log a = 1/2 and a = √10.

The answer is a when log_a b = k and log a + log b = s. ``check`` bisects on a."""

import math

PARAMS = {'k': 3, 's': 2}
ANSWER = math.sqrt(10)
VARIANTS = [{'k': 1}, {'k': 4, 's': 5}, {'s': -1}]


def solve(k=3, s=2):
    return 10 ** (s / (k + 1))


def check(k=3, s=2):
    g = lambda a: math.log10(a) + math.log10(a ** k) - s       # rises with a
    lo, hi = 1e-6, 1e6
    for _ in range(300):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    return lo
