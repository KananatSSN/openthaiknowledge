"""ข้อ 9 — (x − 2y)² = xy with z = x/y: z² − 5z + 4 = 0, and x > 2y leaves z = 4.

2 is ``k``. ``check`` uses bisection on the printed equation with y = 1."""
import math

PARAMS = {'k': 2}
ANSWER = 4
VARIANTS = [{'k': 6}, {'k': 12}, {'k': 1}]


def solve(k):
    return (2 * k + 1 + math.sqrt(4 * k + 1)) / 2


def check(k):
    lo, hi = k + 1e-9, 1000.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 6 * math.log10(x - k) < math.log10(x ** 3) + math.log10(1) else (lo, x)
    return lo
