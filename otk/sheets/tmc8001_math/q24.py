"""ข้อ 24 — The foci are (±√13, 0), so a² = 13; the eccentricity 1/√13 gives c = 1 and b² = 12. Only (√13/2, √3/2) is not on the ellipse.

``check`` tests the points with the sum of distances to the foci; e is the product 0.5."""
from math import hypot, sqrt

PARAMS = {'e': 0.5}
ANSWER = 'ก'
VARIANTS = [{'e': 0.25}]


def solve(e=0.5):
    # c = √13 · e/(√13/2) = 2e
    b2 = 13 - 4 * e * e
    pts = ((13 / 4, 3 / 4), (39 / 4, 3), (13, 0), (13 / 4, 9), (0, 12))
    return ', '.join(k for k, (x2, y2) in zip('กขคงจ', pts) if abs(x2 / 13 + y2 / b2 - 1) > 1e-9)


def check(e=0.5):
    a = sqrt(13)
    c = a * e / (sqrt(4 + 9) / 2)
    pts = ((a / 2, sqrt(3) / 2), (sqrt(39) / 2, sqrt(3)), (a, 0), (a / 2, 3), (0, 2 * sqrt(3)))
    return ', '.join(k for k, (x, y) in zip('กขคงจ', pts) if abs(hypot(x - c, y) + hypot(x + c, y) - 2 * a) > 1e-9)
