"""ข้อ 6 — A = (2, 1), B = (2, −3), radius 5: centre (2, −1), c = 2 and a² = 25 + 4 = 29 along the Y axis.

``check`` measures the focal sum on the ellipse; d is the constant of the circle, −d."""
from math import cos, dist, sin, sqrt

PARAMS = {'d': 12}
ANSWER = '(x − 2)²/25 + (y + 1)²/29 = 1'
VARIANTS = [{'d': 3}]


def solve(d=12):
    b2 = d + 4 + 9
    return f'(x − 2)²/{b2} + (y + 1)²/{b2 + 4} = 1'


def check(d=12):
    A = next((x, y) for x in range(-9, 10) for y in range(-9, 10) if 3 * x + 2 * y == 8 and 5 * x - 3 * y == 7)
    B = (2, -3)
    # radius along the line x = 2 above the centre
    lo, hi = 0.0, 50.0
    for _ in range(100):
        r = (lo + hi) / 2
        y = B[1] + r
        lo, hi = (r, hi) if 4 + y * y - 8 + 6 * y - d < 0 else (lo, r)
    centre = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    b2 = round(lo * lo, 6)
    fits = [a2 for a2 in range(1, 200) if len({round(dist(p, A) + dist(p, B), 6) for t in (0.2, 1, 2, 4)
                                               for p in [(centre[0] + sqrt(b2) * cos(t), centre[1] + sqrt(a2) * sin(t))]}) == 1]
    assert centre == (2, -1) and len(fits) == 1
    return f'(x − 2)²/{b2:g} + (y + 1)²/{fits[0]} = 1'
