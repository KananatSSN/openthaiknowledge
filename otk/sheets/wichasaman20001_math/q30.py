"""ข้อ 30 — a 2 × 2 matrix commutes with the non-scalar A = [0 1; −1 1] exactly when B = αI + βA = [α β; −β α + β]. With every entry
in S this needs α, β ∈ S and α + β ∈ S: 25 − 6 = 19 pairs, so 19/625.

The answer is the probability. ``solve`` counts the pairs (α, β) over halves; ``check`` tests all 625 matrices."""

from fractions import Fraction
from itertools import product

PARAMS = {'A': ((0, 1), (-1, 1)), 'S': (-2, -1, 0, 1, 2)}
ANSWER = Fraction(19, 625)
VARIANTS = [{'S': (-1, 0, 1)}, {'A': ((1, 2), (0, 1))}, {'A': ((2, 1), (1, 0)), 'S': (-3, -1, 0, 1, 3)}]


def solve(A=PARAMS['A'], S=PARAMS['S']):
    (p, q), (r, s) = A
    good = 0
    halves = [Fraction(k, 2) for k in range(-40, 41)]      # α, β need not be whole (A = [1 2; 0 1])
    for al, be in product(halves, repeat=2):
        B = (al + be * p, be * q, be * r, al + be * s)
        good += all(x in S for x in B)
    return Fraction(good, len(S) ** 4)


def check(A=PARAMS['A'], S=PARAMS['S']):
    mul = lambda X, Y: tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    good = sum(1 for a, b, c, d in product(S, repeat=4) if mul(A, ((a, b), (c, d))) == mul(((a, b), (c, d)), A))
    return Fraction(good, len(S) ** 4)
