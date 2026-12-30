"""ข้อ 112 — (y² + 1)² + (x − 1)² = 4 with y first: D = [−1, 1], R = [1 − √3, 1 + √3], so R − D = (1, 1 + √3].

``check`` finds the ends by bisection; c is the constant 2 and the answer holds the ends of the interval."""
from math import sqrt

PARAMS = {'c': 2}
ANSWER = (1, 1 + 3 ** 0.5)
VARIANTS = [{'c': 0}]


def solve(c=2):
    return sqrt(sqrt(c + 2) - 1), 1 + sqrt(c + 1)


def check(c=2):
    def left(y, x):
        return y ** 4 + x * x + 2 * y * y - 2 * x - c

    def edge(f, lo, hi):
        for _ in range(200):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if f(t) <= 0 else (lo, t)
        return lo
    # least over x at x = 1, least over y at y = 0
    d, top, bottom = edge(lambda y: left(y, 1), 0, 9), edge(lambda x: left(0, x), 1, 9), edge(lambda x: left(0, x), 1, -9)
    assert -d <= bottom <= d < top
    return d, top
