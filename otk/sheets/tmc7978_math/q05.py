"""ข้อ 5 — Opposite triangles make half of the rectangle: 20 + 29 = 21 + DAP, so 28.

``check`` uses coordinates; the three areas are the parameter."""
from fractions import Fraction

PARAMS = {'areas': (20, 21, 29)}
ANSWER = 28
VARIANTS = [{'areas': (10, 12, 20)}]


def solve(areas=(20, 21, 29)):
    return areas[0] + areas[2] - areas[1]


def check(areas=(20, 21, 29)):
    abp, bcp, cdp = areas
    width = Fraction(10)
    low, high = 2 * abp / width, 2 * cdp / width            # distances of P from AB and CD
    height = low + high
    x = width - 2 * bcp / height                            # distance of P from DA
    return x * height / 2

