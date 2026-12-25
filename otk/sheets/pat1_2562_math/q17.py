"""ข้อ 17 — C = ABA⁻¹, so C² = AB²A⁻¹ = 4I; det(4I + xB) = 16 − 4x² = −20 gives x = 3 and x² + x + 1 = 13.

B is diag(−b, b). ``check`` forms C itself and finds the positive x from three values of the quadratic det(C² + xB)."""
import math
from fractions import Fraction

PARAMS = {'A': ((1, 5), (1, 1)), 'b': 2, 'target': -20}
ANSWER = 13
VARIANTS = [{'target': 0}, {'b': 3, 'target': -63}, {'A': ((2, 1), (3, 5)), 'b': 1, 'target': -8}]


def solve(A, b, target):
    x = math.sqrt(Fraction(b ** 4 - target, b * b))
    return x * x + x + 1


def check(A, b, target):
    mul = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    det = lambda M: M[0][0] * M[1][1] - M[0][1] * M[1][0]
    B = [[-b, 0], [0, b]]
    d = Fraction(det(A))
    C = mul(mul(A, B), [[A[1][1] / d, -A[0][1] / d], [-A[1][0] / d, A[0][0] / d]])
    assert mul(C, A) == mul(A, B)
    C2 = mul(C, C)
    f = lambda x: det([[C2[i][j] + x * B[i][j] for j in (0, 1)] for i in (0, 1)]) - target
    c, s, t = f(0), f(1), f(-1)
    p, q = (s + t) / 2 - c, (s - t) / 2
    x = max((-q + sign * math.sqrt(q * q - 4 * p * c)) / (2 * p) for sign in (1, -1))
    return x * x + x + 1
