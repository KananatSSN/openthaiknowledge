"""ข้อ 25 — A trapezoid of area 1400√3 less a right triangle with legs 30 and 30: 1400√3 − 450 ≈ 1974.9, so 1975.

``check`` walks round the pentagon by its angles; c is the side AB."""
from math import cos, radians, sin, sqrt

PARAMS = {'c': 60}
ANSWER = 1975
VARIANTS = [{'c': 50}]


def solve(c=60):
    x = c + 20 - 50
    return round((2 * c + 20) / 2 * 20 * sqrt(3) - x * x / 2)


def check(c=60):
    pts, heading = [(0.0, 0.0), (float(c), 0.0)], 0
    for inner, length in ((120, 40), (60, 50)):
        heading += 180 - inner
        x, y = pts[-1]
        pts.append((x + length * cos(radians(heading)), y + length * sin(radians(heading))))
    heading += 180 - 135
    x, y = pts[-1]
    t = -x / cos(radians(heading))                    # E is on the line x = 0
    assert t > 0
    pts.append((0.0, y + t * sin(radians(heading))))
    return round(abs(sum(a * d - b * e for (a, b), (e, d) in zip(pts, pts[1:] + pts[:1]))) / 2)
