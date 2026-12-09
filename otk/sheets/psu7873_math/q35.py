"""ข้อ 35 — E is the foot of the perpendicular from C to AD: AD² = 20 (median), AC·AD = (AB·AC + AC²)/2 = 38, so
EC² = 81 − 38²/20 = 44/5.

The answer is EC². ``solve`` uses dot products exactly; ``check`` uses coordinates."""

from fractions import Fraction

PARAMS = {'ab': 3, 'bc': 10, 'ac': 9}
ANSWER = 44 / 5
VARIANTS = [{'ab': 5}, {'bc': 8}, {'ab': 6, 'bc': 7, 'ac': 8}]
TOL = 1e-9


def solve(ab=3, bc=10, ac=9):
    abac = Fraction(ab * ab + ac * ac - bc * bc, 2)
    ad2 = Fraction(2 * ab * ab + 2 * ac * ac - bc * bc, 4)
    acad = (abac + ac * ac) / 2
    return float(ac * ac - acad * acad / ad2)


def check(ab=3, bc=10, ac=9):
    import math
    C = (float(bc), 0.0)
    x = (ab * ab - ac * ac + bc * bc) / (2 * bc)
    A = (x, math.sqrt(ab * ab - x * x))
    D = (bc / 2, 0.0)
    u = (D[0] - A[0], D[1] - A[1])
    L = math.hypot(*u)
    u = (u[0] / L, u[1] / L)
    t = (C[0] - A[0]) * u[0] + (C[1] - A[1]) * u[1]
    E = (A[0] + t * u[0], A[1] + t * u[1])
    return math.dist(E, C) ** 2
