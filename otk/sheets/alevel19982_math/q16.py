"""ข้อ 16 — CA = (−1, −1, 0) and CE = (−1, 0, 2), so cos θ = 1/(√2·√5) and sec θ = √10.

The box is dx by dy by h. ``check`` uses the sides of triangle ACE."""
import math

PARAMS = {'dx': 1, 'dy': 1, 'h': 2}
ANSWER = math.sqrt(10)
VARIANTS = [{'h': 3}, {'dx': 2}, {'dy': 3, 'h': 1}]


def solve(dx=1, dy=1, h=2):
    return math.hypot(dx, dy) * math.hypot(dx, h) / dx ** 2


def check(dx=1, dy=1, h=2):
    A, C, E = (0, 1, 0), (dx, 1 + dy, 0), (0, 1 + dy, h)
    ca, ce, ae = math.dist(C, A), math.dist(C, E), math.dist(A, E)
    return 2 * ca * ce / (ca * ca + ce * ce - ae * ae)
