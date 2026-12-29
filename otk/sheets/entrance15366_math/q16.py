"""ข้อ 16 — f(1) = 3, f(2) = 8; 2x + 8 = 8 at x = 0, where 3x − 1 = −1.

``check`` tries thirds for the input of g."""
from fractions import Fraction as F

PARAMS = {'f0': 1, 'n': 2}
ANSWER = -1
VARIANTS = [{'f0': 3}, {'n': 3}]


def solve(f0=1, n=2):
    value = f0 + 3 * n * (n - 1) // 2 + 2 * n
    return 3 * F(value - 8, 2) - 1


def check(f0=1, n=2):
    f = f0
    for x in range(n):
        f = 3 * x + 2 + f
    return next(F(k, 6) for k in range(-600, 601) if 2 * (F(k, 6) + 1) / 3 + 8 == f)
