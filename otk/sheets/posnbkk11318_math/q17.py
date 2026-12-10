"""ข้อ 17 — DP = AP·BP/CP = 6, and for perpendicular chords R² = (AP² + BP² + CP² + DP²)/4 = 260/4 = 65.

The answer is a = R². ``check`` places P at the origin and finds the circle through A, B, C."""

from fractions import Fraction

PARAMS = {'ap': 4, 'bp': 12, 'cp': 8}
ANSWER = 65
VARIANTS = [{'cp': 6}, {'ap': 3, 'bp': 16}, {'ap': 2, 'bp': 18, 'cp': 4}]
TOL = 1e-9


def solve(ap=4, bp=12, cp=8):
    dp = Fraction(ap * bp, cp)
    v = (ap ** 2 + bp ** 2 + cp ** 2 + dp ** 2) / 4
    return int(v) if v.denominator == 1 else float(v)


def check(ap=4, bp=12, cp=8):
    import numpy as np
    A, B, C = (-ap, 0.0), (bp, 0.0), (0.0, cp)
    M = np.array([[2 * (B[0] - A[0]), 2 * (B[1] - A[1])], [2 * (C[0] - A[0]), 2 * (C[1] - A[1])]], float)
    r = np.array([B[0] ** 2 + B[1] ** 2 - A[0] ** 2 - A[1] ** 2, C[0] ** 2 + C[1] ** 2 - A[0] ** 2 - A[1] ** 2], float)
    ox, oy = np.linalg.solve(M, r)
    v = float((ox - A[0]) ** 2 + (oy - A[1]) ** 2)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
