"""ข้อ 57 — The solutions are 2 and −4; the limits are 1 and |−4|/|−8| = 1/2, so the sum is 1.5.

The printed key gives 1. ``check`` scans for the solutions and evaluates the quotient beside each."""
from math import sqrt

PARAMS = {'p': 4}
ANSWER = 1.5
VARIANTS = [{'p': 0}]
TOL = 1e-2


def solve(p=4):
    root = sqrt(p * p + 128)
    solutions = {round((-p + s * root) / 4, 9) for s in (1, -1)} | ({-16 / p} if p else set())
    # at a common zero x = −4 of f and g the factor |x + 4| cancels
    return sum(abs(x) / abs(x - 4) if x == -4 else 1 for x in solutions)


def check(p=4):
    def f(x):
        return abs(x * x + p * x)

    def g(x):
        return abs(x * x - 16)
    xs = [-20.0005 + k / 1000 for k in range(40001)]
    gap = [abs(f(x) - g(x)) for x in xs]
    total = 0
    for i in range(1, 40000):
        if gap[i] <= gap[i - 1] and gap[i] < gap[i + 1] and gap[i] < 0.02:
            total += f(xs[i]) / g(xs[i])
    return total
