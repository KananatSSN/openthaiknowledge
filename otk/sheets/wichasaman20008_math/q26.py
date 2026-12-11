"""ข้อ 26 — A has trace 0 and determinant −a² − (1 − a²) = −1, so det(A − tI) = t² − 1 for every a. The product is
(2 − 1)(3 − 1)(5 − 1)(7 − 1) = 48 (choice 5).

``squares`` are the t²; ``a`` is the free entry (it does not matter). ``check`` multiplies the four 2 × 2 matrices
numerically and takes the determinant."""
import math

PARAMS = {'squares': (2, 3, 5, 7), 'a': 0.7}
ANSWER = 48
TOL = 1e-9
VARIANTS = [{'squares': (4, 9)}, {'a': -3}, {'squares': (10,)}]


def solve(squares=(2, 3, 5, 7), a=0.7):
    out = 1
    for t2 in squares:
        out *= t2 - 1
    return out


def check(squares=(2, 3, 5, 7), a=0.7):
    P = [[1.0, 0.0], [0.0, 1.0]]
    for t2 in squares:
        t = math.sqrt(t2)
        M = [[a - t, 1 - a], [1 + a, -a - t]]
        P = [[sum(P[i][k] * M[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return P[0][0] * P[1][1] - P[0][1] * P[1][0]
