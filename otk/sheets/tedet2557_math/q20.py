"""ข้อ 20 — The common part has the corners (2, 2), (5, 1), (4, 4), (1, 5).

``check`` adds thin strips; p is the third corner (−4, 4)."""
from fractions import Fraction

PARAMS = {'p': (-4, 4)}
ANSWER = 8
TOL = 0.002
VARIANTS = [{'p': (1, 4)}]


def solve(p=(-4, 4)):
    def turn(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    tri = [(Fraction(x), Fraction(y)) for x, y in ((5, 1), (3, 7), p)]
    if turn(*tri) < 0:
        tri.reverse()
    out = tri
    mirror = [(y, x) for x, y in tri][::-1]
    for k in range(3):
        a, b = mirror[k], mirror[(k + 1) % 3]
        new = []
        for i in range(len(out)):
            s, e = out[i - 1], out[i]
            u, v = turn(a, b, s), turn(a, b, e)
            if u * v < 0:
                new.append(tuple(s[j] + (e[j] - s[j]) * u / (u - v) for j in (0, 1)))
            if v >= 0:
                new.append(e)
        out = new
    return abs(sum(out[i - 1][0] * out[i][1] - out[i][0] * out[i - 1][1] for i in range(len(out)))) / 2


def check(p=(-4, 4)):
    tri = ((3, 7), (5, 1), p)
    flip = tuple((y, x) for x, y in tri)
    def cut(t, x):
        ys = []
        for i in range(3):
            (a, b), (c, d) = t[i - 1], t[i]
            if min(a, c) <= x < max(a, c):
                ys.append(b + (d - b) * (x - a) / (c - a))
        return (min(ys), max(ys)) if ys else (0, 0)
    n, total = 20000, 0.0
    for k in range(n):
        x = -5 + 13 * (k + 0.5) / n
        (a, b), (c, d) = cut(tri, x), cut(flip, x)
        total += max(0, min(b, d) - max(a, c)) * 13 / n if b > a and d > c else 0
    return round(total, 3)

