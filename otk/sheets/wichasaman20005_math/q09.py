"""ข้อ 9 — f′ = 3(x + 3a)(x − a), so the local minimum is at x = a > 0 with f(a) = −5a³ + 5a = 0: a = 1.

f(x) = x³ + 3ax² − 9a²x + c·a with minimum value t. ``check`` finds the minimum of f on [−3a, 3a] by ternary search
(f falls then rises there) and bisects in a for the value t."""
import math

PARAMS = {'c': 5, 't': 0}
ANSWER = 1
TOL = 1e-7
VARIANTS = [{'c': 20}, {'c': 45}, {'c': 10}]


def solve(c=5, t=0):
    # −5a³ + c·a − t = 0 for a > 0
    if t != 0:
        return None
    return math.sqrt(c / 5) if c > 0 else None


def check(c=5, t=0):
    def minval(a):
        f = lambda x: x ** 3 + 3 * a * x * x - 9 * a * a * x + c * a
        lo, hi = -3 * a, 3 * a
        for _ in range(200):
            m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, m2) if f(m1) < f(m2) else (m1, hi)
        return f((lo + hi) / 2) - t
    grid = [k / 100 for k in range(1, 2001)]
    roots = []
    for lo, hi in zip(grid, grid[1:]):
        if abs(minval(lo)) < 1e-12:
            roots.append(lo)
        elif minval(lo) * minval(hi) < 0:
            for _ in range(60):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if minval(lo) * minval(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    return roots[0] if len(roots) == 1 else None
