"""ข้อ 17 — PM + PN = 14 and PM² + PN² = 100, so PM · PN = 48; P₁MP₃N is a rectangle with this area.

``check`` finds the common points with coordinates; major is the length of the major axis."""
from math import sqrt

PARAMS = {'major': 14}
ANSWER = 48
VARIANTS = [{'major': 12}]


def solve(major=14):
    return (major * major - 100) / 2


def check(major=14):
    a2 = major * major / 4
    b2 = a2 - 25
    # x² + y² = 25 and x²/a2 + y²/b2 = 1
    y2 = (1 - 25 / a2) / (1 / b2 - 1 / a2)
    x, y = sqrt(25 - y2), sqrt(y2)
    pts = [(x, y), (-5, 0), (-x, -y), (5, 0)]
    return round(abs(sum(a * d - b * c for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]))) / 2, 9)
