"""ข้อ 54 — OP = 1/sin x and RQ = (1 − cos x)/sin x, so the area is (2 − cos x)/(2 sin x), here evaluated at x = 60°.

``check`` places the tangent at M in coordinates."""
from math import cos, pi, sin

PARAMS = {'deg': 60}
ANSWER = 3 ** 0.5 / 2
VARIANTS = [{'deg': 45}]


def solve(deg=60):
    x = deg * pi / 180
    return (2 - cos(x)) / (2 * sin(x))


def check(deg=60):
    # OM makes 90° − x with OP; the tangent is X·cos φ + Y·sin φ = 1
    phi = (90 - deg) * pi / 180
    p, q = 1 / cos(phi), (1 - sin(phi)) / cos(phi)
    return (p + q) / 2
