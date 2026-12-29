"""ข้อ 25 — Aᵗ + B = [[6, 2], [9, 4]] has determinant 6, so 9/6.

``check`` finds the inverse by solving for its columns."""
from fractions import Fraction as F

PARAMS = {'A': (1, 6, 5, -5), 'B': (5, -3, 3, 9), 'k': 3}
ANSWER = 1.5
VARIANTS = [{'k': 2}, {'B': (5, -3, 3, 11)}]


def solve(A=(1, 6, 5, -5), B=(5, -3, 3, 9), k=3):
    M = (A[0] + B[0], A[2] + B[1], A[1] + B[2], A[3] + B[3])
    return F(k * k, M[0] * M[3] - M[1] * M[2])


def check(A=(1, 6, 5, -5), B=(5, -3, 3, 9), k=3):
    rows = [[A[0] + B[0], A[2] + B[1], 1, 0], [A[1] + B[2], A[3] + B[3], 0, 1]]
    rows[0] = [F(v, rows[0][0]) for v in rows[0]]
    rows[1] = [v - rows[1][0] * u for u, v in zip(rows[0], rows[1])]
    rows[1] = [v / rows[1][1] for v in rows[1]]
    rows[0] = [u - rows[0][1] * v for u, v in zip(rows[0], rows[1])]
    p, q, r, s = (k * v for v in (rows[0][2], rows[0][3], rows[1][2], rows[1][3]))
    return p * s - q * r
