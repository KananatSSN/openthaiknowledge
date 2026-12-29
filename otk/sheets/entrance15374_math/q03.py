"""ข้อ 3 — ℓ₁ is 4x − 3y + 17 = 0; its distance from (3, −2) is |12 + 6 + 17|/5 = 7.

``check`` divides the area of the parallelogram on the two points by its base."""
from math import hypot

PARAMS = {'p': (-2, 3), 'q': (1, 7), 'r': (3, -2)}
ANSWER = 7
VARIANTS = [{'r': (0, 9)}, {'q': (2, 6)}]


def solve(p=(-2, 3), q=(1, 7), r=(3, -2)):
    a, b = q[1] - p[1], p[0] - q[0]
    return abs(a * r[0] + b * r[1] - a * p[0] - b * p[1]) / hypot(a, b)


def check(p=(-2, 3), q=(1, 7), r=(3, -2)):
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = ((r[0] - p[0]) * dx + (r[1] - p[1]) * dy) / (dx * dx + dy * dy)
    return hypot(r[0] - p[0] - t * dx, r[1] - p[1] - t * dy)
