"""ข้อ 17 — PD = 4·12/8 = 6; with P at the origin the centre is (4, −1), so r² = 8² + 1² = 65 and the area is 65π.

The answer is the coefficient a for AP, BP, CP. ``check`` fits a circle through A, B, C and tests D."""

from fractions import Fraction

PARAMS = {'ap': 4, 'bp': 12, 'cp': 8}
ANSWER = 65
VARIANTS = [{'cp': 6}, {'ap': 3}, {'ap': 2, 'bp': 18, 'cp': 4}]
TOL = 1e-9


def solve(ap=4, bp=12, cp=8):
    pd = Fraction(ap * bp, cp)
    v = (Fraction(ap + bp, 2)) ** 2 + ((cp - pd) / 2) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(ap=4, bp=12, cp=8):
    import numpy as np
    A, B, C = (-ap, 0.0), (bp, 0.0), (0.0, -cp)
    M = np.array([[2 * (B[0] - A[0]), 2 * (B[1] - A[1])], [2 * (C[0] - A[0]), 2 * (C[1] - A[1])]])
    rhs = np.array([B[0] ** 2 + B[1] ** 2 - A[0] ** 2 - A[1] ** 2, C[0] ** 2 + C[1] ** 2 - A[0] ** 2 - A[1] ** 2])
    Oc = np.linalg.solve(M, rhs)
    r2 = float((Oc[0] - A[0]) ** 2 + (Oc[1] - A[1]) ** 2)
    D = (0.0, ap * bp / cp)
    assert abs((Oc[0] - D[0]) ** 2 + (Oc[1] - D[1]) ** 2 - r2) < 1e-9
    v = r2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
