"""ข้อ 5 — The left crease makes 60° with the edge, so the folded angle at Y is 2 · 30° = 60°; the right one is 2 · 20° = 40°, and 80° are left.

``check`` reflects the corners in the creases; left and right are the marked angles."""
from math import atan2, cos, degrees, radians, sin, tan

PARAMS = {'left': 60, 'right': 20}
ANSWER = 80
TOL = 1e-6
VARIANTS = [{'left': 70, 'right': 20}]


def solve(left=60, right=20):
    return 180 - 2 * (90 - (180 - left) / 2) - 2 * right


def check(left=60, right=20):
    # Y = (0, 0); the crease starts at P = (−3, h) on the left edge; PX makes the angle left with the upward edge
    lo, hi = 0.01, 60.0
    def direction(h):
        t = 2 * atan2(h, -3)                                # corner (−3, 0) reflected in the line YP
        x, y = -3 * cos(t), -3 * sin(t)
        return x, y, degrees(atan2(x + 3, y - h))           # angle from the upward edge
    for _ in range(200):
        h = (lo + hi) / 2
        lo, hi = (h, hi) if direction(h)[2] < left else (lo, h)
    x, y, _ = direction(lo)
    q = 3 * tan(radians(right))
    t = 2 * atan2(q, 3)
    return degrees(atan2(y, x) - atan2(3 * sin(t), 3 * cos(t)))

