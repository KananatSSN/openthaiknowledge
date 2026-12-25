"""ข้อ 17 — 4 + 2a + b = 1 and 5a + b = 2 give a = 5/3, b = −19/3: a − b = 8.

The pieces change at ``p`` and ``q``. ``check`` closes the gap at p by bisection on a."""
import math

PARAMS = {'p': 2, 'q': 5}
ANSWER = 8
VARIANTS = [{'q': 10}, {'p': 5, 'q': 10}, {'p': 1, 'q': 2}]


def solve(p, q):
    a = (math.sqrt(q - 1) - math.sqrt(p - 1) + p * p) / (q - p)
    return a - (math.sqrt(q - 1) - a * q)


def check(p, q):
    b_of = lambda a: math.sqrt(q - 1) - a * q
    gap = lambda a: p * p + a * p + b_of(a) - math.sqrt(p - 1)
    lo, hi = -1000.0, 1000.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if gap(a) > 0 else (lo, a)
    return lo - b_of(lo)
