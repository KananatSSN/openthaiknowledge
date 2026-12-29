"""ข้อ 5 — A⁻¹ = [[4, 2], [3, 2]], and adding Bᵗ gives [[5, 1], [5, 3]] with determinant 10; 25 times that.

``check`` finds A⁻¹ column by column."""
from fractions import Fraction as F

PARAMS = {'A': (F(1), F(-1), F(-3, 2), F(2)), 'B': (1, 2, -1, 1), 'k': 5}
ANSWER = 250
VARIANTS = [{'k': 2}, {'B': (1, 0, 2, 1)}]


def solve(A=(F(1), F(-1), F(-3, 2), F(2)), B=(1, 2, -1, 1), k=5):
    d = A[0] * A[3] - A[1] * A[2]
    M = (A[3] / d + B[0], -A[1] / d + B[2], -A[2] / d + B[1], A[0] / d + B[3])
    return k * k * (M[0] * M[3] - M[1] * M[2])


def check(A=(F(1), F(-1), F(-3, 2), F(2)), B=(1, 2, -1, 1), k=5):
    span = range(-10, 11)
    cols = [next((x, y) for x in span for y in span if A[0] * x + A[1] * y == e and A[2] * x + A[3] * y == 1 - e)
            for e in (1, 0)]
    M = [[k * (cols[j][i] + (B[0], B[1], B[2], B[3])[2 * j + i]) for j in range(2)] for i in range(2)]
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]
