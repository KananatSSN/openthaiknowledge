"""ข้อ 27 — with t = √(3x + 1): (t + 1) + (t + 3) = 14, t = 5, x = 8. With w = √(x² − 3x + 5): 2w² + 2w + 1 = 25, w = 3, x² − 3x − 4 = 0, x = 4 or
−1. The sum is 11.

``p`` and ``q`` are the 14 and 25. ``check`` solves the printed equations by bisection."""
import math
from fractions import Fraction

PARAMS = {'p': 14, 'q': 25}
ANSWER = 11
TOL = 1e-6
VARIANTS = [{'p': 8}, {'q': 41}, {'p': 12, 'q': 61}]


def solve(p, q):
    t = Fraction(p - 4, 2)
    # the two roots of B add to 3 (when w² is over the least value 11/4)
    w = (-1 + math.sqrt(1 + 2 * (q - 1))) / 2
    assert w * w > 11 / 4
    x = (t * t - 1) / 3
    twice = abs(x * x - 3 * x + 5 - w * w) < 1e-9
    return 3 if twice else x + 3


def check(p, q):
    def root(f, lo, hi):
        assert f(lo) * f(hi) < 0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(m) * f(lo) > 0 else (lo, m)
        return lo
    r = lambda x: math.sqrt(max(0, 3 * x + 1))
    A = root(lambda x: math.sqrt(3 * x + 2 + 2 * r(x)) + math.sqrt(3 * x + 10 + 6 * r(x)) - p, -1 / 3, 1000)
    g = lambda x: 2 * x * x - 6 * x + 11 + 2 * math.sqrt(x * x - 3 * x + 5) - q
    B = [root(g, 1.5, 100), root(g, -100, 1.5)]
    return sum([A] + [x for x in B if abs(x - A) > 1e-6])
