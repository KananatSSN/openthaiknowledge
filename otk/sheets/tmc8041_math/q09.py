"""ข้อ 9 — A rectangle: the distances of the roots are √27 = 3√3 and √18 = 3√2, so the area is 9√6.

``check`` finds the ends by bisection; c is the 6."""
from math import sqrt

PARAMS = {'c': 6}
ANSWER = 9 * 6 ** 0.5
VARIANTS = [{'c': 1 / 4}]


def solve(c=6):
    return sqrt(3 + 4 * c) * sqrt(18)


def check(c=6):
    def width(p, q):
        def f(x):
            return x * x - p * x - q
        ends = []
        for far in (-50.0, 50.0):
            lo, hi = p / 2, far
            for _ in range(200):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if f(x) <= 0 else (lo, x)
            ends.append(lo)
        return ends[1] - ends[0]
    return width(sqrt(3), c) * width(sqrt(2), 4)
