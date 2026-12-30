"""ข้อ 26 — With the side s the nonagon is 21/4 · √3 s² = 84√3, so s = 4; G, E and M are 8 from the common point and GEM has the area 48√3: 51.

``check`` finds the areas with coordinates; k is the 84."""
from math import cos, pi, sin, sqrt

PARAMS = {'k': 84}
ANSWER = 51
VARIANTS = [{'k': 21}]


def solve(k=84):
    s2 = k * 4 // 21
    return 3 * s2 + 3


def check(k=84):
    def area(pts):
        return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2
    corners, tips = [], []
    for t in (90, 210, 330):
        cx, cy = cos(t * pi / 180), sin(t * pi / 180)
        ring = [(cx + cos((t + d) * pi / 180), cy + sin((t + d) * pi / 180)) for d in (-60, 0, 60)]
        corners += ring
        tips.append(ring[1])
    size = area(tips) * k * sqrt(3) / area(corners)          # = a√b
    for b in (3, 2, 5, 7, 11, 13):
        a = size / sqrt(b)
        if abs(a - round(a)) < 1e-6:
            return round(a) + b

