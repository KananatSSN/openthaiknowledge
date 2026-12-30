"""ข้อ 3 — 105° at 2:30. The answer is the option number.

``check`` works in minute marks; o lists the times."""
from fractions import Fraction

PARAMS = {'o': [(3, 0), (6, 0), (9, 36), (2, 30), (7, 48)]}
ANSWER = 4
VARIANTS = [{'o': [(6, 0), (9, 36), (2, 30), (7, 48), (3, 0)]}]


def solve(o=[(3, 0), (6, 0), (9, 36), (2, 30), (7, 48)]):
    good = []
    for k, (h, m) in enumerate(o, 1):
        d = abs(Fraction(60 * h + m, 2) - 6 * m) % 360
        if 90 < min(d, 360 - d) < 180:
            good.append(k)
    assert len(good) == 1
    return good[0]


def check(o=[(3, 0), (6, 0), (9, 36), (2, 30), (7, 48)]):
    return next(k for k, (h, m) in enumerate(o, 1) if 15 < min((5 * h + m / 12 - m) % 60, (m - 5 * h - m / 12) % 60) < 30)

