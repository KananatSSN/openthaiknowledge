"""ข้อ 20 — 40 sides are 120 cm, and the other parts have 32 sides.

``check`` walks round every part; t is the sum for the dark parts."""
from itertools import product

PARAMS = {'t': 120}
ANSWER = 96
VARIANTS = [{'t': 160}]


def solve(t=120):
    p = [[2 * (a + b) for a in (1, 2, 3)] for b in (1, 2, 3)]
    dark = sum(p[i][j] for i in range(3) for j in range(3) if (i + j) % 2 == 0)
    return t * (sum(map(sum, p)) - dark) // dark


def check(t=120):
    zone = (0, 1, 1, 2, 2, 2)
    edge = [0, 0]                         # dark and light
    for x, y in product(range(6), repeat=2):
        here = (zone[x], zone[y])
        for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            u, v = x + i, y + j
            if not (0 <= u < 6 and 0 <= v < 6 and (zone[u], zone[v]) == here):
                edge[sum(here) % 2] += 1
    return t * edge[1] / edge[0]

