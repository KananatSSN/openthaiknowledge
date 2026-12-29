"""ข้อ 19 — the foci (−2 ± √2, 1) lie right above C and D (−2 ± √2, 0): a rectangle of area 2√2.

``check`` works from the coordinates, with the shoelace rule for the area."""
from math import hypot, sqrt

PARAMS = {'area': 4 * sqrt(2)}
ANSWER = 'ก'
VARIANTS = [{'area': 2 * sqrt(2)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(area=4 * sqrt(2)):
    return _label(True, abs(2 * sqrt(2) * 1 - area) < 1e-9)


def check(area=4 * sqrt(2)):
    # the axis crossings of x² + 4x + 2 = 0, then the foci from the sum of distances 4
    lo, hi = 0.0, 4.0                           # half the distance between the foci
    for _ in range(200):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if hypot(sqrt(2) + d, 1) + hypot(sqrt(2) - d, 1) < 4 else (lo, d)
    x = [-2 - sqrt(2), -2 + sqrt(2)]
    A, B, C, D = (-2 - d, 1), (-2 + d, 1), (x[1], 0), (x[0], 0)
    pts = [A, B, C, D]
    sides = [(q[0] - p[0], q[1] - p[1]) for p, q in zip(pts, pts[1:] + pts[:1])]
    right = all(abs(u[0] * v[0] + u[1] * v[1]) < 1e-6 for u, v in zip(sides, sides[1:]))
    size = abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2
    return _label(right, abs(size - area) < 1e-6)
