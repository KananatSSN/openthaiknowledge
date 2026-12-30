"""ข้อ 25 — In the net the way is a straight line; similar triangles give AF = 24.

``check`` searches the shortest way on a fine scale; e is BE."""
from math import sqrt

PARAMS = {'e': 30}
ANSWER = 16
VARIANTS = [{'e': 16}]


def solve(e=30):
    # fan around A: B at 0, C at 60, D at 120, B again at 180 degrees
    x = 40 - e / 2
    y = e * sqrt(3) / 2
    m = y / (x + 40)                         # the line from the second B to E
    return round(40 - 2 * 40 * m / (sqrt(3) - m), 9)


def check(e=30):
    # distances from A along the edges, by the law of cosines with 60 degrees
    def side(u, v):
        return sqrt(u * u + v * v - u * v)
    best = min((side(40 - e, 40 - f) + side(f, g) + side(g, 40), f) for f in range(41) for g in range(41))
    return 40 - best[1]

