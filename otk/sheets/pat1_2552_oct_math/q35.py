"""ข้อ 35 — (x − 2)(x − 3) = 2 gives 1 and 4, and the logarithms need x > 3: 4.

2 is ``k``. ``check`` uses bisection on the printed equation."""
import math

PARAMS = {'k': 2}
ANSWER = 4
VARIANTS = [{'k': 6}, {'k': 12}, {'k': 1}]


def solve(k):
    return (5 + math.sqrt(1 + 4 * k)) / 2


def check(k):
    lo, hi = 3 + 1e-9, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 ** math.log10(x - 2) * 2 ** math.log10(x - 3) < 2 ** math.log10(k) else (lo, x)
    return lo
