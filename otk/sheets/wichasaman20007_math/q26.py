"""ข้อ 26 — det = a₁a₄a₆, and |a₁a₄a₆| = 27 needs each to be ±3: 2³ = 8 sign choices, with a₂, a₃, a₅ free. The
probability is 8·6³/6⁶ = 8/6³.

Entries from S, target |det| = T. ``check`` runs through every matrix and takes its determinant by cofactors."""
import itertools
from fractions import Fraction

PARAMS = {'S': (-3, -2, -1, 1, 2, 3), 'T': 27}
ANSWER = Fraction(8, 216)
VARIANTS = [{'T': 6}, {'T': 4}, {'S': (-2, -1, 1, 2), 'T': 4}]


def solve(S=(-3, -2, -1, 1, 2, 3), T=27):
    hits = sum(1 for a in S for b in S for c in S if abs(a * b * c) == T)
    return Fraction(hits, len(S) ** 3)


def check(S=(-3, -2, -1, 1, 2, 3), T=27):
    hits = 0
    for a1, a2, a3, a4, a5, a6 in itertools.product(S, repeat=6):
        M = ((a1, a2, a3), (0, a4, a5), (0, 0, a6))
        d = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
             - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
             + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
        hits += abs(d) == T
    return Fraction(hits, len(S) ** 6)
