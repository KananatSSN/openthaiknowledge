"""ข้อ 22 — y = ax² − 9 cuts the x-axis at ±3/√a, and the region has area (2/3)·base·height = 36/√a = 9,
so a = 16: y = 16x² − 9.

The answer is a in y = ax² − h. ``check`` bisects on a, integrating the area by Simpson's rule."""

PARAMS = {'h': 9, 'area': 9}
ANSWER = 16
TOL = 1e-7
VARIANTS = [{'area': 36}, {'h': 4, 'area': 8}, {'h': 1, 'area': 2}]


def solve(h=9, area=9):
    return 16 * h ** 3 / (9 * area * area)


def _area(a, h):
    r = (h / a) ** 0.5
    n, w = 2000, 2 * r / 2000
    f = lambda x: h - a * x * x
    s = f(-r) + f(r) + sum((4 if i % 2 else 2) * f(-r + i * w) for i in range(1, n))
    return s * w / 3


def check(h=9, area=9):
    lo, hi = 1e-6, 1e6                       # the area falls as a grows
    for _ in range(200):
        mid = (lo * hi) ** 0.5
        lo, hi = (mid, hi) if _area(mid, h) > area else (lo, mid)
    return lo
