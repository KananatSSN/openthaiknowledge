"""ข้อ 16 — The sum is (A + B)²B⁻¹. |B| = −2|A| = 4, and A + B has the rows 2a, b + c, 2b + 3c, so |A + B| = 2|A| = −4: 16/4 = 4.

``check`` works the matrices out for one such A."""
from fractions import Fraction

PARAMS = {'d': -2}                              # |A|
ANSWER = 4
VARIANTS = [{'d': 3}]


def solve(d=-2):
    return (2 * d) ** 2 / (-2 * d)


def check(d=-2):
    def det(m):
        (a, b, c), (e, f, g), (h, i, j) = m
        return a * (f * j - g * i) - b * (e * j - g * h) + c * (e * i - f * h)

    def mul(p, q):
        return [[sum(p[i][k] * q[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

    def inverse(m):
        t = det(m)
        return [[Fraction(m[(j + 1) % 3][(i + 1) % 3] * m[(j + 2) % 3][(i + 2) % 3]
                          - m[(j + 1) % 3][(i + 2) % 3] * m[(j + 2) % 3][(i + 1) % 3], t) for j in range(3)] for i in range(3)]
    A = [[1, 2, 3], [2, 5, 7], [1, 3, 4 + d]]
    assert det(A) == d
    B = [A[0], A[2], [2 * x + 2 * y for x, y in zip(A[1], A[2])]]
    V = inverse(B)
    parts = (mul(mul(A, A), V), A, mul(mul(B, A), V), B)
    return float(det([[sum(p[i][j] for p in parts) for j in range(3)] for i in range(3)]))
