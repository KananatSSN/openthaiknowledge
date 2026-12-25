"""ข้อ 18 — x − y = 7/2 and 2x + y = 4, so x = 5/2 and y = −1.

``p`` and ``q`` are the 128 and 81. ``check`` uses bisection on y."""
import math

PARAMS = {'p': 128, 'q': 81}
ANSWER = -1
VARIANTS = [{'p': 2}, {'q': 3}, {'p': 32, 'q': 9}]


def solve(p, q):
    return (math.log(q, 3) - math.log2(p)) / 3


def check(p, q):
    lo, hi = -50.0, 50.0
    for _ in range(200):
        y = (lo + hi) / 2
        x = (math.log(q, 3) - y) / 2
        lo, hi = (y, hi) if 4 ** (x - y) > p else (lo, y)
    return lo
