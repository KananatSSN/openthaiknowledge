"""ข้อ 4 — At 15:50 the angle is 175°. The answer is the option number.

``check`` works in minute marks; o lists the times."""
from fractions import Fraction

PARAMS = {'o': [(7, 40), (9, 0), (12, 0), (15, 50), (17, 40)]}
ANSWER = 4
VARIANTS = [{'o': [(9, 0), (12, 0), (15, 50), (17, 40), (7, 40)]}]


def solve(o=[(7, 40), (9, 0), (12, 0), (15, 50), (17, 40)]):
    good = []
    for k, (h, m) in enumerate(o, 1):
        d = abs(Fraction(60 * h + m, 2) - 6 * m) % 360
        if 90 < min(d, 360 - d) < 180:
            good.append(k)
    assert len(good) == 1
    return good[0]


def check(o=[(7, 40), (9, 0), (12, 0), (15, 50), (17, 40)]):
    for k, (h, m) in enumerate(o, 1):
        # marks between the hands; 15 marks make a right angle
        gap = ((h % 12) * 5 + m / 12 - m) % 60
        if 15 < gap < 30 or 30 < gap < 45:
            return k

