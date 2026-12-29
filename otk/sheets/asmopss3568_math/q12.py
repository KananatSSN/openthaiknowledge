"""ข้อ 12 — The limit is 2f′(1) = 2(2 + ½).

``check`` evaluates the quotient for a small h."""
from math import sqrt

PARAMS = {'x': 1}
ANSWER = 5
VARIANTS = [{'x': 4}]
TOL = 1e-6


def solve(x=1):
    return 2 * (2 * x + 1 / (2 * sqrt(x)))


def check(x=1):
    def f(t):
        return t * t + sqrt(t)
    h = 1e-5
    return (f(x + h) - f(x - h)) / h
