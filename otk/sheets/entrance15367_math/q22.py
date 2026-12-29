"""ข้อ 22 — adj(Aᵗ)/det A is the inverse of Aᵗ, so the value is 4³/det A = 64/(−4).

``check`` works the adjugate out entry by entry."""
from fractions import Fraction as F

PARAMS = {'k': 4, 'off': 2}
ANSWER = -16
VARIANTS = [{'k': 2}, {'off': 3}]


def _det(M):
    return sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3]) for i in range(3))


def solve(k=4, off=2):
    # det of diag(1, 2, 4) with one value everywhere else
    d = 1 * 2 * 4 + 2 * off ** 3 - off * off * (1 + 2 + 4)
    return F(k ** 3, d)


def check(k=4, off=2):
    A = [[2 ** i if i == j else off for j in range(3)] for i in range(3)]
    T = [list(r) for r in zip(*A)]
    adj = [[T[(j + 1) % 3][(i + 1) % 3] * T[(j + 2) % 3][(i + 2) % 3]
            - T[(j + 1) % 3][(i + 2) % 3] * T[(j + 2) % 3][(i + 1) % 3] for j in range(3)] for i in range(3)]
    d = _det(A)
    return _det([[F(k * v, d) for v in r] for r in adj])
