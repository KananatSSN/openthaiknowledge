"""ข้อ 2.4 — each median halves the previous triangle: ACD is 1/2, ADE 1/4, …, so the 10th is 1/2¹⁰ = 1/1024 of ABC.

The answer is the fraction. ``check`` builds the points and uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'k': 10}
ANSWER = 1 / 1024
VARIANTS = [{'k': 4}, {'k': 7}, {'k': 12}]
TOL = 1e-15


def solve(k=10):
    return 1 / 2 ** k


def check(k=10):
    area = lambda P, Q, R: abs(P[0] * (Q[1] - R[1]) + Q[0] * (R[1] - P[1]) + R[0] * (P[1] - Q[1])) / 2
    A, B, C = (Fraction(0), Fraction(0)), (Fraction(8), Fraction(0)), (Fraction(3), Fraction(5))
    total = area(A, B, C)
    P, Q = B, C                                 # current triangle A, P, Q; the median from Q halves AP
    for _ in range(k):
        M = ((A[0] + P[0]) / 2, (A[1] + P[1]) / 2)
        P, Q = Q, M
    return float(area(A, P, Q) / total)
