"""ข้อ 23 — A = [1 2; 2 2], B = [−1 0; 1 −2], AB = [1 −4; 0 −4] and (AB)⁻¹ = [1 −1; 0 −¼].

``M`` and ``N`` are the right sides. The answer is the inverse row by row. ``check`` multiplies B⁻¹ and A⁻¹."""
from fractions import Fraction

PARAMS = {'M': ((3, 4), (3, 6)), 'N': ((-1, 2), (4, -2))}
ANSWER = (1, -1, 0, Fraction(-1, 4))
VARIANTS = [{'M': ((1, 0), (0, 1))}, {'N': ((1, 1), (0, 3))}, {'M': ((2, 1), (1, 1)), 'N': ((0, 1), (1, 0))}]


def mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]


def inverse(X):
    (a, b), (c, d) = X
    n = Fraction(a * d - b * c)
    return [[d / n, -b / n], [-c / n, a / n]]


def solve(M, N):
    A = [[Fraction(2 * m + n, 5) for m, n in zip(p, q)] for p, q in zip(M, N)]
    B = [[2 * a - m for a, m in zip(p, q)] for p, q in zip(A, M)]
    return tuple(v for row in inverse(mul(A, B)) for v in row)


def check(M, N):
    B = [[Fraction(2 * n - m, 5) for m, n in zip(p, q)] for p, q in zip(M, N)]
    A = [[n - 2 * b for b, n in zip(p, q)] for p, q in zip(B, N)]
    assert all(2 * A[i][j] - B[i][j] == M[i][j] for i in (0, 1) for j in (0, 1))
    return tuple(v for row in mul(inverse(B), inverse(A)) for v in row)
