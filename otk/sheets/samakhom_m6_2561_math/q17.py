"""ข้อ 17 — f is the distance from the origin; the square |x| + |y| = 1 comes as near as √2/2, and the circle ends at 1: [√2/2, 1].

``d`` is the 1 of |x| + |y| and ``r2`` the 1 of x² + y². The answer is the two ends. ``check`` looks along many directions."""
import math

PARAMS = {'d': 1, 'r2': 1}
ANSWER = (math.sqrt(2) / 2, 1)
VARIANTS = [{'r2': 4}, {'d': 3, 'r2': 7}, {'d': 2, 'r2': 9}]


def solve(d, r2):
    return d / math.sqrt(2), math.sqrt(r2)


def check(d, r2):
    ends = []
    for k in range(3600):
        t = math.radians(k / 10)
        near, far = d / (abs(math.cos(t)) + abs(math.sin(t))), math.sqrt(r2)
        if near <= far:
            ends += [near, far]
    return min(ends), max(ends)
