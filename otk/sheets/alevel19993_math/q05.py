"""ข้อ 5 — With u = 2ˣ, 3u − 5 = (1 − u)² gives u = 2 or 3, but then 1 − u < 0: no solution.

The equation is √(3(2ˣ − 2) + c) = d − 2ˣ. ``check`` looks for sign changes in u > 0."""
import math

PARAMS = {'c': 1, 'd': 1}
ANSWER = 0
VARIANTS = [{'d': 5}, {'c': 10, 'd': 4}, {'c': 7, 'd': 3}]


def solve(c=1, d=1):
    p, q = 2 * d + 3, d * d + 6 - c              # u² − pu + q = 0
    disc = p * p - 4 * q
    roots = {(p + s * math.sqrt(disc)) / 2 for s in (1, -1)} if disc >= 0 else set()
    return sum(0 < u <= d for u in roots)


def check(c=1, d=1):
    start = max(0.0, (6 - c) / 3)

    def gap(u):
        return math.sqrt(max(0.0, 3 * (u - 2) + c)) + u - d   # increasing in u
    return int(gap(start + 1e-9) < 0 < gap(1000)) if start > 0 else int(gap(1e-12) < 0)
