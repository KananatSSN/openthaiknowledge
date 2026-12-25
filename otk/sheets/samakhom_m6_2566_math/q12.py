"""ข้อ 12 — taking t times each row from the next leaves 1 − t² on the diagonal: (1 − t²)³ = −512, t² = 9 and t = ±3.

``n`` is the size 4 and ``v`` the 512. ``check`` works the determinant out and uses bisection."""
import math

PARAMS = {'n': 4, 'v': 512}
ANSWER = (-3, 3)
VARIANTS = [{'v': 27}, {'n': 2, 'v': 3}, {'n': 6, 'v': 32}]


def solve(n, v):
    t = math.sqrt(1 + v ** (1 / (n - 1)))
    return -t, t


def check(n, v):
    def det(t):
        M = [[t ** abs(i - j) for j in range(n)] for i in range(n)]
        out = 1.0
        for c in range(n):
            k = max(range(c, n), key=lambda i: abs(M[i][c]))
            if k != c:
                M[c], M[k], out = M[k], M[c], -out
            out *= M[c][c]
            for i in range(c + 1, n):
                f = M[i][c] / M[c][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[c])]
        return out
    ends = []
    for s in (-1, 1):
        lo, hi = 1.001, 10.0
        for _ in range(80):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if det(s * t) > -v else (lo, t)
        ends.append(s * lo)
    return tuple(ends)
