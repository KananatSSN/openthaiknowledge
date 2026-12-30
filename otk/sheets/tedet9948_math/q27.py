"""ข้อ 27 — 3π + 3√2π + 3π.

``check`` rolls the square and measures the way of B; s is the side 6."""
from math import pi, sqrt

PARAMS = {'s': 6}
ANSWER = 9
VARIANTS = [{'s': 10}]


def solve(s=6):
    return s + s // 2


def check(s=6):
    pts = {'A': s * 1j, 'B': 0j, 'C': s + 0j, 'D': s + s * 1j}
    way = 0.0
    for pin in 'CDAB':
        c = pts[pin]
        way += abs(pts['B'] - c) * pi / 2
        pts = {k: c + (p - c) * -1j for k, p in pts.items()}
    out = [a + b for a in range(1, 40) for b in range(1, 40) if abs((a + b * sqrt(2)) * pi - way) < 1e-9]
    return out[0] if len(out) == 1 else None

