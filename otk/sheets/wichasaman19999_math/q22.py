"""ข้อ 22 — f = ax² − 9 has roots ±3/√a; the region under the axis has area (2/3)(6/√a)(9) = 36/√a = 18, so a = 4 and
f(2) = 16 − 9 = 7.

The answer is f(x0) for f = ax² − depth with enclosed area A. ``check`` integrates by Simpson's rule and
bisects on a."""

import math

PARAMS = {'depth': 9, 'area': 18, 'x0': 2}
ANSWER = 7
TOL = 1e-6
VARIANTS = [{'x0': 3}, {'area': 36}, {'depth': 4, 'area': 8, 'x0': 1}]


def solve(depth=9, area=18, x0=2):
    # area = (4/3) depth √(depth/a)
    a = depth * (4 * depth / (3 * area)) ** 2
    return a * x0 * x0 - depth


def check(depth=9, area=18, x0=2):
    def enclosed(a):
        r = math.sqrt(depth / a)
        n, h = 2000, 2 * r / 2000
        f = lambda x: depth - a * x * x
        s = f(-r) + f(r) + sum((4 if i % 2 else 2) * f(-r + i * h) for i in range(1, n))
        return s * h / 3
    lo, hi = 1e-6, 1e6                                # area falls as a grows
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if enclosed(mid) > area else (lo, mid)
    return lo * x0 * x0 - depth
