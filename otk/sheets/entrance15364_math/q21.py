"""ข้อ 21 — 8(det A)² = 1/18 gives det A⁻¹ = ±12, and det A⁻¹ = 10 − 2x, so x = 11.

``check`` tries whole x and expands the determinant."""
from fractions import Fraction as F

PARAMS = {'k': 2, 'value': F(1, 18)}
ANSWER = 11
VARIANTS = [{'value': F(1, 32)}, {'k': 1, 'value': F(1, 400)}]


def solve(k=2, value=F(1, 18)):
    inv = round(float(k ** 3 / value) ** 0.5)       # |det A⁻¹|
    return next(x for x in (F(10 - inv, 2), F(10 + inv, 2)) if x > 0)


def check(k=2, value=F(1, 18)):
    def det(M):
        return sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3])
                   for i in range(3))
    for j in range(1, 400):
        x = F(j, 2)
        d = det([[1, 2, 0], [3, 1, -1], [x, 0, -2]])
        if d and k ** 3 * F(1, d) ** 2 == value:
            return x
