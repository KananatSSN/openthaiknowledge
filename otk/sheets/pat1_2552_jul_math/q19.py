"""ข้อ 19 — x⁵ = 5x gives x = ⁴√5 ≈ 1.495, in [1, 2).

5 is ``k``. ``check`` uses bisection on the logarithms."""
import math

PARAMS = {'k': 5}
ANSWER = 5 ** 0.25
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 10}]


def solve(k):
    return k ** (1 / (k - 1))


def check(k):
    g = lambda x: k * x * math.log(x) - x * math.log(k * x)
    lo, hi = 1.0, 50.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) < 0 else (lo, x)
    return lo
