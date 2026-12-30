"""ข้อ 6 — 6 lines and 12 rays.

``check`` collects lines and rays from coordinates; p lists the points."""
from math import gcd

PARAMS = {'p': ((0, 9), (0, 0), (10, 2), (9, 9))}
ANSWER = 18
VARIANTS = [{'p': ((0, 9), (0, 0), (10, 2), (9, 9), (5, 4))}]


def solve(p=((0, 9), (0, 0), (10, 2), (9, 9))):
    n = len(p)
    return 3 * n * (n - 1) // 2


def check(p=((0, 9), (0, 0), (10, 2), (9, 9))):
    lines, rays = set(), set()
    for x, y in p:
        for u, v in p:
            if (x, y) != (u, v):
                g = gcd(u - x, v - y)
                way = ((u - x) // g, (v - y) // g)
                rays.add((x, y, way))
                turn = max(way, (-way[0], -way[1]))
                lines.add((turn, turn[0] * y - turn[1] * x))
    return len(lines) + len(rays)

