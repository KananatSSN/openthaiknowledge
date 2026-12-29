"""ข้อ 23 — Perpendicular to (−1, 1) means along ±(1, 1); 45° from j picks 3i + 3j.

``check`` tests length, angle and right angle for the options."""
from math import acos, hypot, pi, sqrt

PARAMS = {'deg': 45}
ANSWER = '2'
VARIANTS = [{'deg': 135}]


def solve(deg=45):
    return {45: '2', 135: '3'}[deg]


def check(deg=45):
    ok = [str(i) for i, (x, y) in enumerate(((-3, 3), (3, 3), (-3, -3)), 1)
          if abs(hypot(x, y) - 3 * sqrt(2)) < 1e-9 and x == y and abs(acos(y / hypot(x, y)) * 180 / pi - deg) < 1e-9]
    return ', '.join(ok) or '4'
