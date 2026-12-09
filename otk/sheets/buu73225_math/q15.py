"""ข้อ 15 — y ln x + tanh(2y) = c (c = 10): implicitly y′ln x + y/x + 2sech²(2y)y′ = 0, y′ = −y/(x(ln x + 2sech²(2y))).

Evaluated on the curve at x = e (y solves y + tanh 2y = c by bisection). ``check`` finds the curve's y at e ± h and
differences.
"""

import math

PARAMS = {"c": 10.0}
VARIANTS = [{"c": 2.0}, {"c": 5.0}, {"c": 0.5}]
TOL = 1e-6


def _y(c, x):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mid * math.log(x) + math.tanh(2 * mid) < c else (lo, mid)
    return (lo + hi) / 2


def solve(c=10.0):
    x = math.e
    y = _y(c, x)
    return -y / (x * (math.log(x) + 2 / math.cosh(2 * y) ** 2))


def check(c=10.0):
    h = 1e-4
    d1 = (_y(c, math.e + h) - _y(c, math.e - h)) / (2 * h)
    d2 = (_y(c, math.e + h / 2) - _y(c, math.e - h / 2)) / h
    return (4 * d2 - d1) / 3


ANSWER = solve()
