"""ข้อ 7.3 (digest 24) — (x² + y)dx + (x + y²)dy = 0 is exact: F = x³/3 + xy + y³/3 = C; y(1) = 2 gives C = 5: x³ + 3xy + y³ = 15.

The answer is y at x = 1.2, 1.5 (F is increasing in y for x > 0, so bisection). ``check`` integrates dy/dx = −(x² + y)/(x + y²) by RK4.
"""

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y1": 2.0}
XS = (1.2, 1.5)
VARIANTS = [{"y1": 1.0}, {"y1": 3.0}, {"y1": 0.5}]
TOL = 1e-8


def solve(y1=2.0):
    C = 1 + 3 * y1 + y1 ** 3
    out = []
    for x in XS:
        lo, hi = -50.0, 50.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if x ** 3 + 3 * x * mid + mid ** 3 < C else (lo, mid)
        out.append((lo + hi) / 2)
    return tuple(out)


def check(y1=2.0):
    return tuple(trajectory(lambda x, s: [-(x * x + s[0]) / (x + s[0] ** 2)], 1.0, [y1], XS, 2000))


ANSWER = solve()
