"""ข้อ 12 — Four with the line and one between the rays.

``check`` uses vectors; a and b are the directions of the two rays on the right."""
from itertools import combinations
from math import atan2, degrees

PARAMS = {'a': (3, 7), 'b': (1, 1)}
ANSWER = 5
VARIANTS = [{'a': (7, 3), 'b': (1, 0)}]


def solve(a=(3, 7), b=(1, 1)):
    # the rays on the left are the ones on the right after a quarter turn
    rays = {(1, 0), (-1, 0), a, b, (-a[1], a[0]), (-b[1], b[0])}
    return sum(u * x + v * y < 0 and u * y != v * x for (u, v), (x, y) in combinations(sorted(rays), 2))


def check(a=(3, 7), b=(1, 1)):
    right = [degrees(atan2(y, x)) for x, y in (a, b)]
    way = sorted({0, 180} | {round(t, 6) for t in right} | {round(90 + t, 6) for t in right})
    count = 0
    for k, u in enumerate(way):
        for v in way[k + 1:]:
            count += 90 + 1e-5 < v - u < 180 - 1e-5
    return count

