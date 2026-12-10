"""ข้อ 19 — BD = (169 + 196 − 225)/28 = 5 and BM = 7, so BE·BA = 35, BE = 35/13 and AE = 134/13.

The answer is AE for sides AB, BC, CA. ``check`` fits the circle through A, D, M and meets line AB."""

from fractions import Fraction

PARAMS = {'ab': 13, 'bc': 14, 'ca': 15}
ANSWER = 10.307692307692308
VARIANTS = [{'ab': 15, 'ca': 13}, {'ab': 10, 'bc': 12, 'ca': 11}, {'ab': 20, 'bc': 21, 'ca': 13}]
TOL = 1e-9


def solve(ab=13, bc=14, ca=15):
    bd = Fraction(ab * ab + bc * bc - ca * ca, 2 * bc)
    v = ab - bd * Fraction(bc, 2) / ab
    return int(v) if v.denominator == 1 else float(v)


def check(ab=13, bc=14, ca=15):
    import math
    import numpy as np
    bd = (ab * ab + bc * bc - ca * ca) / (2 * bc)
    A = np.array([bd, math.sqrt(ab * ab - bd * bd)])
    D, M = np.array([bd, 0.0]), np.array([bc / 2, 0.0])
    Mx = np.array([2 * (D - A), 2 * (M - A)])
    Oc = np.linalg.solve(Mx, np.array([D @ D - A @ A, M @ M - A @ A]))
    u = A / np.linalg.norm(A)               # line from B = origin through A
    # |t u - O|^2 = |A - O|^2 ; one root is t = |A|
    tsum = 2 * (u @ Oc)
    tE = tsum - np.linalg.norm(A)
    v = float(np.linalg.norm(A) - tE)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
