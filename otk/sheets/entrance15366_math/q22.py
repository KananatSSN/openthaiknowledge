"""ข้อ 22 — the determinant is −3x² − x, so 3x² + x − 2 ≤ 0: [−1, 2/3].

``check`` expands it at fine steps of x."""
from fractions import Fraction as F

PARAMS = {'k': 2}
ANSWER = F(5, 3)
VARIANTS = [{'k': 4}, {'k': 10}]


def solve(k=2):
    # the roots of 3x² + x − k are √(1 + 12k)/3 apart
    return F(round((1 + 12 * k) ** 0.5), 3)


def check(k=2):
    def det(x):
        M = ((x * x, -x, 1), (0, 1, 2), (x, 1, 1))
        return sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3]) for i in range(3))
    xs = [F(i, 12) for i in range(-120, 121) if det(F(i, 12)) >= -k]
    assert det(xs[0]) == det(xs[-1]) == -k
    return xs[-1] - xs[0]
