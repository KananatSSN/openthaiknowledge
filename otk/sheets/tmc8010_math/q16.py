"""ข้อ 16 — x² − 2x − 3 = −x² − 2x + 3 gives x = ±√3, y = ∓2√3: AB = √(12 + 48) = √60.

``check`` finds the points by bisection; a is the 3 in x − 3 and 3 + x."""
from math import hypot, sqrt

PARAMS = {'a': 3}
ANSWER = 60 ** 0.5
VARIANTS = [{'a': 5}]


def solve(a=3):
    # x² = a, slope −(a − 1)
    return 2 * sqrt(a) * sqrt(1 + (a - 1) ** 2)


def check(a=3):
    def f(x):
        return (x + 1) * (x - a)

    def g(x):
        return (1 - x) * (a + x)
    pts = []
    for lo, hi in ((-20.0, 0.0), (0.0, 20.0)):
        up = f(hi) > g(hi)
        for _ in range(200):
            x = (lo + hi) / 2
            lo, hi = (lo, x) if (f(x) > g(x)) == up else (x, hi)
        pts.append((lo, f(lo)))
    return hypot(pts[0][0] - pts[1][0], pts[0][1] - pts[1][1])
