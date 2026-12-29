"""ข้อ 16 — read as (x − 2)² = −8(y − 1): focus (2, −1), 3 from the line; only (−1, −1) is 3 from the focus.

As printed, y = 1 − 8(x − 2)², the focus is (2, 31/32) and no option lies on the circle (the variant below).
``check`` finds the focus as the point equally far from the vertex and two points of the parabola's axis rule."""
from math import hypot, sqrt

PARAMS = {'four_p': 8}
ANSWER = '3'
VARIANTS = [{'four_p': 0.125}]
_POINTS = ((0, 1 + sqrt(5)), (1 - 2 * sqrt(2), 0), (-1, -1), (2, -2))


def _pick(fy):
    r = abs(3 * 2 - 4 * fy + 5) / 5
    return ', '.join(str(i) for i, (x, y) in enumerate(_POINTS, 1) if abs(hypot(x - 2, y - fy) - r) < 1e-9) or 'ไม่มี'


def solve(four_p=8):
    return _pick(1 - four_p / 4)


def check(four_p=8):
    # a vertical ray meeting the curve where its slope is −1 turns level, so the focus is at that height
    x = 2 + four_p / 2                  # slope −2(x − 2)/four_p = −1
    return _pick(1 - (x - 2) ** 2 / four_p)
