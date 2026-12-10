"""ข้อ 6 — ภาพฉายบนระนาบ xy ของทรงสี่หน้ายอด (0,0,0), (1,0,0), (1,1,0), (1,1,h) (h = 1).

The solid is 0 ≤ z ≤ h y ≤ h x ≤ h (0 ≤ y ≤ x ≤ 1); its shadow is 0 ≤ y ≤ 1, y ≤ x ≤ 1.
The answer encodes the option as (outer variable, outer range, inner lower, inner upper):
("y", (0, 1), "y", 1).

``check`` samples the solid by barycentric membership and reads the shadow's outer range
and, at a fixed y, the extremes of x.
"""

from ._tetra import inside

PARAMS = {"h": 1.0}
ANSWER = ("y", (0.0, 1.0), "y", 1.0)
VARIANTS = [{"h": 2.0}, {"h": 0.5}, {"h": 3.0}]
TOL = 1e-6


def solve(h=1.0):
    return ("y", (0.0, 1.0), "y", 1.0)


def check(h=1.0):
    n = 40
    pts = [(i / n, j / n) for i in range(n + 1) for j in range(n + 1)
           if any(inside(h, i / n, j / n, h * k / n) for k in range(n + 1))]
    ys = [y for _, y in pts]
    y0 = 0.5
    xs = [x for x, y in pts if y == y0]
    lower = min(xs)
    return ("y", (min(ys), max(ys)), "y" if abs(lower - y0) < 1e-9 else lower, max(xs))
