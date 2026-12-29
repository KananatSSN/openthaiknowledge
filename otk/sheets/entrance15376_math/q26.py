"""ข้อ 26 — the equal entries give a = 8, c = 1, d = 3, b = 4 and det A = 20; x = 1/(4·20) and y = 4/20.

``check`` inverts the matrices entry by entry."""
from fractions import Fraction as F

PARAMS = {'a': 8, 'c': 1, 'd2': 9}
ANSWER = 0.25
VARIANTS = [{'a': 3}, {'d2': 4}]


def solve(a=8, c=1, d2=9):
    d = round(d2 ** 0.5)
    return F(1 + 4, a * d - (c + d) * c)


def check(a=8, c=1, d2=9):
    d = next(k for k in range(1, 50) if k * k == d2)
    A = [F(a), F(c + d), F(c), F(d)]

    def det(m):
        return m[0] * m[3] - m[1] * m[2]

    def inv(m):
        return [m[3] / det(m), -m[1] / det(m), -m[2] / det(m), m[0] / det(m)]
    return 4 * det(inv([2 * v for v in A])) + det([2 * v for v in inv(A)])
