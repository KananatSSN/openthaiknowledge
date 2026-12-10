"""ข้อ 4 — x − 1 = y − 1 = z − 1 and x − 2 = y − 3 = z − 4 are parallel (direction (1, 1, 1)); the distance is
|w × d|/|d| with w = (1, 2, 3): |(−1, 2, −1)|/√3 = √2.

The answer is √2. ``check`` minimizes the distance from (2, 3, 4) to points of the first line by ternary search.
"""

import math

PARAMS = {"q": (2.0, 3.0, 4.0)}
ANSWER = math.sqrt(2)
VARIANTS = [{"q": (0.0, 0.0, 0.0)}, {"q": (1.0, 5.0, -2.0)}, {"q": (3.0, 3.0, 3.0)}]
TOL = 1e-9


def solve(q=(2.0, 3.0, 4.0)):
    w = [c - 1 for c in q]
    cross = (w[1] - w[2], w[2] - w[0], w[0] - w[1])
    return math.hypot(*cross) / math.sqrt(3)


def check(q=(2.0, 3.0, 4.0)):
    def dist(t):
        return math.dist((1 + t, 1 + t, 1 + t), q)

    lo, hi = -100.0, 100.0
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if dist(a) > dist(b) else (lo, b)
    return dist((lo + hi) / 2)
