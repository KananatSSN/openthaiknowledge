"""ข้อ 18 — B = −4A⁻¹(Aᵗ)⁻¹ = [[−5, −11], [−11, −25]].

``check`` solves four equations for the entries of B; k is the number −4. The answer lists the entries."""
from fractions import Fraction

PARAMS = {'k': -4}
ANSWER = (-5, -11, -11, -25)
VARIANTS = [{'k': 4}]


def solve(k=-4):
    # A⁻¹ = −½[[2, −1], [4, −3]]
    rows = ((2, -1), (4, -3))
    return tuple(k * (r[0] * s[0] + r[1] * s[1]) / 4 for r in rows for s in rows)


def check(k=-4):
    A = [[-3, 1], [-4, 2]]
    M = [[Fraction(A[i][p] * A[j][q]) for p in (0, 1) for q in (0, 1)] + [Fraction(k * (i == j))] for i in (0, 1) for j in (0, 1)]
    for i in range(4):
        j = next(r for r in range(i, 4) if M[r][i])
        M[i], M[j] = M[j], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(4):
            if r != i:
                M[r] = [v - M[r][i] * w for v, w in zip(M[r], M[i])]
    return tuple(float(row[4]) for row in M)
