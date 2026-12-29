"""ข้อ 41 — 2t² + 3t − 2 = 0 for t = log₃ x: x = √3 or 1/9, 1.84 together.

``check`` finds the roots by sign changes over log₃ x."""
from math import log

PARAMS = {'k': 3}
ANSWER = 2                                      # the nearest whole number
VARIANTS = [{'k': -3}, {'k': 0}]


def solve(k=3):
    r = (k * k + 16) ** 0.5
    return round(3 ** ((-k + r) / 4) + 3 ** ((-k - r) / 4))


def check(k=3):
    def f(x):
        return 2 * log(x) / log(3) - 2 * log(9) / log(x * x) + k
    total = 0
    for a, b in ((1e-6, 1 - 1e-9), (1 + 1e-9, 1e4)):
        for _ in range(300):
            m = (a * b) ** 0.5
            a, b = (m, b) if f(m) < 0 else (a, m)
        total += a
    return round(total)
