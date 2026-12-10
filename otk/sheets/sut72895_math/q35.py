"""ข้อ 35 — dy/dx ของ y² = x² + sin(xy): with F = y² − x² − sin(xy), dy/dx = −F_x/F_y = (2x + y cos xy)/(2y − x cos xy):
option 1. The answer is the tuple of options that agree at points of the curve.

``solve`` evaluates −F_x/F_y from the hand-derived partials; ``check`` takes F_x, F_y by central differences.
Points of the curve are found by bisection in y for given x.
"""

import math

PARAMS = {"xs": (0.5, 1.0, 1.7)}
ANSWER = (1,)
VARIANTS = [{"xs": (0.3, 2.2)}, {"xs": (1.2, 0.8, 2.5)}, {"xs": (0.9,)}]
OPTIONS = {
    1: lambda x, y: (2 * x + y * math.cos(x * y)) / (2 * y - x * math.cos(x * y)),
    2: lambda x, y: (-2 * x - y * math.cos(x * y)) / (2 * y - x * math.cos(x * y)),
    3: lambda x, y: (2 * x + math.cos(x * y)) / (2 * y - math.cos(x * y)),
    4: lambda x, y: (-2 * x - math.cos(x * y)) / (2 * y + math.cos(x * y)),
    5: lambda x, y: (-2 * x + math.cos(x * y)) / (2 * y + math.cos(x * y)),
}


def _F(x, y):
    return y * y - x * x - math.sin(x * y)


def _on_curve(x):
    lo, hi = x, x + 3.0  # F(x, x) = −sin(x²) ≤ 0 for small x, F grows like y²
    if _F(x, lo) > 0:
        lo = 1e-9
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if _F(x, mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def solve(xs=(0.5, 1.0, 1.7)):
    pts = [(x, _on_curve(x)) for x in xs]
    return tuple(k for k, opt in OPTIONS.items()
                 if all(abs(opt(x, y) - (2 * x + y * math.cos(x * y)) / (2 * y - x * math.cos(x * y))) < 1e-9 for x, y in pts))


def check(xs=(0.5, 1.0, 1.7)):
    pts = [(x, _on_curve(x)) for x in xs]
    h = 1e-6
    out = []
    for k, opt in OPTIONS.items():
        ok = True
        for x, y in pts:
            fx = (_F(x + h, y) - _F(x - h, y)) / (2 * h)
            fy = (_F(x, y + h) - _F(x, y - h)) / (2 * h)
            ok &= abs(opt(x, y) - (-fx / fy)) < 1e-6
        if ok:
            out.append(k)
    return tuple(out)
