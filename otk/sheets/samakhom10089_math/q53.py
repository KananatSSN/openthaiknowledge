"""ข้อ 53 — The two bases are reciprocal, so the roots come in pairs ±x (here ±2): the sum is 0.

``check`` finds the roots by bisection; w is the factor of the second term, which moves the middle."""
from math import log, sqrt

PARAMS = {'w': 1}
ANSWER = 0
VARIANTS = [{'w': 4}]


def solve(w=1):
    # y² − 20y + w = 0 with y = bˣ: the product of the roots is w
    return log(w) / log(sqrt(10 + sqrt(99)))


def check(w=1):
    def f(x):
        return sqrt(10 + sqrt(99)) ** x + w * sqrt(10 - sqrt(99)) ** x - 20
    roots, xs = [], [k / 10 + 0.013 for k in range(-60, 60)]
    for lo, hi in zip(xs, xs[1:]):
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(80):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if (f(x) < 0) == up else (lo, x)
            roots.append(lo)
    assert len(roots) == 2
    return round(sum(roots), 9)
