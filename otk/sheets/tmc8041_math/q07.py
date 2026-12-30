"""ข้อ 7 — The conjugate axis ends at (3, −3 ± √5) and the Y axis is cut at −1/2 and −11/2: a trapezoid of area 3(5 + 2√5)/2.

``check`` uses the four corners in order; k is the constant 11."""
from math import sqrt

PARAMS = {'k': 11}
ANSWER = 3 * (5 + 2 * 5 ** 0.5) / 2
VARIANTS = [{'k': 20}]


def solve(k=11):
    # 5(x − 3)² − 4(y + 3)² = 9 + k
    return 3 / 2 * (2 * sqrt((9 + k) / 4) + sqrt(576 - 16 * k) / 4)


def check(k=11):
    # centre from the zeros of the derivatives, conjugate half-axis from the equation
    cx, cy = 30 / 10, -24 / 8
    b2 = (5 * cx * cx - 4 * cy * cy - 30 * cx - 24 * cy - k) / -4
    root = sqrt(24 * 24 - 16 * k)
    pts = [(cx, cy - sqrt(b2)), (cx, cy + sqrt(b2)), (0, (-24 + root) / 8), (0, (-24 - root) / 8)]
    return abs(sum(a * d - b * c for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]))) / 2
