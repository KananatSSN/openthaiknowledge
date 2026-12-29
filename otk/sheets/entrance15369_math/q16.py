"""ข้อ 16 — centre (1, 2), r = 5, so p = 4: (y − 2)² = −16(x − 1).

``check`` fits the four numbers to points as far from the focus as from the directrix."""
from fractions import Fraction as F

PARAMS = {'c': -20}
ANSWER = '-4, 16, -12'                          # y² + Ay + Bx + C = 0
VARIANTS = [{'c': -4}, {'c': 1}]


def solve(c=-20):
    r = round((5 - c) ** 0.5)
    p = r - 1
    return f'-4, {4 * p}, {4 - 4 * p}'


def check(c=-20):
    r = next(r for r in range(1, 50) if r * r == 1 + 4 - c)
    fx = 2 * 1 - r                              # the focus mirrors the directrix in the vertex
    pts = []
    for y in (2, 3, 6):
        # (x − fx)² + (y − 2)² = (r − x)²
        pts.append((F(r * r - fx * fx - (y - 2) ** 2, 2 * (r - fx)), y))
    (x0, y0), (x1, y1), (x2, y2) = pts
    # B and C from two points for A = −4, tested on the third
    A = -4
    B = -F(y0 * y0 + A * y0 - y1 * y1 - A * y1) / (x0 - x1)
    C = -(y0 * y0 + A * y0) - B * x0
    assert y2 * y2 + A * y2 + B * x2 + C == 0
    return f'{A}, {B}, {C}'
