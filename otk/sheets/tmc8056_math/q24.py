"""ข้อ 24 — The centres form a regular octagon with the side 1 + √2; taking away 3/8 of every tile leaves 8 + 4√2.

``check`` walks along the inner boundary, two sides of each tile, and uses the shoelace formula; a is the side."""
from math import cos, pi, sin, sqrt

PARAMS = {'a': 1}
ANSWER = 8 + 4 * 2 ** 0.5
VARIANTS = [{'a': 2}]


def solve(a=1):
    w = 1 + sqrt(2)
    return a * a * (2 * w * w * w - 8 * 3 / 8 * 2 * w)


def check(a=1):
    # corners of the star: −45° at the free corner of a tile, then +90° where two tiles meet
    pts, x, y, h = [], 0.0, 0.0, 0.0
    for _ in range(8):
        for turn in (-45, 90):
            pts.append((x, y))
            x, y = x + a * cos(h * pi / 180), y + a * sin(h * pi / 180)
            h += turn
    assert abs(x) + abs(y) < 1e-9
    return abs(sum(p * s - q * r for (p, q), (r, s) in zip(pts, pts[1:] + pts[:1]))) / 2
