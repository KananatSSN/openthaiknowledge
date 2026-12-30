"""ข้อ 24 — 336 minutes of B are 360 of A, so 868 are 930: 21.30.

``check`` runs both clocks minute by minute; b is the reading 20.28 in minutes."""
from fractions import Fraction

PARAMS = {'b': 1228}
ANSWER = 51
VARIANTS = [{'b': 1158}]


def solve(b=1228):
    a = 360 + Fraction((b - 360) * 360, 336)
    return a // 60 + a % 60


def check(b=1228):
    for a in range(360, 1440):
        if (a - 360) * 336 == (b - 360) * 360:
            hour = 6
            a -= 360
            while a >= 60:
                hour += 1
                a -= 60
            return hour + a
    return None

