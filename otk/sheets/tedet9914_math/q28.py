"""ข้อ 28 — The new edges are one third as long: 216/27.

``check`` uses coordinates; v is the 216."""
from fractions import Fraction

PARAMS = {'v': 216}
ANSWER = 8
VARIANTS = [{'v': 270}]


def solve(v=216):
    return Fraction(v, 27)


def check(v=216):
    p = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    c = [tuple(Fraction(sum(q[k] for q in p) - s[k], 3) for k in range(3)) for s in p]

    def vol(t):
        a, b, d = ([x - y for x, y in zip(q, t[0])] for q in t[1:])
        return abs(a[0] * (b[1] * d[2] - b[2] * d[1]) - a[1] * (b[0] * d[2] - b[2] * d[0]) + a[2] * (b[0] * d[1] - b[1] * d[0]))
    return v * vol(c) / vol(p)

