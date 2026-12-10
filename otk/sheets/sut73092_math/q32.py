"""ข้อ 32–34 — ทรงสี่หน้ายอด (0,0,0), (0,1,0), (1,1,0), (0,1,h) (h = 1). ข้อ 32: ภาพฉายบนระนาบ xy.

The solid is 0 ≤ x ≤ y ≤ 1, 0 ≤ z ≤ h(y − x); its shadow is 0 ≤ y ≤ 1, 0 ≤ x ≤ y. The answer is
(outer variable, outer range, inner lower, inner upper) = ("y", (0, 1), 0, "y"). ``check`` samples the
solid by barycentric membership.
"""

from ._tetra import inside

PARAMS = {"h": 1.0}
ANSWER = ("y", (0.0, 1.0), 0.0, "y")
VARIANTS = [{"h": 2.0}, {"h": 0.5}, {"h": 3.0}]
TOL = 1e-6


def solve(h=1.0):
    return ("y", (0.0, 1.0), 0.0, "y")


def check(h=1.0):
    n = 40
    pts = [(i / n, j / n) for i in range(n + 1) for j in range(n + 1)
           if any(inside(h, i / n, j / n, h * k / n) for k in range(n + 1))]
    ys = [y for _, y in pts]
    y0 = 0.5
    xs = [x for x, y in pts if y == y0]
    return ("y", (min(ys), max(ys)), min(xs), "y" if abs(max(xs) - y0) < 1e-9 else max(xs))
