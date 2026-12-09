"""ข้อ 23 — the shortest distance from (−1, 0) to x + y − 5 = 0: |−1 + 0 − 5|/√2 = 3√2.

The answer is the distance. ``check`` minimizes the distance to (t, 5 − t) by ternary search.
"""

import math

PARAMS = {"p": (-1.0, 0.0)}
ANSWER = 3 * math.sqrt(2)
VARIANTS = [{"p": (0.0, 0.0)}, {"p": (2.0, 3.0)}, {"p": (10.0, -4.0)}]
TOL = 1e-8


def solve(p=(-1.0, 0.0)):
    return abs(p[0] + p[1] - 5) / math.sqrt(2)


def check(p=(-1.0, 0.0)):
    def dist(t):
        return math.dist(p, (t, 5 - t))

    lo, hi = -1000.0, 1000.0
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if dist(a) > dist(b) else (lo, b)
    return dist((lo + hi) / 2)
