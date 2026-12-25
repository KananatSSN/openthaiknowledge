"""ข้อ 8 — (x − 5)²/16 − (y − 2)²/9 = 1, c = 5 is the diameter, and the area is 25π/4.

The 17 is ``k``. ``check`` finds c from the difference of the distances to the foci."""
import math

PARAMS = {'k': 17}
ANSWER = 25 * math.pi / 4
TOL = 1e-6
VARIANTS = [{'k': 125}, {'k': -100}, {'k': 160}]


def solve(k):
    n = 161 - k                                           # 9(x − 5)² − 16(y − 2)² = n
    return math.pi * n * (1 / 9 + 1 / 16) / 4


def check(k):
    n = 161 - k
    a = math.sqrt(n) / 3
    P = (2 * a, math.sqrt((36 * a * a - n) / 16))         # a point of the curve, from the centre
    lo, hi = a, 1000.0
    for _ in range(200):
        c = (lo + hi) / 2
        gap = math.dist(P, (-c, 0)) - math.dist(P, (c, 0))
        lo, hi = (c, hi) if gap < 2 * a else (lo, c)
    return math.pi * (lo / 2) ** 2
