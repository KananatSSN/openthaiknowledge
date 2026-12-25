"""ข้อ 38 — 2ˣ, 2ʸ, 2ᶻ are geometric: (3 + k)² = (1 + k)(7 + k) gives k = 1, so x, y, z = 1, 2, 3 and the sum is 6.

The steps 2 and 4 are p and q. ``check`` bisects for 2ˣ until x, y, z are evenly spaced."""
import math
from fractions import Fraction

PARAMS = {'p': 2, 'q': 4}
ANSWER = 6
VARIANTS = [{'q': 3}, {'p': 4, 'q': 12}, {'p': 3, 'q': 5}]


def solve(p, q):
    u = Fraction(p * p, q - p)
    return 3 * math.log2(u + p)


def check(p, q):
    logs = lambda u: (math.log2(u), math.log2(u + p), math.log2(u + p + q))
    bend = lambda u: logs(u)[0] + logs(u)[2] - 2 * logs(u)[1]
    lo, hi = 1e-6, 1e6
    assert bend(lo) < 0 < bend(hi)
    for _ in range(200):
        u = (lo + hi) / 2
        lo, hi = (u, hi) if bend(u) < 0 else (lo, u)
    return sum(logs(lo))
