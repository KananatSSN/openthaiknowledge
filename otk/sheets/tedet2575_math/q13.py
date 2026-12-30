"""ข้อ 13 — Eight times the edge of 10 cm and four times the diagonal 5 cm.

``check`` walks round the net point by point; b lists the edges."""
from itertools import permutations
from math import dist, isqrt, sqrt

PARAMS = {'b': (3, 4, 10)}
ANSWER = 100
VARIANTS = [{'b': (5, 12, 14)}]


def solve(b=(3, 4, 10)):
    x, y, h = b
    return max(8 * h + 4 * isqrt(x * x + y * y), 8 * x + 4 * sqrt(h * h + y * y), 8 * y + 4 * sqrt(h * h + x * x))


def check(b=(3, 4, 10)):
    best = 0.0
    for x, y, h in permutations(b):
        # base x times y in the middle; on each side a wall h high with a triangle from the cut face
        p = [(0, 0), (0, -h), (x / 2, -h - y / 2), (x, -h), (x, 0), (x + h, 0), (x + h + x / 2, y / 2), (x + h, y),
             (x, y), (x, y + h), (x / 2, y + h + y / 2), (0, y + h), (0, y), (-h, y), (-h - x / 2, y / 2), (-h, 0)]
        best = max(best, sum(dist(s, t) for s, t in zip(p, p[1:] + p[:1])))
    return round(best, 9)

