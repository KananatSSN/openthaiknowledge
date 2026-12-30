"""ข้อ 4 — BD = 39, CE = 24 and the area is 24 · 36/2 = 432.

``check`` uses coordinates and the shoelace formula; b is BC."""
from math import hypot

PARAMS = {'b': 15}
ANSWER = 432
VARIANTS = [{'b': 27}]


def solve(b=15):
    return 18 * ((36 * 36 + b * b) ** 0.5 - b)


def check(b=15):
    # A = (0, 0), B = (36, 0), C = (36, b), D = (0, b)
    e = hypot(36, b)
    pts = [(36, b), (0, b), (36, e)]
    return abs(sum(p * s - q * r for (p, q), (r, s) in zip(pts, pts[1:] + pts[:1]))) / 2
