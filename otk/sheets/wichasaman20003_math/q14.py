"""ข้อ 14 — 256 = 2s²(1 − cos 150°) = s²(2 + √3), so s² = 256(2 − √3) and the area ½s² sin 150° = s²/4 = 64(2 − √3).

The answer is the area. ``check`` places B, C and A (on the perpendicular bisector, by the half-angle) and
uses the shoelace formula."""

import math

PARAMS = {'A': 150, 'a': 16}
ANSWER = 64 * (2 - math.sqrt(3))
VARIANTS = [{'A': 120}, {'A': 90, 'a': 10}, {'A': 30, 'a': 6}]


def solve(A=150, a=16):
    s2 = a * a / (2 * (1 - math.cos(math.radians(A))))
    return 0.5 * s2 * math.sin(math.radians(A))


def check(A=150, a=16):
    h = (a / 2) / math.tan(math.radians(A / 2))
    pts = [(0.0, 0.0), (float(a), 0.0), (a / 2, h)]
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2
