"""ข้อ 3 — 2a = 10 and the foci are 2c = 8 apart, so e = c/a = 4/5 = 0.8.

Foci (x0, y1), (x0, y2) and PF₁ + PF₂ = s. ``check`` walks along the focal axis and across it, bisecting for the
points where the distance sum is s, and reads e = √(1 − b²/a²) from those semi-axes."""
import math

PARAMS = {'x0': 2, 'y1': 1, 'y2': 9, 's': 10}
ANSWER = 0.8
TOL = 1e-9
VARIANTS = [{'s': 12}, {'y2': 5}, {'y1': -3, 's': 20}]


def solve(x0=2, y1=1, y2=9, s=10):
    c, a = abs(y2 - y1) / 2, s / 2
    return c / a if c < a else None


def check(x0=2, y1=1, y2=9, s=10):
    my = (y1 + y2) / 2
    dist = lambda x, y: math.hypot(x - x0, y - y1) + math.hypot(x - x0, y - y2)
    if dist(x0, my) >= s:
        return None

    def reach(dx, dy):
        lo, hi = 0.0, 1.0
        while dist(x0 + hi * dx, my + hi * dy) < s:
            hi *= 2
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if dist(x0 + mid * dx, my + mid * dy) < s else (lo, mid)
        return (lo + hi) / 2

    a, b = reach(0, 1), reach(1, 0)
    return math.sqrt(1 - b * b / (a * a))
