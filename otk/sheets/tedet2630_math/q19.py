"""ข้อ 19 — The two triangles make a star: six points outside and two hexagons.

``check`` cuts the star along its lines; n is the number of sides of the sheets."""
from math import cos, pi, sin

PARAMS = {'n': 3}
ANSWER = 8
VARIANTS = [{'n': 4}]


def solve(n=3):
    return 2 * n + 2


def check(n=3):
    # walk around the first sheet in small steps and count where it enters or leaves the second one
    r = cos(pi / n)
    def inside(x, y):
        return all(x * cos(pi / n * (2 * k)) + y * sin(pi / n * (2 * k)) < r for k in range(n))
    pts = []
    for k in range(n):
        a, b = 2 * pi * k / n, 2 * pi * (k + 1) / n
        pts += [(cos(a) + (cos(b) - cos(a)) * (t + 0.5) / 97, sin(a) + (sin(b) - sin(a)) * (t + 0.5) / 97) for t in range(97)]
    state = [inside(x, y) for x, y in pts]
    crossings = sum(state[i] != state[i - 1] for i in range(len(state)))
    return crossings + 2                         # one piece outside per crossing, and both middle parts

