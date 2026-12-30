"""ข้อ 78 — BV : BF = 4 : 5 on the axis y = 4, so a = 4d − 6 with d = VF; 25 = 4d(4 − a) gives d = 5/4, a = −1 and x = −9/4.

``check`` searches the directrix with the focal property at A; h is the height of A above the axis."""
from fractions import Fraction

PARAMS = {'h': 5}
ANSWER = -9 / 4
VARIANTS = [{'h': 4}]


def solve(h=5):
    # 16d² − 40d + h² = 0, the smaller root
    d = (40 - (1600 - 64 * h * h) ** 0.5) / 32
    return 3 * d - 6


def check(h=5):
    for k in range(1, 400):
        d = Fraction(k, 40)
        vertex, focus = -6 + 4 * d, -6 + 5 * d
        directrix = 2 * vertex - focus
        if (4 - focus) ** 2 + h * h == (4 - directrix) ** 2:
            return float(directrix)
    raise ValueError('no parabola')
