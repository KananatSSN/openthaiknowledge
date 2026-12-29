"""ข้อ 23 — 2t³ − t² − 2t + 1 = (2t − 1)(t − 1)(t + 1), so x = 2, 4, 1/4.

``check`` tests eighths in the equation."""
from math import log

PARAMS = {'k': 2}
ANSWER = 6.25
VARIANTS = [{'k': 1}]


def solve(k=2):
    # k t³ − t² − k t + 1 = (kt − 1)(t² − 1)
    return sum({4 ** (1 / k), 4, 0.25})


def check(k=2):
    def f(x):
        t = log(x) / log(4)
        return k * t ** 3 - t * t + k / 2 * log(1 / x ** 2) / log(4) + 1
    return sum(i / 8 for i in range(1, 400) if abs(f(i / 8)) < 1e-9)
