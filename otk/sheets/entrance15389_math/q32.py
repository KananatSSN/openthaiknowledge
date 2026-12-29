"""ข้อ 32 — A(B − C) = ½I, so A⁻¹ = 2(B − C).

``check`` finds A from the inverse of B − C and multiplies it by each option."""
from fractions import Fraction as F

PARAMS = {'k': F(1, 2)}                         # AB − AC − kI = 0
ANSWER = '2'
VARIANTS = [{'k': F(1)}, {'k': F(-1, 2)}]
_O = (((1, 0, 2), (0, 1, -1), (-2, -1, -1)), ((2, 0, 4), (0, 2, -2), (-4, -2, -2)),
      ((-1, 0, -2), (0, -1, 1), (2, 1, 1)), ((-2, 0, -4), (0, -2, 2), (4, 2, 2)))


def solve(k=F(1, 2)):
    B, C = ((1, 2, -1), (3, 0, 1), (-2, 1, 0)), ((0, 2, -3), (3, -1, 2), (0, 2, 1))
    inv = tuple(tuple((b - c) / k for b, c in zip(p, q)) for p, q in zip(B, C))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == inv)


def check(k=F(1, 2)):
    M = ((1, 0, 2), (0, 1, -1), (-2, -1, -1))   # B − C
    adj = [[M[(j + 1) % 3][(i + 1) % 3] * M[(j + 2) % 3][(i + 2) % 3] - M[(j + 1) % 3][(i + 2) % 3] * M[(j + 2) % 3][(i + 1) % 3]
            for j in range(3)] for i in range(3)]
    d = sum(M[0][j] * adj[j][0] for j in range(3))
    A = [[k * x / d for x in r] for r in adj]
    return ', '.join(str(n) for n, o in enumerate(_O, 1)
                     if all(sum(A[i][t] * o[t][j] for t in range(3)) == (i == j) for i in range(3) for j in range(3)))
