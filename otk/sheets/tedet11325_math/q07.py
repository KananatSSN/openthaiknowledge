"""ข้อ 7 — 2 between the horizontal sides and 6 between two of the three vertical lines.

``check`` tests all sets of four lines with coordinates; e is the place where the leaning line meets the lower side."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'e': 20}
ANSWER = 8
VARIANTS = [{'e': 0}]


def solve(e=20):
    # with the horizontal sides: the leaning line and the left or the right side; the left one is lost at the corner
    flat = (1 if e > 0 else 0) + 1
    # two vertical lines, the slanted line and the upper or the lower side
    return flat + 3 * 2


def check(e=20):
    lines = (((0, 0), (100, 0)), ((0, 100), (100, 100)), ((0, 0), (0, 100)), ((100, 0), (100, 100)), ((80, 0), (80, 100)), ((e, 0), (80, 100)), ((0, 50), (100, 20)))
    cross = lambda u, v: u[0] * v[1] - u[1] * v[0]
    way = lambda s: (s[1][0] - s[0][0], s[1][1] - s[0][1])
    def meet(s, t):                              # common point of two segments
        u, v = way(s), way(t)
        d = cross(u, v)
        if d == 0:
            return None
        w = (t[0][0] - s[0][0], t[0][1] - s[0][1])
        a, b = Fraction(cross(w, v), d), Fraction(cross(w, u), d)
        return (s[0][0] + a * u[0], s[0][1] + a * u[1]) if 0 <= a <= 1 and 0 <= b <= 1 else None
    n = 0
    for s in combinations(lines, 4):
        for c in ((0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)):
            k = [s[i] for i in c]
            p = [meet(k[i - 1], k[i]) for i in range(4)]
            if None in p or len(set(p)) < 4:
                continue
            turn = [cross((p[i - 1][0] - p[i - 2][0], p[i - 1][1] - p[i - 2][1]), (p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1])) for i in range(4)]
            convex = all(v > 0 for v in turn) or all(v < 0 for v in turn)
            n += convex and (cross(way(k[0]), way(k[2])) == 0) != (cross(way(k[1]), way(k[3])) == 0)
    return n

