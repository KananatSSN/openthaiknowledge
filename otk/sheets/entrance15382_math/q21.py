"""ข้อ 21 — the distance from (−2, 3) to the line is |−4 + 9 − 4|/√13 = 1/√13.

``check`` finds the nearest point of the line."""
from fractions import Fraction as F

PARAMS = {'c': -4}
ANSWER = '-2, 3, 1/13'
VARIANTS = [{'c': 0}, {'c': -18}]


def solve(c=-4):
    return f'-2, 3, {F((-4 + 9 + c) ** 2, 13)}'


def check(c=-4):
    # from the centre go t(2, 3) until the line is met
    t = F(-(2 * -2 + 3 * 3 + c), 2 * 2 + 3 * 3)
    x, y = -2 + 2 * t, 3 + 3 * t
    assert 2 * x + 3 * y + c == 0
    return f'-2, 3, {(x + 2) ** 2 + (y - 3) ** 2}'
