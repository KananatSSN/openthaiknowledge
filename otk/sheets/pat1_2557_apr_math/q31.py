"""ข้อ 31 — for x > 3 the equation is (x + 7)(x − 3) = 8(x − 2), x² − 4x − 5 = 0: x = 5 (−1 is not allowed). The sum is 5.

The last logarithm is of k²(x − 2)², k = 8 as printed. ``check`` scans the printed equation."""
import math

PARAMS = {'k': 8}
ANSWER = 5
TOL = 1e-7
VARIANTS = [{'k': 4}, {'k': 10}, {'k': 1}]


def solve(k):
    # x² + (4 − k)x + 2k − 21 = 0; its smaller root is below 3
    return (k - 4 + math.sqrt((k - 4) ** 2 - 4 * (2 * k - 21))) / 2


def check(k):
    lg = lambda base, v: math.log(v) / math.log(base)
    g = lambda x: lg(2, (x + 7) ** 2) + 4 * lg(4, x - 3) - 3 * lg(8, k * k * (x * x - 4 * x + 4))
    xs = [3.0003 + j / 100 for j in range(4000)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += a
    return total
