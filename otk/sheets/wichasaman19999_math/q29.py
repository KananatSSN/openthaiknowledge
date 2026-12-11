"""ข้อ 29 — for 2 × 2 matrices det(A + B) = det A + det B + (a₁₁b₂₂ + a₂₂b₁₁ − a₁₂b₂₁ − a₂₁b₁₂). With A = [0 1; −1 0] the
cross term is b₁₂ − b₂₁, so the condition is b = c: 10 of every 100 choices of (b, c), probability 1/10.

The answer is P(det(A + B) = det A + det B) for B with entries from S. ``check`` tries every matrix."""

from fractions import Fraction
from itertools import product

PARAMS = {'A': ((0, 1), (-1, 0)), 'S': (-5, -4, -3, -2, -1, 1, 2, 3, 4, 5)}
ANSWER = Fraction(1, 10)
VARIANTS = [{'A': ((1, 0), (0, 1))}, {'A': ((2, 1), (1, 3)), 'S': (-2, -1, 1, 2)}, {'S': (1, 2, 3)}]


def solve(A=PARAMS['A'], S=PARAMS['S']):
    (p, q), (r, s) = A
    good = sum(1 for a, b, c, d in product(S, repeat=4) if p * d + s * a - q * c - r * b == 0)
    return Fraction(good, len(S) ** 4)


def check(A=PARAMS['A'], S=PARAMS['S']):
    det = lambda m: m[0][0] * m[1][1] - m[0][1] * m[1][0]
    good = 0
    for a, b, c, d in product(S, repeat=4):
        B = ((a, b), (c, d))
        AB = tuple(tuple(x + y for x, y in zip(r1, r2)) for r1, r2 in zip(A, B))
        good += det(AB) == det(A) + det(B)
    return Fraction(good, len(S) ** 4)
