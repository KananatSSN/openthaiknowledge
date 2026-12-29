"""ข้อ 33 — (x, y, z) = AB, and y = 2·1 − 1·2 + 1·0 = 0.

``check`` solves A⁻¹X = B through the adjugate."""
from fractions import Fraction as F

PARAMS = {'b': (1, 2, 0)}
ANSWER = 0
VARIANTS = [{'b': (1, 1, 1)}]
_A = ((1, 0, 2), (2, -1, 1), (5, 1, 2))


def solve(b=(1, 2, 0)):
    return sum(p * q for p, q in zip(_A[1], b))


def check(b=(1, 2, 0)):
    def minor(i, j):
        r = [[_A[p][q] for q in range(3) if q != j] for p in range(3) if p != i]
        return (-1) ** (i + j) * (r[0][0] * r[1][1] - r[0][1] * r[1][0])
    d = sum(_A[0][j] * minor(0, j) for j in range(3))
    R = [[F(minor(j, i), d) for j in range(3)] for i in range(3)]
    ys = [y for x in range(-9, 10) for y in range(-9, 10) for z in range(-9, 10)
          if all(r[0] * x + r[1] * y + r[2] * z == v for r, v in zip(R, b))]
    return ys[0] if len(ys) == 1 else None
