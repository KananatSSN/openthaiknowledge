"""ข้อ 6 — the triangles share the height from C, so AD : DB = 3 : 1 and D = (3/2, 1/2): 3x − 5y = 2.

The answer is 3x − 5y. ``check`` searches D along AB in small steps with the shoelace formula."""

from fractions import Fraction

PARAMS = {'A': (0, 2), 'B': (2, 0), 'C': (3, 5), 'k': 3}
ANSWER = 2
VARIANTS = [{'k': 1}, {'C': (7, 1)}, {'A': (0, 4), 'k': 7}]


def solve(A=(0, 2), B=(2, 0), C=(3, 5), k=3):
    t = Fraction(k, k + 1)
    x, y = A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1])
    v = 3 * x - 5 * y
    return int(v) if v.denominator == 1 else float(v)


def check(A=(0, 2), B=(2, 0), C=(3, 5), k=3):
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    for i in range(1, 1000):
        t = Fraction(i, 1000)
        D = (A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1]))
        if area(A, C, D) == k * area(B, C, D):
            v = 3 * D[0] - 5 * D[1]
            return int(v) if v.denominator == 1 else float(v)
    return None
