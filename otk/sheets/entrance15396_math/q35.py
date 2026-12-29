"""ข้อ 35 — Even powers of y cancel, so n/2 odd ones stay. x¹² has C(8, 3)/2³ = 7, and k = 6 gives a constant.

``check`` multiplies the brackets out."""
from fractions import Fraction as F
from math import comb

PARAMS = {'claim': 56}                          # the coefficient in statement 1
ANSWER = '4'
VARIANTS = [{'claim': 7}]


def solve(claim=56):
    return '1, 4' if claim == 7 else '4'


def check(claim=56):
    c = {0: F(1)}
    for _ in range(8):
        d = {}
        for e, v in c.items():
            d[e + 3] = d.get(e + 3, 0) + v
            d[e - 1] = d.get(e - 1, 0) + v / 2
        c = d

    def row(n, s):                              # coefficients of (x + sy)ⁿ by the power of y
        r = [1]
        for _ in range(n):
            r = [a + s * b for a, b in zip(r + [0], [0] + r)]
        return r
    D = {n: [a - b for a, b in zip(row(n, 1), row(n, -1))] for n in (2, 4, 6, 8)}
    t = (c[12] == claim, 0 not in c, all(D[n][n - 2] == 2 * comb(n, 2) for n in D),
         all(sum(v != 0 for v in D[n]) == n // 2 for n in D))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
