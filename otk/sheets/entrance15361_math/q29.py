"""ข้อ 29 — f = px³ + qx² + x + 1; the integral over [−1, 1] keeps only qx² + 1, which gives q, and f(1) = 1 gives p = −1 − q.

``check`` adds f up by Simpson's rule for whole q."""
from fractions import Fraction as F

PARAMS = {'total': 6}
ANSWER = 13
VARIANTS = [{'total': 4}, {'total': 10}]


def solve(total=6):
    q = 3 * (F(total, 2) - 1)
    return (1 + q) + q - 1 + 1


def check(total=6):
    for q in range(-60, 61):
        def f(x):
            return (-1 - q) * x ** 3 + q * x * x + x + 1
        if F(f(-1) + 4 * f(0) + f(1), 3) == total:      # exact for a cubic
            return f(-1)
