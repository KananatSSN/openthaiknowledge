"""ข้อ 31 — det A · det(B + 3I) = 4, so 2(y + 3) + 2x = −2.

``check`` tries quarters for x and y and works out A."""
from fractions import Fraction as F

PARAMS = {'d': F(-1, 2)}                        # det A⁻¹
ANSWER = -4
VARIANTS = [{'d': F(1, 2)}, {'d': F(1)}]


def solve(d=F(-1, 2)):
    return 2 * d - 3


def check(d=F(-1, 2)):
    out = set()
    for i in range(-24, 25):
        for j in range(-24, 25):
            x, y = F(i, 2), F(j, 2)
            M = ((F(2), F(-2)), (x, y + 3))
            e = M[0][0] * M[1][1] - M[0][1] * M[1][0]
            if e and -y + 2 * x:                # A = 2M⁻¹, and B is not singular
                A = ((2 * M[1][1] / e, -2 * M[0][1] / e), (-2 * M[1][0] / e, 2 * M[0][0] / e))
                if d * (A[0][0] * A[1][1] - A[0][1] * A[1][0]) == 1:
                    out.add(x + y)
    v, = out
    return v
