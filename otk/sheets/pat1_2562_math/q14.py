"""ข้อ 14 — the circle has centre (2, 1) and radius 2 and touches the y axis at P(0, 1); L is y = x − 1, at distance √2.

The circle is x² + y² + Dx + Ey + E²/4 = 0 (so it touches the axis) and L is parallel to px + qy = 1.
``check`` finds P as the lowest point of the circle's equation on x = 0 and walks along L to the nearest point."""
import math

PARAMS = {'D': -4, 'E': -2, 'p': 2, 'q': -2}
ANSWER = math.sqrt(2)
TOL = 1e-7
VARIANTS = [{'D': -6}, {'E': 6, 'p': 1, 'q': 3}, {'D': 10, 'p': 4, 'q': 3}]


def solve(D, E, p, q):
    return abs(p * D / 2) / math.hypot(p, q)


def lowest(f, lo, hi):
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if f(a) < f(b) else (a, hi)
    return (lo + hi) / 2


def check(D, E, p, q):
    circle = lambda x, y: x * x + y * y + D * x + E * y + E * E / 4
    y0 = lowest(lambda y: circle(0, y), -50, 50)
    assert abs(circle(0, y0)) < 1e-9
    h, k = lowest(lambda x: circle(x, 0), -50, 50), lowest(lambda y: circle(0, y), -50, 50)
    along = lambda t: math.dist((h + q * t, k - p * t), (0, y0))
    return along(lowest(along, -50, 50))
