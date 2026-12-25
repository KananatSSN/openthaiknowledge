"""ข้อ 11 — adj(A − I/t) = adj(tA − I)/t², so the equation says (tA − I)·adj(tA − I) = 0, det(tA − I) = 0: t = 1, 1/4, 1/6, together 17/12.

``diag`` is the diagonal 1, 4, 6. ``check`` works both sides out and looks for the t where they meet."""
from fractions import Fraction

PARAMS = {'diag': (1, 4, 6)}
ANSWER = Fraction(17, 12)
VARIANTS = [{'diag': (2, 3, 5)}, {'diag': (1, 2, -4)}, {'diag': (1, -2, 8)}]


def solve(diag):
    return sum({Fraction(1, d) for d in diag})


def check(diag):
    p, q, r = diag
    A = ((p, 2, 3), (0, q, 5), (0, 0, r))

    def adj(M):
        def minor(i, j):
            (a, b), (c, d) = [[M[x][y] for y in range(3) if y != j] for x in range(3) if x != i]
            return a * d - b * c
        return [[(-1) ** (i + j) * minor(j, i) for j in range(3)] for i in range(3)]

    def gap(t):
        L = adj([[A[i][j] - (i == j) / t for j in range(3)] for i in range(3)])
        R = adj([[t * A[i][j] - (i == j) for j in range(3)] for i in range(3)])
        return [[t ** 3 * sum(A[i][k] * L[k][j] for k in range(3)) - R[i][j] for j in range(3)] for i in range(3)]
    ts = [-1.50013 + k / 1000 for k in range(3001)]
    total = 0
    for a, b in zip(ts, ts[1:]):
        if a * b > 0 and gap(a)[0][0] * gap(b)[0][0] < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if gap(m)[0][0] * gap(a)[0][0] > 0 else (a, m)
            assert max(abs(v) for row in gap(a) for v in row) < 1e-9
            total += a
    return total
