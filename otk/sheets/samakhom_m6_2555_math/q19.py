"""ข้อ 19 — the sum is 0 only when L, M and N cut the sides in one ratio, 12/36 = 1/3: a = 9, b = 12, c = 15 and AB·AC = 144.

``cuts`` are BL, CM and AN and ``around`` the 36. ``check`` puts the triangle in the plane and tests the sum."""
import math
from fractions import Fraction

PARAMS = {'cuts': (3, 4, 5), 'around': 36}
ANSWER = 144
VARIANTS = [{'cuts': (4, 5, 6)}, {'cuts': (3, 4, 6)}, {'cuts': (5, 5, 5), 'around': 30}]


def solve(cuts, around):
    a, b, c = (Fraction(around * k, sum(cuts)) for k in cuts)
    return (b * b + c * c - a * a) / 2


def check(cuts, around):
    a, b, c = (around * k / sum(cuts) for k in cuts)
    B, C = (0.0, 0.0), (a, 0.0)
    x = (c * c - b * b + a * a) / (2 * a)
    A = (x, math.sqrt(c * c - x * x))
    go = lambda P, Q, d: tuple(p + (q - p) * d / math.dist(P, Q) for p, q in zip(P, Q))
    L, M, N = go(B, C, cuts[0]), go(C, A, cuts[1]), go(A, B, cuts[2])
    total = [L[i] - A[i] + M[i] - B[i] + N[i] - C[i] for i in (0, 1)]
    assert max(map(abs, total)) < 1e-9
    return sum((B[i] - A[i]) * (C[i] - A[i]) for i in (0, 1))
