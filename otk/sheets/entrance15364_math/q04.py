"""ข้อ 4 — c² − 5c + 6 = 0 gives c = 2; det B = (1 − c)²(1 + 2c) = 5, and halving a 3 × 3 matrix divides by 8.

``check`` tries c and expands the determinant."""
from fractions import Fraction as F
from itertools import permutations

PARAMS = {'A': (4, -2, 1, 1), 'k': F(1, 2)}
ANSWER = 0.625
VARIANTS = [{'k': F(1, 3)}, {'A': (5, -2, 1, 2)}]


def solve(A=(4, -2, 1, 1), k=F(1, 2)):
    t, d = A[0] + A[3], A[0] * A[3] - A[1] * A[2]
    c = F(t - round((t * t - 4 * d) ** 0.5), 2)
    return k ** 3 * (1 - c) ** 2 * (1 + 2 * c)


def check(A=(4, -2, 1, 1), k=F(1, 2)):
    c = next(c for c in range(-50, 51) if (A[0] - c) * (A[3] - c) == A[1] * A[2])
    M = [[k * (1 if i == j else c) for j in range(3)] for i in range(3)]
    total = 0
    for p in permutations(range(3)):
        sign = (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
        total += sign * M[0][p[0]] * M[1][p[1]] * M[2][p[2]]
    return total
