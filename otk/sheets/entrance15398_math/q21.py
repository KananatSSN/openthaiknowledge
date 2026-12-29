"""ข้อ 21 — The projection is 4.5 long and r² = 4 + 1 − 1/2 = 4.5, so 3 is wrong.

``check`` measures each claim."""
from math import hypot, sqrt

PARAMS = {'k': 1}                               # the constant term of the circle
ANSWER = '3'
VARIANTS = [{'k': -30.5}]


def solve(k=1):
    return '3' if abs(5 - k / 2 - 4.5 ** 2) > 1e-9 else 'ไม่มี'


def check(k=1):
    one = (0 - -2) * 3 + (3 - 0) * -2 == 0      # (3, −2) lies along 2x + 3y + 15 = 0
    two = abs(abs(6 * 12 + 8 * 0 + 2) / 10 - 37 / 5) < 1e-9                         # from (12, 0) on the first line
    x = -2 + sqrt(4 + 2 * 1 - 1 - k / 2)        # where y = 1, the height of the centre, meets the circle
    three = abs(2 * x * x + 2 + 8 * x - 4 + k) < 1e-6 and abs((3 + 1.5) - (x + 2)) < 1e-9
    four = abs(hypot(5 - (-1 - 3) / 2, 2 - (-2 + 4) / 2) - 5 * sqrt(2)) < 1e-9
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
