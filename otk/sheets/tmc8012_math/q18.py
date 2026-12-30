"""ข้อ 18 — A = [[−1, 3], [3, 0]] with determinant −9, so A⁻¹ = (1/9)[[0, 3], [3, 1]]. The answer lists the entries of 9A⁻¹.

``check`` solves for the columns of the inverse; k is the 2 in i² − 2j."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = (0, 3, 3, 1)
VARIANTS = [{'k': 1}]


def solve(k=2):
    a, d = 1 - k, 4 - 2 * k
    det = a * d - 9
    return tuple(float(Fraction(9 * v, det)) + 0.0 for v in (d, -3, -3, a))


def check(k=2):
    A = [[i + j if i != j else i * i - k * j for j in (1, 2)] for i in (1, 2)]
    M = [[Fraction(v) for v in row] + [Fraction(i == j) for j in range(2)] for i, row in enumerate(A)]
    if M[0][0] == 0:
        M.reverse()
    M[0] = [v / M[0][0] for v in M[0]]
    M[1] = [v - M[1][0] * w for v, w in zip(M[1], M[0])]
    M[1] = [v / M[1][1] for v in M[1]]
    M[0] = [v - M[0][1] * w for v, w in zip(M[0], M[1])]
    return tuple(float(9 * v) for row in M for v in row[2:])
