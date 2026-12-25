"""ข้อ 12 — B = A[−2 0; 0 4]A⁻¹ = [1 −3; −3 1], so xyz = −3.

``d`` are the −2 and 4. ``check`` tries whole numbers in BA = AD."""
from fractions import Fraction

PARAMS = {'d': (-2, 4)}
ANSWER = -3
VARIANTS = [{'d': (2, 6)}, {'d': (0, 4)}, {'d': (-6, 2)}]


def solve(d):
    x, y = Fraction(sum(d), 2), Fraction(d[0] - d[1], 2)
    return x * y * x


def check(d):
    mul = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    A = [[1, 1], [1, -1]]
    want = mul(A, [[d[0], 0], [0, d[1]]])
    R = range(-8, 9)
    out = [x * y * z for x in R for y in R for z in R if mul([[x, y], [y, z]], A) == want]
    return out[0] if len(out) == 1 else None
