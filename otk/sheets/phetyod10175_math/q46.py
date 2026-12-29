"""ข้อ 46 — A and Aᵗ have the same sum of members, so 9S − 8S = S = 9.

``check`` finds A itself from A = (9M + 8Mᵗ)/(81 − 64)."""
from fractions import Fraction

PARAMS = {'p': 9, 'q': 8}
ANSWER = 9
VARIANTS = [{'p': 5, 'q': 3}]
M = ((1, 2, 3, 2, 1), (1, -1, 1, -1, 1), (0, -1, -1, 1, 0), (2, 1, 1, -3, 1), (1, -4, 1, 1, -1))


def solve(p=9, q=8):
    return sum(map(sum, M)) / (p - q)


def check(p=9, q=8):
    n = range(5)
    A = [[Fraction(p * M[i][j] + q * M[j][i], p * p - q * q) for j in n] for i in n]
    assert all(p * A[i][j] - q * A[j][i] == M[i][j] for i in n for j in n)
    return sum(map(sum, A))
