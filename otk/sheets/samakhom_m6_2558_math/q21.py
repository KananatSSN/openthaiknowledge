"""ข้อ 21 — the equation holds when arcsin x + arcsin y is from −90° to 90°: two unit squares and two quarter circles, 2 + π/2.

``low`` = −1 is the smallest x and y. ``check`` tests the equation and finds the ends for each x by bisection."""
import math

PARAMS = {'low': -1}
ANSWER = 2 + math.pi / 2
TOL = 1e-3
VARIANTS = [{'low': 0}, {'low': -0.5}, {'low': -0.7}]


def solve(low):
    part = (1 - low) ** 2 - (1 - math.pi / 4)
    return part - (1 - math.pi / 4) if low == -1 else part


def check(low):
    def holds(x, y):
        v = x * math.sqrt(1 - y * y) + y * math.sqrt(1 - x * x)
        return abs(math.asin(x) + math.asin(y) - math.asin(max(-1.0, min(1.0, v)))) < 1e-6

    def end(x, far):                                      # the last y from 0 towards far
        if holds(x, far):
            return far
        a, b = 0.0, far
        for _ in range(40):
            m = (a + b) / 2
            a, b = (m, b) if holds(x, m) else (a, m)
        return a
    n = 4000
    step = (1 - low) / n
    return sum(step * (end(x, 1.0) - end(x, float(low))) for x in (low + step * (k + 0.5) for k in range(n)))
