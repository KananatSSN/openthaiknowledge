"""ข้อ 13 — P = u + v/3, M = u/2 + v, N = u/5, Q = 0.35u + 0.5v, so PQ = −0.65u + v/6 and 3b − 5a = 0.5 + 3.25.

``check`` places the parallelogram on a grid."""
from fractions import Fraction

PARAMS = {'cp': Fraction(2, 3)}
ANSWER = 3.75
VARIANTS = [{'cp': Fraction(1, 2)}]


def solve(cp=Fraction(2, 3)):
    a = (Fraction(1, 2) + Fraction(1, 5)) / 2 - 1
    b = Fraction(1, 2) - (1 - cp)
    return float(3 * b - 5 * a)


def check(cp=Fraction(2, 3)):
    u, v = (30, 6), (12, 42)
    B, C, D = v, (u[0] + v[0], u[1] + v[1]), u
    M = [Fraction(B[i] + C[i], 2) for i in (0, 1)]
    P = [C[i] + cp * (D[i] - C[i]) for i in (0, 1)]
    N = [Fraction(D[i], 5) for i in (0, 1)]
    w = [(M[i] + N[i]) / 2 - P[i] for i in (0, 1)]
    det = u[0] * v[1] - u[1] * v[0]
    a, b = (w[0] * v[1] - w[1] * v[0]) / det, (u[0] * w[1] - u[1] * w[0]) / det
    return float(3 * b - 5 * a)
