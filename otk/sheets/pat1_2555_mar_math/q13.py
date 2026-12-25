"""ข้อ 13 — A² = (1 + xy)I = I gives xy = 0 and det A = −1. det A·det B = 4·det C = −4, det B = 4 and det(B⁻¹) = 0.25.

AB = ``k``C. ``check`` builds B from A for several x, y."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = Fraction(1, 4)
VARIANTS = [{'k': 1}, {'k': 3}, {'k': -5}]


def solve(k):
    return Fraction(1, k * k)


def check(k):
    mul = lambda P, Q: [[sum(P[i][t] * Q[t][j] for t in (0, 1)) for j in (0, 1)] for i in (0, 1)]
    out = set()
    for x in range(-3, 4):
        for y in range(-3, 4):
            A = [[1, x], [y, -1]]
            if mul(A, A) != [[1, 0], [0, 1]]:
                continue
            B = mul(A, [[-k, 0], [0, k]])                 # A is its own inverse
            out.add(Fraction(1, B[0][0] * B[1][1] - B[0][1] * B[1][0]))
    return out.pop() if len(out) == 1 else None
