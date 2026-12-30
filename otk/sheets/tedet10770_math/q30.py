"""ข้อ 30 — 2:30, 9:30, 14:30 and 21:30.

``check`` works in minute marks; t is the time until the hand points at 11, d the angle."""
from fractions import Fraction

PARAMS = {'t': 25, 'd': 105}
ANSWER = 46
VARIANTS = [{'t': 10, 'd': 7.5}]


def solve(t=25, d=105):
    m = 55 - t
    good = []
    for h in range(24):
        x = abs(Fraction(60 * h + m, 2) - 6 * m) % 360
        if min(x, 360 - x) == d:
            good.append(h)
    return sum(good)


def check(t=25, d=105):
    m = 55 - t
    # marks between the hands, one way and the other; a mark is 6°
    return sum(h for h in range(24) if d / 6 in ((5 * h + m / 12 - m) % 60, (m - 5 * h - m / 12) % 60))
