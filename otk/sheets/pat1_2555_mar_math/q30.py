"""ข้อ 30 — the right side is A with rows moved in a cycle (sign +) and multiplied by −3, −1 and 2: 6 det A. det A³ = 8 gives det A = 2, and
det C = ¼, so det B = 12·4 = 48.

A³ = ``k``I, det(C⁻¹) = ``ci`` and the rows are taken ``m`` = (−3, −1, 2) times. ``check`` builds A and the matrix."""
import math

PARAMS = {'k': 2, 'ci': 4, 'm': (-3, -1, 2)}
ANSWER = 48
VARIANTS = [{'k': 3}, {'ci': -1}, {'m': (1, 2, 5)}]


def solve(k, ci, m):
    return math.prod(m) * k * ci


def check(k, ci, m):
    A = [[0, 1, 0], [0, 0, 1], [k, 0, 0]]                 # A³ = kI
    mul = lambda P, Q: [[sum(P[i][t] * Q[t][j] for t in range(3)) for j in range(3)] for i in range(3)]
    assert mul(mul(A, A), A) == [[k * (i == j) for j in range(3)] for i in range(3)]
    M = [[m[0] * v for v in A[2]], [m[1] * v for v in A[0]], [m[2] * v for v in A[1]]]
    det = sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3]) for i in range(3))
    return det * ci
