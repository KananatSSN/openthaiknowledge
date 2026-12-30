"""ข้อ 8 — All but the cone and the pyramid on a hexagon.

``check`` looks for a rectangle among the outlines of the solids from the main directions; n is the number of sides of the base of the first pyramid."""
from math import cos, pi, radians, sin

PARAMS = {'n': 4}
ANSWER = 7
VARIANTS = [{'n': 5}]


def solve(n=4):
    kinds = ['prism', 'pyramid4' if n == 4 else 'pyramid', 'prism', 'cone', 'cylinder', 'pyramid', 'prism', 'octahedron', 'prism']
    return sum(k in ('prism', 'pyramid4', 'cylinder', 'octahedron') for k in kinds)


def check(n=4):
    ring = lambda k, z: [(cos(2 * pi * i / k), sin(2 * pi * i / k), z) for i in range(k)]
    solids = [ring(4, 0) + ring(4, 1), ring(n, 0) + [(0, 0, 2)], ring(5, 0) + ring(5, 2), ring(60, 0) + [(0, 0, 2)],
              ring(60, 0) + ring(60, 2), ring(6, 0) + [(0, 0, 2)], ring(3, 0) + ring(3, 2), ring(4, 0) + [(0, 0, 1), (0, 0, -1)], ring(4, 0) + ring(4, 3)]
    def hull(P):
        P = sorted({(round(x, 7), round(y, 7)) for x, y in P})
        turn = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
        ends = []
        for Q in (P, P[::-1]):
            part = []
            for p in Q:
                while len(part) > 1 and turn(part[-2], part[-1], p) < 1e-5:
                    part.pop()
                part.append(p)
            ends += part[:-1]
        return ends
    def rectangle(P):
        if len(P) != 4:
            return False
        a, b, c, d = (complex(*p) for p in P)
        return abs(a + c - b - d) < 1e-5 and abs(abs(a - c) - abs(b - d)) < 1e-5
    count = 0
    for V in solids:
        from_above = rectangle(hull([(x, y) for x, y, _ in V]))
        count += from_above or any(rectangle(hull([(x * cos(t) + y * sin(t), z) for x, y, z in V])) for t in (radians(5 * k) for k in range(36)))
    return count

