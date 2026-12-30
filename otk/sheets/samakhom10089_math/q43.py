"""ข้อ 43 — (y − 2)² = −8(x − 1): vertex (1, 2), directrix x = 3, so c = 2, a = 3, b² = 5: 5(x − 1)² + 9(y − 2)² = 45.

``check`` tests the focal sum on the curve; px is the x-coordinate of the point on the axis."""
from math import cos, dist, pi, sin, sqrt

PARAMS = {'px': 4}
ANSWER = '5(x − 1)² + 9(y − 2)² = 45'
VARIANTS = [{'px': 5}]


def solve(px=4):
    a2 = (px - 1) ** 2
    return f'{a2 - 4}(x − 1)² + {a2}(y − 2)² = {a2 * (a2 - 4)}'


def check(px=4):
    # vertex: largest x of the parabola x = (4 + 4y − y²)/8
    x0, y0 = max(((4 + 4 * y - y * y) / 8, y) for y in range(-10, 11))
    p = next(p for p in range(1, 20)
             if all(abs(dist(q, (x0 - p, y0)) - abs(x0 + p - q[0])) < 1e-9 for q in ((0.5, 4), (0.5, 0), (-3.5, 8))))
    foci = ((x0 + p, y0), (x0 - p, y0))
    total = dist((px, 2), foci[0]) + dist((px, 2), foci[1])
    for A in range(1, 100):
        # A(x − x0)² + B(y − y0)² = AB through (px, 2)
        B = (px - x0) ** 2
        pts = [(x0 + sqrt(B) * cos(k * pi / 7), y0 + sqrt(A) * sin(k * pi / 7)) for k in range(7)]
        if all(abs(dist(q, foci[0]) + dist(q, foci[1]) - total) < 1e-9 for q in pts):
            return f'{A}(x − {x0:g})² + {B:g}(y − {y0})² = {A * B:g}'
    raise ValueError('no ellipse')
