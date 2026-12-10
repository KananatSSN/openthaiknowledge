"""ข้อ 17 — the bisector splits AC as 5 : 7: AD = 3.75 and CD = 5.25; CE = AD = 3.75, so the ring is π(5.25² − 3.75²) = 13.5π.

The answer is the coefficient of π. ``check`` finds D with coordinates and the bisector's direction."""

from fractions import Fraction

PARAMS = {'ab': 5, 'bc': 7, 'ac': 9}
ANSWER = 13.5
VARIANTS = [{'ac': 10}, {'ab': 6}, {'ab': 4, 'bc': 8, 'ac': 9}]
TOL = 1e-9


def solve(ab=5, bc=7, ac=9):
    ad = Fraction(ac * ab, ab + bc)
    cd = ac - ad
    return float(cd * cd - ad * ad)


def check(ab=5, bc=7, ac=9):
    import math
    A = (0.0, 0.0)
    C = (float(ac), 0.0)
    bx = (ab * ab - bc * bc + ac * ac) / (2 * ac)
    B = (bx, math.sqrt(ab * ab - bx * bx))
    ua = ((A[0] - B[0]) / ab, (A[1] - B[1]) / ab)
    uc = ((C[0] - B[0]) / bc, (C[1] - B[1]) / bc)
    d = (ua[0] + uc[0], ua[1] + uc[1])
    t = -B[1] / d[1]
    D = (B[0] + t * d[0], 0.0)
    ad, cd = D[0], ac - D[0]
    return cd * cd - ad * ad
