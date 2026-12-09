"""ข้อ 4 — กราฟของ y = m x (x < a), −x² + c (x ≥ a) (m = 3, a = −2, c = 3): the line ends at an open dot (a, m a) = (−2, −6);
the parabola starts at the closed dot (a, c − a²) = (−2, −1), peaks at (0, 3) and crosses the x-axis at x = √3 (−√3 lies
to the right of −2 too).

The answer is (open dot height, closed dot height, vertex, x-intercepts) = (−6, −1, (0, 3), (−√3, √3)). ``check`` evaluates
the pieces and finds sign changes by bisection.
"""

import math

PARAMS = {"m": 3.0, "a": -2.0, "c": 3.0}
ANSWER = (-6.0, -1.0, (0.0, 3.0), (-math.sqrt(3), math.sqrt(3)))
VARIANTS = [{"m": 1.0}, {"c": 1.0}, {"a": -3.0, "c": 4.0}]
TOL = 1e-8
NOTE = "A sketch; recorded as the key features the item names (intercepts, vertex, corner or jump)."


def solve(m=3.0, a=-2.0, c=3.0):
    roots = [r for r in (-math.sqrt(c), math.sqrt(c)) if r >= a]   # the line m x (x < a < 0) has no root
    return (m * a, c - a * a, (0.0, c), tuple(roots))


def check(m=3.0, a=-2.0, c=3.0):
    def y(x):
        return m * x if x < a else -x * x + c

    grid = [a + i * 0.00937 for i in range(1, 2200)]
    roots = []
    for lo, hi in zip(grid, grid[1:]):
        if y(lo) * y(hi) < 0:
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if y(lo) * y(mid) > 0 else (lo, mid)
            roots.append((lo + hi) / 2)
    return (y(a - 1e-12), y(a), (0.0, y(0.0)), tuple(roots))
