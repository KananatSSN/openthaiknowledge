"""ข้อ 19 — with B = (0, 0), C = (14, 0), A = (5, 12): D = (5, 0), M = (7, 0); the power of B gives BE · BA = BD · BM = 35, so BE = 35/13 and
AE = 13 − 35/13 = 134/13.

The answer is AE. ``check`` finds the circle through A, D, M and intersects it with line AB."""

from fractions import Fraction

PARAMS = {'sides': (13, 14, 15)}
ANSWER = 10.307692307692308
VARIANTS = [{'sides': (13, 14, 12)}, {'sides': (10, 12, 11)}, {'sides': (7, 9, 8)}]
TOL = 1e-9


def solve(sides=(13, 14, 15)):
    c, a, b = sides                        # AB, BC, CA
    bd = Fraction(c * c - b * b + a * a, 2 * a)
    bm = Fraction(a, 2)
    v = c - bd * bm / c
    return int(v) if v.denominator == 1 else float(v)


def check(sides=(13, 14, 15)):
    import math
    import numpy as np
    c, a, b = sides
    ax = (c * c - b * b + a * a) / (2 * a)
    A = np.array([ax, math.sqrt(c * c - ax * ax)])
    D, M = np.array([ax, 0.0]), np.array([a / 2, 0.0])
    # circle x^2 + y^2 + E x + F y + G = 0 through A, D, M
    rows = [[p[0], p[1], 1.0] for p in (A, D, M)]
    rhs = [-(p[0] ** 2 + p[1] ** 2) for p in (A, D, M)]
    E, Fc, G = np.linalg.solve(np.array(rows), np.array(rhs))
    # points t·A on line BA (B at origin): t^2|A|^2 + t(E Ax + F Ay) + G = 0; one root is t = 1
    aa = A @ A
    t2 = G / aa                             # product of roots
    v = float(c * (1 - t2))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
