"""ข้อ 34 — 1/log 3 = log₃ 10. With u = x² + x: 3²ᵘ − 10·3ᵘ + 9 = 0, u = 0 or 2, x = 0, −1, 1, −2. B = {0, 1, 4} adds to 5.

9 is ``k`` and 10 is k + 1. ``check`` scans the equation."""
import math

PARAMS = {'k': 9}
ANSWER = 5
TOL = 1e-6
VARIANTS = [{'k': 729}, {'k': 3 ** 12}, {'k': 81}]


def solve(k):
    u = math.log(k, 3)
    r = math.sqrt(1 + 4 * u)
    return sum({0.0, 1.0} | {round(((-1 + e * r) / 2) ** 2, 9) for e in (1, -1)})


def check(k):
    def g(x):
        u = x * x + x
        return math.log(3 ** (2 * u) + k, 3) - u - math.log(k + 1, 3)
    xs = [-6.0037 + j / 100 for j in range(1201)]
    squares = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            if all(abs(a * a - s) > 1e-6 for s in squares):
                squares.append(a * a)
    return sum(squares)
