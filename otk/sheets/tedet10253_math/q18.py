"""ข้อ 18 — 430 + 344.

``check`` drives minute by minute; m is the number of minutes after the hour."""
from fractions import Fraction

PARAMS = {'m': 48}
ANSWER = 774
VARIANTS = [{'m': 36}]


def solve(m=48):
    return 430 * (1 + Fraction(m, 60))


def check(m=48):
    way = 0
    for _ in range(60 + m):
        way += 430
    return way / 60

