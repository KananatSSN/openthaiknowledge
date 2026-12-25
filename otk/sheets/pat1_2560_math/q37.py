"""ข้อ 37 — with y = 1 rows 1 and 3 give x = −1, z = 6; row 2 gives −b − a = a, b = −2a; det A = 7a − 4b = 15 gives a = 1,
b = −2 and (a − b)² = 9.

B = (p, a, q) and det A = d. ``check`` writes b in terms of a from the determinant and applies Cramer's rule for y."""
from fractions import Fraction

PARAMS = {'p': 9, 'q': -10, 'd': 15}
ANSWER = 9
VARIANTS = [{'d': 30}, {'p': 6, 'q': 2}, {'p': 3, 'q': -5, 'd': 5}]


def solve(p, q, d):
    x = Fraction(p + 2 + 2 * (q + 1), 7)
    a = d / (7 - 8 / x)
    return (a - 2 * a / x) ** 2


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def check(p, q, d):
    A = lambda a, b: [[1, -2, 2], [b, -a, 0], [3, -1, -1]]
    top = lambda a, b: [[1, p, 2], [b, a, 0], [3, q, -1]]

    def b_of(a):
        k0, k1 = det3(A(a, 0)), det3(A(a, 1))
        return Fraction(d - k0) / (k1 - k0)
    g = lambda a: det3(top(a, b_of(a))) - d              # y = 1; linear in a
    a = Fraction(g(0)) / (g(0) - g(1))
    b = b_of(a)
    assert det3(A(a, b)) == d == det3(top(a, b))
    return (a - b) ** 2
