"""ข้อ 25 — subtracting each row from the next leaves a triangular matrix with diagonal n, n − 2, n − 5, n − 7: one solution unless
n ∈ {0, 2, 5, 7}, so 7 of the 11 values.

The answer is the probability. ``solve`` uses numpy's determinant; ``check`` eliminates exactly."""

from fractions import Fraction

PARAMS = {'lo': 0, 'hi': 10}
ANSWER = 7 / 11
VARIANTS = [{'hi': 20}, {'lo': 1}, {'lo': 3, 'hi': 8}]
TOL = 1e-12


def solve(lo=0, hi=10):
    import numpy as np
    good = 0
    for n in range(lo, hi + 1):
        M = np.array([[n, 2, 3, 4], [n, n, 5, 6], [n, n, n, 7], [n, n, n, n]], dtype=float)
        good += abs(np.linalg.det(M)) > 1e-9
    return good / (hi - lo + 1)


def check(lo=0, hi=10):
    good = 0
    for n in range(lo, hi + 1):
        M = [[Fraction(v) for v in row] for row in ([n, 2, 3, 4], [n, n, 5, 6], [n, n, n, 7], [n, n, n, n])]
        rank = 0
        for c in range(4):
            p = next((r for r in range(rank, 4) if M[r][c] != 0), None)
            if p is None:
                continue
            M[rank], M[p] = M[p], M[rank]
            for r in range(4):
                if r != rank and M[r][c] != 0:
                    f = M[r][c] / M[rank][c]
                    M[r] = [a - f * b for a, b in zip(M[r], M[rank])]
            rank += 1
        good += rank == 4
    return good / (hi - lo + 1)
