"""ข้อ 7.2 (digest 23) — A(−2, 3, k) on M: 3x − 2y + 4z = 12 gives −12 + 4k = 12, k = 6; the line through A along the normal is
(x + 2)/3 = (y − 3)/(−2) = (z − 6)/4.

The answer is (k, direction). ``check`` finds k by bisection and the normal by differencing the plane's left side.
"""

PARAMS = {"d": 12.0}
ANSWER = (6.0, (3.0, -2.0, 4.0))
VARIANTS = [{"d": 0.0}, {"d": -8.0}, {"d": 20.0}]
TOL = 1e-9


def plane(x, y, z):
    return 3 * x - 2 * y + 4 * z


def solve(d=12.0):
    return ((d + 12) / 4, (3.0, -2.0, 4.0))


def check(d=12.0):
    lo, hi = -1000.0, 1000.0
    for _ in range(200):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if plane(-2, 3, k) < d else (lo, k)
    k = (lo + hi) / 2
    grad = tuple(plane(*[c + (1.0 if i == j else 0.0) for j, c in enumerate((-2, 3, k))]) - plane(-2, 3, k) for i in range(3))
    return (k, grad)
