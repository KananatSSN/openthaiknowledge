"""ข้อ 33 — 6 is the mean of x, so ŷ is the mean of y, 5.125; the slope is 40/60, that is 6,667 baht a year.

``check`` solves the normal equations."""
from fractions import Fraction as F

PARAMS = {'sales': 51250, 'rise': 11250}
ANSWER = 'ก'
VARIANTS = [{'sales': 50000}, {'rise': F(20000, 3)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(sales=51250, rise=11250):
    return _label(F(41, 8) * 10000 == sales, F(286 - 48 * F(41, 8), 348 - F(48 * 48, 8)) * 10000 == rise)


def check(sales=51250, rise=11250):
    # 41 = 8a + 48b and 286 = 48a + 348b
    d = 8 * 348 - 48 * 48
    a, b = F(41 * 348 - 48 * 286, d), F(8 * 286 - 48 * 41, d)
    return _label(10000 * (a + 6 * b) == sales, 10000 * b == rise)
