"""ข้อ 26 — the focus is 3/√2 from x = y, so the latus rectum is 3√2 long and 3/√2 from C, which lies on the directrix: 9/2.

``F`` is the focus and ``c`` the 2554. ``check`` finds the ends on the parabola and uses the shoelace formula."""
import math
from fractions import Fraction

PARAMS = {'F': (1, -2), 'c': 2554}
ANSWER = Fraction(9, 2)
TOL = 1e-6
VARIANTS = [{'F': (3, 1)}, {'F': (0, 4)}, {'F': (-2, 5), 'c': 0}]


def solve(F, c):
    return Fraction((F[0] - F[1]) ** 2, 2)


def check(F, c):
    def end(s):                                           # along the line through F parallel to the directrix
        lo, hi = 0.0, 100.0
        for _ in range(200):
            t = (lo + hi) / 2
            P = (F[0] + s * t, F[1] + s * t)
            lo, hi = (t, hi) if math.dist(P, F) < abs(P[0] - P[1]) / math.sqrt(2) else (lo, t)
        return F[0] + s * lo, F[1] + s * lo
    A, B = end(1), end(-1)
    return abs((A[0] - c) * (B[1] - c) - (A[1] - c) * (B[0] - c)) / 2
