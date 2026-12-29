"""ข้อ 26 — The tangent of slope −2 touches at (1, 16): y = −2x + 18, and the triangle has area ½·9·18 = 81.

The parabola is y = c − x². ``check`` lowers the line until its least gap to the curve is zero."""

PARAMS = {'m': -2, 'c': 17}
ANSWER = 81
VARIANTS = [{'m': -4}, {'c': 8}, {'m': -6, 'c': 3}]
TOL = 1e-7


def solve(m=-2, c=17):
    b = c + m * m / 4
    return b * b / (2 * abs(m))


def check(m=-2, c=17):
    def gap(x):                                  # line through the origin minus the curve
        return m * x - (c - x * x)

    lo, hi = -50.0, 50.0
    for _ in range(200):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if gap(p) < gap(q) else (p, hi)
    b = -gap((lo + hi) / 2)
    return abs(b * (-b / m)) / 2
