"""ข้อ 8 — (y − 2)²/9 − (x + 3)²/16 = 1: F = (−3, 7), B = (1, 2), slope of FB −5/4; ℓ through (4, 6): 4x − 5y + 14 = 0.

``check`` finds F from the focal property and tests the options; px is the first coordinate of the point."""
from math import dist, sqrt

PARAMS = {'px': 4}
ANSWER = '4x − 5y + 14 = 0'
VARIANTS = [{'px': 9}]


def solve(px=4):
    c = 30 - 4 * px
    return '4x − 5y ' + (f'+ {c}' if c >= 0 else f'− {-c}') + ' = 0'


def check(px=4):
    def y(x):
        # upper branch of the printed equation, as a quadratic in y
        return (64 + sqrt(64 * 64 + 64 * (9 * x * x + 54 * x + 161))) / 32
    points = [(x, y(x)) for x in (-9, -5, 0, 4)]
    vertex = y(-3)
    foci = [f for f in range(3, 20) if len({round(abs(dist(p, (-3, f)) - dist(p, (-3, 4 - f))), 7) for p in points}) == 1]
    assert len(foci) == 1 and abs(vertex - 5) < 1e-9
    F = (-3, foci[0])
    b = sqrt((foci[0] - 2) ** 2 - (vertex - 2) ** 2)
    u, v = -3 + b - F[0], 2 - F[1]
    # ux + vy = u·px + 6v
    k = -(u * px + 6 * v)
    return f'{u:g}x − {-v:g}y ' + (f'+ {k:g}' if k >= 0 else f'− {-k:g}') + ' = 0'
