"""ข้อ 6 — The ellipse is (x − 1)²/41 + (y + 2)²/16 = 1 with foci (6, −2), (−4, −2); a = 3 and b² = 25 − 9 = 16.

``check`` takes the difference of the distances from the given point; the point is (px, −2)."""
from math import cos, dist, isqrt, sin, sqrt

PARAMS = {'px': 4}
ANSWER = '(x − 1)²/9 − (y + 2)²/16 = 1'
VARIANTS = [{'px': 5}]


def solve(px=4):
    a2 = (px - 1) ** 2
    return f'(x − 1)²/{a2} − (y + 2)²/{41 - 16 - a2} = 1'


def check(px=4):
    foci = ((6, -2), (-4, -2))
    for t in (0.3, 1.1, 2.7):
        p = (1 + sqrt(41) * cos(t), -2 + 4 * sin(t))
        assert abs(16 * p[0] ** 2 + 41 * p[1] ** 2 - 32 * p[0] + 164 * p[1] - 476) < 1e-9
        assert abs(sum(dist(p, f) for f in foci) - 2 * sqrt(41)) < 1e-9
    a = round(abs(dist((px, -2), foci[0]) - dist((px, -2), foci[1])) / 2, 9)
    c = dist(*foci) / 2
    b = isqrt(round(c * c - a * a))
    return f'(x − 1)²/{a * a:g} − (y + 2)²/{b * b} = 1'
