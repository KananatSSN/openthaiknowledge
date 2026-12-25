"""ข้อ 13 — arccos x = 90° − arcsin x, so π/2552 = 90° − 2 arcsin x and its sine is cos(2 arcsin x) = 1 − 2x²: choice 2.

2552 is ``n``. The answer lists the choices that agree. ``check`` finds x by bisection."""
import math

PARAMS = {'n': 2552}
ANSWER = (2,)
VARIANTS = [{'n': 6}, {'n': 10}, {'n': 4}]


def match(x, n):
    return tuple(i for i, v in enumerate((2 * x, 1 - 2 * x * x, 2 * x * x - 1, -2 * x), 1) if abs(v - math.sin(math.pi / n)) < 1e-9)


def solve(n):
    return match(math.sin(math.pi / 4 - math.pi / (2 * n)), n)


def check(n):
    lo, hi = -1.0, 1.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.acos(x) - math.asin(x) > math.pi / n else (lo, x)
    return match(lo, n)
