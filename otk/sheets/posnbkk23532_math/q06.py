"""ข้อ 6 — AC = BC and AB = 16 put D at the midpoint; area 48 gives CD = 6, so BC = 10 and AE = 2·48/10 = 48/5.

The answer is AE for base c and area K. ``check`` builds the triangle."""

from fractions import Fraction

PARAMS = {'c': 16, 'K': 48}
ANSWER = 9.6
VARIANTS = [{'K': 60}, {'c': 12}, {'c': 10, 'K': 60}]
TOL = 1e-9


def solve(c=16, K=48):
    h = Fraction(2 * K, c)
    side2 = (Fraction(c, 2)) ** 2 + h * h
    import math
    v = 2 * K / math.sqrt(side2)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(c=16, K=48):
    import math
    A, B = (0.0, 0.0), (float(c), 0.0)
    C = (c / 2, 2 * K / c)
    # foot of the perpendicular from A to BC
    d = (C[0] - B[0], C[1] - B[1])
    t = ((A[0] - B[0]) * d[0] + (A[1] - B[1]) * d[1]) / (d[0] ** 2 + d[1] ** 2)
    E = (B[0] + t * d[0], B[1] + t * d[1])
    return math.dist(A, E)
