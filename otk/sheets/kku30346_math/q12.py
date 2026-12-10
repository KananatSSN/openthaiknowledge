"""ข้อ 12 — a belt round six pulleys of radius 10 on a regular hexagon of side 40: six straight runs of 40 and, in all, one full turn of
arc: 240 + 20π cm.

The answer is the length. ``solve`` adds the straight runs and the turn; ``check`` takes the convex hull of points on the circles and
measures its perimeter."""

PARAMS = {'n': 6, 'side': 40, 'r': 10}
ANSWER = 240 + 20 * 3.141592653589793
VARIANTS = [{'n': 4}, {'r': 5}, {'n': 8, 'side': 30, 'r': 12}]
TOL = 1e-6


def solve(n=6, side=40, r=10):
    import math
    return n * side + 2 * math.pi * r


def check(n=6, side=40, r=10):
    import math
    R = side / (2 * math.sin(math.pi / n))
    pts = []
    for i in range(n):
        cx, cy = R * math.cos(2 * math.pi * i / n), R * math.sin(2 * math.pi * i / n)
        pts += [(cx + r * math.cos(2 * math.pi * k / 20000), cy + r * math.sin(2 * math.pi * k / 20000)) for k in range(20000)]
    pts.sort()

    def half(ps):
        h = []
        for p in ps:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        return h

    hull = half(pts)[:-1] + half(pts[::-1])[:-1]
    return sum(math.dist(hull[i], hull[(i + 1) % len(hull)]) for i in range(len(hull)))
