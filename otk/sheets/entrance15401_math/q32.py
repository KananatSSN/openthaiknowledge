"""ข้อ 32 — With a = 1/x: 1/z = −2a and 1/y = 2 − 2a, so 6 − 8a = 2 and a = ½: x = 2, y = 1, z = −1.

``check`` eliminates with fractions."""
from fractions import Fraction as F

PARAMS = {'r': 2}                               # 3/y + 1/z = r
ANSWER = 4
VARIANTS = [{'r': -2}]


def solve(r=2):
    a = F(6 - r, 8)
    b, c = 2 - 2 * a, -2 * a
    return (1 / a + 1 / b + 1 / c) ** 2 if b and c else 'ไม่มี'


def check(r=2):
    M = [[F(v) for v in row] for row in ((2, 0, 1, 0), (4, 2, 0, 4), (0, 3, 1, r))]
    for c in range(3):
        p = next(i for i in range(c, 3) if M[i][c])
        M[c], M[p] = M[p], M[c]
        M[c] = [v / M[c][c] for v in M[c]]
        for i in range(3):
            if i != c:
                M[i] = [a - M[i][c] * b for a, b in zip(M[i], M[c])]
    v = [row[3] for row in M]
    return sum(1 / x for x in v) ** 2 if all(v) else 'ไม่มี'
