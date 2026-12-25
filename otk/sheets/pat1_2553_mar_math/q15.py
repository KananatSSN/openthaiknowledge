"""ข้อ 15 — C is on x + y = 2, and the area is |y − x| = 4; in quadrant 2, C = (−1, 3), on x − y + 4 = 0.

``area`` is the 4. ``check`` walks along the middle line of AB."""
from fractions import Fraction

PARAMS = {'area': 4}
ANSWER = (-1, 3)
VARIANTS = [{'area': 6}, {'area': 8}, {'area': 3}]


def solve(area):
    return Fraction(2 - area, 2), Fraction(2 + area, 2)


def check(area):
    out = []
    for k in range(-80, 81):
        t = Fraction(k, 4)                                # from (1, 1) in the direction (−1, 1)
        x, y = 1 - t, 1 + t
        assert x * x + y * y == (x - 2) ** 2 + (y - 2) ** 2
        if x < 0 < y and abs(2 * y - 2 * x) == 2 * area:
            out.append((x, y))
    return out[0] if len(out) == 1 else None
