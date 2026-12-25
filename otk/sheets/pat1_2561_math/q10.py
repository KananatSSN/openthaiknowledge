"""ข้อ 10 — (A − B)B = B(A − B) means AB = BA, so B = sA + tI: s = 1/2, t = −7/2, a = −1/2, b = −2 and det(A + B) = 5/2.

The first row of B is given. ``check`` searches a grid of halves for the (a, b) that commute as printed."""
from fractions import Fraction

PARAMS = {'A': ((1, 2), (-1, 3)), 'row': (-3, 1)}
ANSWER = Fraction(5, 2)
VARIANTS = [{'row': (0, 2)}, {'row': (2, -3)}, {'A': ((2, 1), (3, -1)), 'row': (1, 2)}]


def solve(A, row):
    s = Fraction(row[1], A[0][1])
    t = row[0] - s * A[0][0]
    a, b = s * A[1][0], s * A[1][1] + t
    return (A[0][0] + row[0]) * (A[1][1] + b) - (A[0][1] + row[1]) * (A[1][0] + a)


def check(A, row):
    mul = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    found = []
    for p in range(-30, 31):
        for q in range(-30, 31):
            B = [list(row), [Fraction(p, 2), Fraction(q, 2)]]
            D = [[A[i][j] - B[i][j] for j in (0, 1)] for i in (0, 1)]
            if mul(D, B) == mul(B, D):
                T = [[A[i][j] + B[i][j] for j in (0, 1)] for i in (0, 1)]
                found.append(T[0][0] * T[1][1] - T[0][1] * T[1][0])
    assert len(found) == 1
    return found[0]
