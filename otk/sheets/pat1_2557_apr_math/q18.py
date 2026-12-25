"""ข้อ 18 — (x − 1)/(x + √x) = 1 − 1/√x, so the integral is (√b − 1)² = 4: b = 9 and 1 + 9 + 81 = 91.

The integral is ``area``. ``check`` integrates the printed function by Simpson's rule and finds b by bisection."""
import math

PARAMS = {'area': 4}
ANSWER = 91
TOL = 1e-4
VARIANTS = [{'area': 1}, {'area': 9}, {'area': 2}]


def solve(area):
    b = (1 + math.sqrt(area)) ** 2
    return 1 + b + b * b


def check(area):
    f = lambda x: (x - 1) / (x + math.sqrt(x))

    def integral(b, n=200):
        h = (b - 1) / n
        return h / 3 * sum((1 if j in (0, n) else 4 if j % 2 else 2) * f(1 + j * h) for j in range(n + 1))
    lo, hi = 1.0, 100.0
    for _ in range(60):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if integral(b) < area else (lo, b)
    return 1 + lo + lo * lo
