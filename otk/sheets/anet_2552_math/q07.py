"""ข้อ 7 — g(x) = 3x + 1, so y = (x² − 1)/3 runs from −1/3 to 33 and 3(a + b) = 98.

``c`` is the 1 and ``m`` the 10. ``check`` samples x and inverts g by bisection."""
PARAMS = {'c': 1, 'm': 10}
ANSWER = 98
TOL = 1e-6
VARIANTS = [{'m': 4}, {'c': 7}, {'c': -2, 'm': 3}]


def solve(c, m):
    return m * m - 2 * c


def check(c, m):
    def back(v):
        lo, hi = -1000.0, 1000.0
        for _ in range(100):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if 3 * t + c < v else (lo, t)
        return lo
    Y = [back((k / 10) ** 2) for k in range(-10 * m, 10 * m + 1)]
    return 3 * (min(Y) + max(Y))
