"""ข้อ 32 — C₂₁(A) = b = 2, and det A = −3 − a + ab = −2 gives a = 1, so a + b = 3.

``c21`` and ``d`` are the given cofactor and determinant. ``check`` searches a and b in halves with a general
permutation-sum determinant."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'c21': 2, 'd': -2}
ANSWER = 3
VARIANTS = [{'c21': 3, 'd': 1}, {'d': 1}, {'c21': 0, 'd': -5}]


def solve(c21, d):
    return Fraction(d + 3, c21 - 1) + c21


def det(M):
    total = 0
    for p in permutations(range(len(M))):
        term = (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
        for i, j in enumerate(p):
            term *= M[i][j]
        total += term
    return total


def check(c21, d):
    found = []
    for i in range(-20, 21):
        for j in range(-20, 21):
            a, b = Fraction(i, 2), Fraction(j, 2)
            A = [[3, a, b], [0, a, 1], [-1, 1, 0]]
            minor = [row[1:] for k, row in enumerate(A) if k != 1]
            if -det(minor) == c21 and det(A) == d:
                found.append(a + b)
    return found[0] if len(found) == 1 else None
