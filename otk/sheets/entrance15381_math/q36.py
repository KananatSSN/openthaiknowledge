"""ข้อ 36 — ก 225 · 130/90 = 325; ข 130 is 8⅓% above 120, not 10%.

``check`` cross-multiplies."""
from fractions import Fraction as F

PARAMS = {'pay': 325, 'rise': 10}
ANSWER = 'ก'
VARIANTS = [{'pay': 315}, {'rise': F(25, 3)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(pay=325, rise=10):
    return _label(225 * F(130, 90) == pay, 100 * F(130, 120) - 100 == rise)


def check(pay=325, rise=10):
    return _label(pay * 90 == 225 * 130, 120 * (100 + rise) == 130 * 100)
