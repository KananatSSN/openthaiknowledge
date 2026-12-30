"""ข้อ 148 — (y − 1)²/16 − (x + 3)²/9 = 1 has foci (−3, 6) and (−3, −4): the ellipse has a = 5, b = 3 and centre (−3, 1).

``check`` finds the foci from the focal property and tests the points on the options; px is the x-coordinate of the point."""
from math import dist, sqrt

PARAMS = {'px': -6}
ANSWER = '(x + 3)²/9 + (y − 1)²/25 = 1'
VARIANTS = [{'px': -5}]


def solve(px=-6):
    return f'(x + 3)²/{(px + 3) ** 2} + (y − 1)²/25 = 1'


def check(px=-6):
    def top(x):
        # upper branch of 9y² − 18y − (16x² + 96x + 279) = 0
        return (18 + sqrt(324 + 36 * (16 * x * x + 96 * x + 279))) / 18
    pts = [(x, top(x)) for x in (-7, -4, 0, 2)]
    c = next(c for c in range(5, 30) if len({round(dist(p, (-3, 1 - c)) - dist(p, (-3, 1 + c)), 8) for p in pts}) == 1)
    # ellipse with vertices (−3, 1 ± c) through (px, 1)
    b2 = next(b for b in range(1, 400) if abs((px + 3) ** 2 / b + 0 / c ** 2 - 1) < 1e-12)
    return f'(x + 3)²/{b2} + (y − 1)²/{c * c} = 1'
