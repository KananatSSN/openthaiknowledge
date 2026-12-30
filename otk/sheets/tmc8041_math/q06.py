"""ข้อ 6 — adj A = [[−1, −2], [4, 3]] and adj B = [[3, 4], [−1, 2]]: C = [[2, 2], [3, 5]] and 2 − 2 + 3 − 5 = −2.

``check`` finds the adjoints from M · adj M = det M · I; p is the entry 3 of A."""
from fractions import Fraction

PARAMS = {'p': 3}
ANSWER = -2
VARIANTS = [{'p': 7}]


def solve(p=3):
    a, b, c, d = -1 + 3, -2 + 4, 4 - 1, p + 2
    return a - b + c - d


def check(p=3):
    def adjoint(m):
        (x, y), (z, w) = m
        det = x * w - y * z
        # columns of the inverse from two equations each, times det
        cols = [(Fraction(e * w - y * f, det), Fraction(x * f - e * z, det)) for e, f in ((1, 0), (0, 1))]
        return [[det * cols[j][i] for j in (0, 1)] for i in (0, 1)]
    P, Q = adjoint([[p, 2], [-4, -1]]), adjoint([[2, -4], [1, 3]])
    C = [[u + v for u, v in zip(r, s)] for r, s in zip(P, Q)]
    return int(C[0][0] - C[0][1] + C[1][0] - C[1][1])
