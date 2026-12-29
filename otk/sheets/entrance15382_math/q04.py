"""ข้อ 4 — the product is 10/(x(x + 2)) → 10/8.

``check`` takes values on both sides of 2."""
PARAMS = {'k': 10}
ANSWER = 1.25
TOL = 1e-6
VARIANTS = [{'k': 4}, {'k': -8}]


def solve(k=10):
    return k / 8


def check(k=10):
    return sum(k / (x * x - 4) * (1 - 2 / x) for x in (2 + 1e-5, 2 - 1e-5)) / 2
