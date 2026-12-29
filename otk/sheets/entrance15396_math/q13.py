"""ข้อ 13 — sin(π/4) > 0 is a square of a radius. x = 0 is the Y axis, x² = y² is two lines, and a = 3, c = 1 give 2b = 4√2.

``check`` tests points and lengths."""
from math import cos, hypot, pi, sin, sqrt

PARAMS = {'c': 1}                               # foci (±c, 0)
ANSWER = '4'
VARIANTS = [{'c': sqrt(5)}]


def solve(c=1):
    return '3, 4' if abs(9 - c * c - 4) < 1e-9 else '4'


def check(c=1):
    one = all(x == 0 for x in (-1, 0, 2))       # points (x, 0) of the X axis
    two = not all(x * x - y * y == 0 for x, y in ((0, 0), (1, 1), (2, 2), (5, 5)))    # a hyperbola holds no line
    lo, hi = 0.0, 3.0                           # b, from the sum of the distances at (0, b)
    for _ in range(100):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if 2 * hypot(c, b) < 6 else (lo, b)
    r = sqrt(sin(pi / 4))
    four = r > 0 and all(abs((r * cos(t)) ** 2 + (r * sin(t)) ** 2 - sin(pi / 4)) < 1e-12 for t in (0, 1, 2, 4))
    return ', '.join(str(i) for i, v in enumerate((one, two, abs(2 * lo - 4) < 1e-9, four), 1) if v)
