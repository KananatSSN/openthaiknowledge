"""ข้อ 21 — The side is √(3² + 4²) = 5: 2 · 24 + 20 · 10 = 248.

``check`` uses coordinates; h is the height."""
from math import hypot

PARAMS = {'h': 10}
ANSWER = 248
VARIANTS = [{'h': 12}]


def solve(h=10):
    return 48 + 20 * h


def check(h=10):
    pts = [(3, 0), (0, 4), (-3, 0), (0, -4)]
    pairs = list(zip(pts, pts[1:] + pts[:1]))
    base = abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in pairs)) / 2
    return 2 * base + h * sum(hypot(a[0] - b[0], a[1] - b[1]) for a, b in pairs)

