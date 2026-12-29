"""ข้อ 9 — ½bc sin 60° = (√3/4)p² gives bc = p², and b² + c² − a² = 2bc cos 60° = p².

``check`` tests triangles with bc = p²."""
from math import cos, isclose, radians, sin, sqrt

PARAMS = {'deg': 60}
ANSWER = '5'
VARIANTS = [{'deg': 30}]


def solve(deg=60):
    return '5' if deg == 60 else 'ไม่มี'


def check(deg=60):
    t, p = radians(deg), 2.0
    good = [True] * 5
    for b in (1, 2, 5):
        c = sqrt(3) / 4 * p * p / (b * sin(t) / 2)
        a2 = b * b + c * c - 2 * b * c * cos(t)
        area = b * c * sin(t) / 2
        v = (isclose(b, c) and isclose(a2, b * b), isclose(area, sqrt(3) / 8 * p * p), isclose(b * c, p * p / 2),
             isclose(b * b + c * c - a2, 2 * b * c), isclose(b * b + c * c - a2, p * p))
        good = [g and x for g, x in zip(good, v)]
    return ', '.join(str(i) for i, g in enumerate(good, 1) if g) or 'ไม่มี'
