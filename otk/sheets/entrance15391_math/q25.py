"""ข้อ 25 — det(A/2) = 2/4 = 1/2, and 1/2 + 1/4 + … = 1.

``check`` multiplies the matrices out and adds the determinants."""
PARAMS = {'d': 2}                               # the matrix A/d
ANSWER = 1
VARIANTS = [{'d': 3}]


def solve(d=2):
    r = 2 / d ** 2
    return r / (1 - r)


def check(d=2):
    m = (1 / d, 1 / d, -1 / d, 1 / d)
    p, s = (1, 0, 0, 1), 0
    for _ in range(80):
        p = (p[0] * m[0] + p[1] * m[2], p[0] * m[1] + p[1] * m[3], p[2] * m[0] + p[3] * m[2], p[2] * m[1] + p[3] * m[3])
        s += p[0] * p[3] - p[1] * p[2]
    return s
