"""ข้อ 24 — 384 = 2⁷·3 gives 2(x + y) = 7, and 3x − 2y = 3; so x = 2, y = 3/2 and xy = 3.

The equations are 3^(p − 2x) 4^(x + y) = N·9^y and 3x − 2y = w. ``check`` substitutes y from the second and bisects."""
import math

PARAMS = {'p': 8, 'N': 384, 'w': 3}
ANSWER = 3
TOL = 1e-8
VARIANTS = [{'w': -2}, {'p': 6, 'N': 96}, {'p': 5, 'N': 48, 'w': 1}]


def solve(p, N, w):
    s = (p * math.log(3) - math.log(N)) / (2 * math.log(1.5))
    x = (w + 2 * s) / 5
    return x * (s - x)


def check(p, N, w):
    y_of = lambda x: (3 * x - w) / 2
    g = lambda x: 3 ** (p - 2 * x) * 4 ** (x + y_of(x)) / (N * 9 ** y_of(x))
    lo, hi = -20.0, 20.0                                 # falls as x grows
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) > 1 else (lo, x)
    return lo * y_of(lo)
