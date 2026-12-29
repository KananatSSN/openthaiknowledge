"""ข้อ 22 — the long axis is the Y axis, so b = a√3, and a² = 225/52: 4a² = 225/13.

``check`` walks round the ellipse to the 30° point."""
from math import atan, cos, pi, sin, sqrt

PARAMS = {'deg': 30}
ANSWER = 17.307692307692307
VARIANTS = [{'deg': 60}, {'deg': 45}]


def solve(deg=30):
    s, c = sin(deg * pi / 180) ** 2, cos(deg * pi / 180) ** 2
    return 1 / (s / 9 + c / 25)


def check(deg=30):
    lo, hi = 1e-9, pi / 2 - 1e-9
    for _ in range(200):
        t = (lo + hi) / 2                       # (3 cos t, 5 sin t); its angle from the Y axis falls as t grows
        lo, hi = (t, hi) if atan(3 * cos(t) / (5 * sin(t))) > deg * pi / 180 else (lo, t)
    return sqrt((3 * cos(lo)) ** 2 + (5 * sin(lo)) ** 2) ** 2
