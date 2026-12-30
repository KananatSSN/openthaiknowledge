"""ข้อ 26 — Three level pairs, four upright ones and one for each diagonal direction.

``check`` compares the segments two by two; h is the number of rows."""
from itertools import combinations

PARAMS = {'h': 3}
ANSWER = 9
VARIANTS = [{'h': 4}]


def solve(h=3):
    level = h * (h - 1) // 2
    upright = (h - 1) ** 2
    slanting = sum(2 * ((h - k) * (h - k - 1) // 2) for k in range(1, h))
    return level + upright + slanting


def check(h=3):
    dots = [(x, y) for x in range(2) for y in range(h)]
    seg = [(p, r) for p, r in combinations(dots, 2) if p[0] != r[0] or abs(p[1] - r[1]) == 1]
    cross = lambda a, b, c, d: (b[0] - a[0]) * (d[1] - c[1]) - (b[1] - a[1]) * (d[0] - c[0])
    return sum(cross(*s, *t) == 0 and cross(*s, s[0], t[0]) != 0 for s, t in combinations(seg, 2))

