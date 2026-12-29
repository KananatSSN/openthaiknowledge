"""ข้อ 19 — AB = AC/2 and AD = 3AC/4, so sin(ADB) = 2/3 = sin θ and cos² θ = 5/9.

``check`` places B at the origin and measures the angle at D."""
from math import cos, pi, sin, sqrt

PARAMS = {'p': 3, 'q': 4, 'deg': 30}
ANSWER = 0.5555555555555556
VARIANTS = [{'p': 5, 'q': 6}, {'p': 4, 'q': 5, 'deg': 45}]


def solve(p=3, q=4, deg=30):
    return 1 - (sin(deg * pi / 180) * q / p) ** 2


def check(p=3, q=4, deg=30):
    ab, bc = q * sin(deg * pi / 180), q * cos(deg * pi / 180)
    d = sqrt(p * p - ab * ab)           # D = (d, 0), A = (0, ab), C = (bc, 0)
    assert 0 < d < bc
    ux, uy, vx = -d, ab, bc - d
    return (ux * vx) ** 2 / ((ux * ux + uy * uy) * vx * vx)
