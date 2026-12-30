"""ข้อ 85 — f = x² − 4x + 7: A(0, 7), B(2, 3) and AB = √(4 + 16) = 2√5.

``check`` finds the constant by integrating numerically and B by a search; k is the 4 in f′."""
from math import hypot

PARAMS = {'k': 4}
ANSWER = 2 * 5 ** 0.5
VARIANTS = [{'k': 6}]


def solve(k=4):
    # the constant does not matter: B − A = (k/2, −k²/4)
    return hypot(k / 2, k * k / 4)


def check(k=4):
    def f(x, c):
        return x * x - k * x + c
    n = 100
    # Simpson's rule on [1, 2] with c = 0
    area = sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(1 + i / n, 0) for i in range(n + 1)) / n / 3
    c = 10 / 3 - area
    x = min((i / 100 for i in range(-1000, 1001)), key=lambda t: f(t, c))
    return hypot(x, f(x, c) - f(0, c))
