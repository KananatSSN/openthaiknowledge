"""ข้อ 21 — E, A and C.

``check`` mirrors with coordinates; n is the number of corners."""
from math import cos, dist, pi, sin

PARAMS = {'n': 6}
ANSWER = 3
VARIANTS = [{'n': 8}]


def solve(n=6):
    # a flip over side k sends corner j to corner 2k + 1 − j
    return len({(2 * k + 1) % n for k in range(n)})


def check(n=6):
    corner = [(cos(2 * pi * k / n), sin(2 * pi * k / n)) for k in range(n)]
    found = set()
    for k in range(n):
        (a, b), (c, d) = corner[k], corner[(k + 1) % n]
        u, v = c - a, d - b
        for j, (x, y) in enumerate(corner):
            # mirror in the line through the centre along the side
            t = 2 * (x * u + y * v) / (u * u + v * v)
            if dist((t * u - x, t * v - y), corner[0]) < 1e-9:
                found.add(j)
    return len(found)

