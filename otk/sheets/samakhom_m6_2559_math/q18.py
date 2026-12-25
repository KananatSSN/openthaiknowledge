"""ข้อ 18 — A = (−√3, 0) and B = (x, (x + √3)/√3) give x² − √3x − 6 = 0, x = 2√3: height 3√3, side 6 and area 9√3.

``c`` is the 3 of the hyperbola. ``check`` moves B along the other branch until the sides are equal."""
import math

PARAMS = {'c': 3}
ANSWER = 9 * math.sqrt(3)
VARIANTS = [{'c': 1}, {'c': 5}, {'c': 12}]


def solve(c):
    return 3 * math.sqrt(3) * c


def check(c):
    r = math.sqrt(c)
    B = lambda t: (r * math.cosh(t), r * math.sinh(t))
    lo, hi = 1e-6, 20.0
    for _ in range(200):
        t = (lo + hi) / 2
        x, y = B(t)
        lo, hi = (t, hi) if 2 * y < math.hypot(x + r, y) else (lo, t)
    x, y = B(lo)
    return y * (x + r)
