"""ข้อ 3 — จุดตัดของ y = A − x² กับ y = x² + Bx (A = 6, B = 4).

2x² + Bx − A = 0 gives x = (−B ± √(B² + 8A))/4 = −3, 1; the points are (−3, −3) and (1, 5).
The answer is the points sorted by x. ``check`` finds the sign changes of the difference on a
fine grid and refines them by bisection.
"""

import math

PARAMS = {"A": 6.0, "B": 4.0}
ANSWER = ((-3.0, -3.0), (1.0, 5.0))
VARIANTS = [{"A": 8.0}, {"B": 2.0}, {"A": 2.0, "B": 0.0}]
TOL = 1e-9


def solve(A=6.0, B=4.0):
    d = math.sqrt(B * B + 8 * A)
    return tuple((x, A - x * x) for x in sorted([(-B - d) / 4, (-B + d) / 4]))


def check(A=6.0, B=4.0):
    def g(x):
        return (A - x * x) - (x * x + B * x)

    roots = []
    grid = [-20 + 0.01 * k for k in range(4001)]
    for a, b in zip(grid, grid[1:]):
        if g(a) == 0:
            roots.append(a)
        elif g(a) * g(b) < 0:
            lo, hi = a, b
            for _ in range(200):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    return tuple((x, A - x * x) for x in roots)
