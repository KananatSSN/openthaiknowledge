"""ข้อ 12 — With u = 1 + ∛x, x = (u − 1)³: f(u) = 3 − 3(u − 1) + (u − 1)³ = u³ − 3u² + 5. The answer lists the coefficients.

``check`` interpolates f from four values; c is the 3 before ∛x."""
from fractions import Fraction

PARAMS = {'c': 3}
ANSWER = (1, -3, 0, 5)
VARIANTS = [{'c': 0}]


def solve(c=3):
    return (1, -3, 3 - c, 3 + c - 1)


def check(c=3):
    pts = [(1 + t, 3 - c * t + t ** 3) for t in (-1, 0, 1, 2)]
    M = [[Fraction(u) ** 3, Fraction(u) ** 2, Fraction(u), Fraction(1), Fraction(v)] for u, v in pts]
    for i in range(4):
        j = next(r for r in range(i, 4) if M[r][i])
        M[i], M[j] = M[j], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(4):
            if r != i:
                M[r] = [v - M[r][i] * w for v, w in zip(M[r], M[i])]
    return tuple(int(row[4]) for row in M)
