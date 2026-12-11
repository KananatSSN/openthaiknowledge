"""ข้อ 29 — A is the rotation by π/3, so Aᵏ = I exactly when 6 | k: 16 of 1 … 100, 16/100.

The answer is P(Aᵏ = I) for the rotation by 2π/m and k uniform in 1 … N. ``check`` multiplies the matrices
numerically."""

import math
from fractions import Fraction

PARAMS = {'m': 6, 'N': 100}
ANSWER = Fraction(16, 100)
VARIANTS = [{'m': 4}, {'m': 12, 'N': 50}, {'m': 5, 'N': 37}]


def solve(m=6, N=100):
    return Fraction(N // m, N)


def check(m=6, N=100):
    c, s = math.cos(2 * math.pi / m), math.sin(2 * math.pi / m)
    M = ((c, -s), (s, c))
    P = ((1.0, 0.0), (0.0, 1.0))
    good = 0
    for _ in range(N):
        P = tuple(tuple(sum(P[i][t] * M[t][j] for t in range(2)) for j in range(2)) for i in range(2))
        good += all(abs(P[i][j] - (i == j)) < 1e-6 for i in range(2) for j in range(2))
    return Fraction(good, N)
