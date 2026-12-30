"""ข้อ 28 — D is the middle of the hypotenuse, so AD = CD = BD = 18, x = 6 and y = 54.

``check`` uses coordinates of a right triangle; bd is the 18."""
from math import hypot

PARAMS = {'bd': 18}
ANSWER = 60
TOL = 1e-6
VARIANTS = [{'bd': 12}]


def solve(bd=18):
    return bd / 3 + 3 * bd


def check(bd=18):
    a, c = 1.2 * bd, 1.6 * bd                               # legs 3 : 4 with the hypotenuse 2 · bd
    dx, dy = c / 2, a / 2
    assert abs(hypot(dx, dy) - bd) < 1e-9
    return hypot(dx, dy - a) / 3 + 3 * hypot(dx - c, dy)

