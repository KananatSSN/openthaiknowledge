"""ข้อ 37 — with t = log₃ x: (t + 2)² − 6t − 7 = 0, t² − 2t − 3 = 0, and the product of the roots x is 3^(sum of t) = 9.

The equation is (log₃ 9x)² − k log_√3 x − c = 0. ``check`` finds the roots x of the printed form numerically."""
import math

PARAMS = {'k': 3, 'c': 7}
ANSWER = 9
TOL = 1e-8
VARIANTS = [{'c': 5}, {'k': 4}, {'k': 2, 'c': 10}]


def solve(k, c):
    return 3 ** (2 * k - 4)


def check(k, c):
    g = lambda x: math.log(9 * x, 3) ** 2 - k * math.log(x) / math.log(math.sqrt(3)) - c
    xs = [3 ** (-8 + i / 40 + 0.0013) for i in range(800)]
    product, count = 1.0, 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            product, count = product * a, count + 1
    return product if count == 2 else None
