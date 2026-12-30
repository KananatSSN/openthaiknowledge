"""ข้อ 26 — Eight with side 1, two larger upright ones and two slanting ones.

``check`` turns every side by 60°; n is the number of points on a side."""
from itertools import combinations

PARAMS = {'n': 3}
ANSWER = 12
VARIANTS = [{'n': 4}]


def solve(n=3):
    far = lambda p, r: (p[0] - r[0]) ** 2 + (p[0] - r[0]) * (p[1] - r[1]) + (p[1] - r[1]) ** 2
    dots = [(a, b) for a in range(n) for b in range(n)]
    return sum(far(p, r) == far(p, s) == far(r, s) for p, r, s in combinations(dots, 3))


def check(n=3):
    dots = {(a, b) for a in range(n) for b in range(n)}
    count = 0
    for a, b in dots:
        for c, d in dots - {(a, b)}:
            u, v = c - a, d - b
            count += (a - v, b + u + v) in dots    # the side turned by 60 degrees
    return count // 3

