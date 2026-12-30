"""ข้อ 16 — (100π − 200) + 200 + (400 − 100π) + (25π − 50).

``check`` adds thin upright strips; s is the 40."""
from math import pi, sqrt

PARAMS = {'s': 40}
ANSWER = 375
VARIANTS = [{'s': 80}]


def solve(s=40):
    r = s // 2
    h = r // 2
    return (-(r * r) // 2 + r * r // 2 + r * r - h * h // 2) + h * h // 4


def check(s=40):
    r, h, n = s / 2, s / 4, 20000
    area = 0.0
    for k in range(n):
        x = r * (k + 0.5) / n
        arc = sqrt(r * r - x * x)
        area += (r + arc - (s - x)) * r / n              # between the arc AP and the diagonal
        area += (r - arc) * r / n                        # under the arc BP
        area += x * r / n                                # triangle HPG
        if x < h:
            top, line = h + sqrt(h * h - x * x), r - x
            area += max(0.0, top - line) * r / n
    return next(a + b for b in range(200) for a in range(0, int(s * s), 50) if abs(a + b * pi - area) < 0.02)

