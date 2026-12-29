"""ข้อ 6 — The top is (x − √3)/√x = 1/√x, so the quotient is x^(−3/2).

``check`` finds the exponent with logarithms."""
from math import log, sqrt

PARAMS = {'k': 3}                               # x = 1 + √k
ANSWER = 5
VARIANTS = [{'k': 0}]                           # x = 1: every power is 1
POWERS = (1, 1 / 2, -1 / 2, -1, -3 / 2)


def solve(k=3):
    return POWERS.index(-1 - 1 / 2) + 1 if k else 0


def check(k=3):
    x = 1 + sqrt(k)
    v = (x ** 0.5 - sqrt(k) * x ** -0.5) / x
    if x == 1:
        return 0
    e = log(v) / log(x)
    return next(i for i, p in enumerate(POWERS, 1) if abs(p - e) < 1e-9)
