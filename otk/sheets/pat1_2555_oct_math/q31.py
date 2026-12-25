"""ข้อ 31 — C is as far from A as from B, so it is on 3x + 7y = 0; with x + y = −4 this gives C = (−7, 3). The area is ½|3·5 − 7·(−2)| = 14.5.

``A`` and ``B`` are the points. ``check`` moves C along the line until the distances agree."""
import math
from fractions import Fraction

PARAMS = {'A': (-5, -2), 'B': (-2, 5)}
ANSWER = Fraction(29, 2)
TOL = 1e-6
VARIANTS = [{'A': (0, 0)}, {'B': (3, 1)}, {'A': (1, 2), 'B': (4, -3)}]


def solve(A, B):
    # 2(B − A)·C = |B|² − |A|² with C = (h, −4 − h)
    p, q = 2 * (B[0] - A[0]), 2 * (B[1] - A[1])
    h = Fraction(B[0] ** 2 + B[1] ** 2 - A[0] ** 2 - A[1] ** 2 + 4 * q, p - q)
    k = -4 - h
    return abs((B[0] - A[0]) * (k - A[1]) - (B[1] - A[1]) * (h - A[0])) / 2


def check(A, B):
    gap = lambda h: math.dist((h, -4 - h), A) - math.dist((h, -4 - h), B)
    lo, hi = -500.0, 500.0
    assert gap(lo) * gap(hi) < 0
    for _ in range(200):
        h = (lo + hi) / 2
        lo, hi = (h, hi) if gap(h) * gap(lo) > 0 else (lo, h)
    M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)            # half the base times the height CM
    return math.dist(A, B) * math.dist((h, -4 - h), M) / 2
