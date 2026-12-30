"""ข้อ 18 — A trapezoid with bases 60, 80 and height 20√3, less a right triangle with legs 30 and 10√3: 1250√3 ≈ 2165.

``check`` walks round the pentagon by its angles; c is the side AB."""
from math import cos, radians, sin, sqrt

PARAMS = {'c': 60}
ANSWER = 1250 * 3 ** 0.5
VARIANTS = [{'c': 70}]


def solve(c=60):
    x = c + 20 - 50
    return (2 * c + 20) / 2 * 20 * sqrt(3) - x * x / sqrt(3) / 2


def check(c=60):
    pts, heading = [(0.0, 0.0), (float(c), 0.0)], 0
    for inner, length in ((120, 40), (60, 50)):
        heading += 180 - inner
        x, y = pts[-1]
        pts.append((x + length * cos(radians(heading)), y + length * sin(radians(heading))))
    heading += 180 - 150
    # E lies on the line x = 0 because the angle at A is right
    x, y = pts[-1]
    t = -x / cos(radians(heading))
    assert t > 0
    pts.append((0.0, y + t * sin(radians(heading))))
    return abs(sum(a * d - b * c2 for (a, b), (c2, d) in zip(pts, pts[1:] + pts[:1]))) / 2
