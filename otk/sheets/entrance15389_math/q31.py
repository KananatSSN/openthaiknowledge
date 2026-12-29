"""ข้อ 31 — adj B = (det B)B⁻¹ = A/det A, and det A = 3.

``check`` inverts A by cofactors and takes the adjugate of the result."""
from fractions import Fraction as F

PARAMS = {'e': 1}                               # the corner entry
ANSWER = '1'
VARIANTS = [{'e': 7}]


def _adj(M):
    return [[M[(j + 1) % 3][(i + 1) % 3] * M[(j + 2) % 3][(i + 2) % 3] - M[(j + 1) % 3][(i + 2) % 3] * M[(j + 2) % 3][(i + 1) % 3]
             for j in range(3)] for i in range(3)]


def solve(e=1):
    d = 4 - e
    return ', '.join(str(i) for i, k in ((1, F(1, 3)), (2, -3)) if k * d == 1) or 'ไม่มี'       # A is not symmetric


def check(e=1):
    A = [[1, 1, -1], [2, 1, 3], [1, 0, e]]
    T = [list(r) for r in zip(*A)]
    C = _adj(A)
    d = sum(A[0][k] * C[k][0] for k in range(3))
    got = _adj([[F(x, d) for x in r] for r in C])
    return ', '.join(str(i) for i, (k, M) in enumerate(((F(1, 3), A), (-3, A), (F(1, 3), T), (-3, T)), 1)
                     if [[k * x for x in r] for r in M] == got) or 'ไม่มี'
