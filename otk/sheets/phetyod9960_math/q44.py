"""ข้อ 44 — A⁻¹ = A² − 5A + 5I by Cayley–Hamilton, so a² + b² + c² = 51 (the same question as item 29).

``solve`` compares entries of A⁻¹, A², A and I; ``check`` uses trace, minors and determinant and tests A · A⁻¹ = I."""
from fractions import Fraction

PARAMS = {'t': 2}
ANSWER = 51
VARIANTS = [{'t': 3}]


def solve(t=2):
    # last rows: A⁻¹ = (0, −1, 1)/det + …, with A = [[2,1,1],[1,1,1],[1,1,t]] and det = t − 1
    det = t - 1
    inv, sq, row = (Fraction(0), Fraction(-1, det), Fraction(1, det)), (3 + t, 2 + t, 2 + t * t), (1, 1, t)
    a = (inv[0] - inv[1]) / (sq[0] - sq[1])
    b = inv[0] - a * sq[0]
    c = inv[2] - a * sq[2] - b * row[2]
    return a * a + b * b + c * c


def check(t=2):
    A = ((2, 1, 1), (1, 1, 1), (1, 1, t))
    trace, minors, det = 3 + t, (2 - 1) + (2 * t - 1) + (t - 1), t - 1
    a, b, c = Fraction(1, det), Fraction(-trace, det), Fraction(minors, det)
    sq = [[sum(A[i][k] * A[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    inv = [[a * sq[i][j] + b * A[i][j] + c * (i == j) for j in range(3)] for i in range(3)]
    assert all(sum(A[i][k] * inv[k][j] for k in range(3)) == (i == j) for i in range(3) for j in range(3))
    return a * a + b * b + c * c
