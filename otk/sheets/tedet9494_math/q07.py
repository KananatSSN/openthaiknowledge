"""ข้อ 7 — 75° at 3:30. The answer is the option number.

``check`` works in minute marks; o lists the times."""
from fractions import Fraction

PARAMS = {'o': [(4, 0), (3, 30), (9, 5), (6, 50), (11, 15)]}
ANSWER = 2
VARIANTS = [{'o': [(3, 30), (9, 5), (6, 50), (11, 15), (4, 0)]}]


def solve(o=[(4, 0), (3, 30), (9, 5), (6, 50), (11, 15)]):
    good = []
    for k, (h, m) in enumerate(o, 1):
        d = abs(Fraction(60 * h + m, 2) - 6 * m) % 360
        if 0 < min(d, 360 - d) < 90:
            good.append(k)
    assert len(good) == 1
    return good[0]


def check(o=[(4, 0), (3, 30), (9, 5), (6, 50), (11, 15)]):
    return next(k for k, (h, m) in enumerate(o, 1) if 0 < min((5 * h + m / 12 - m) % 60, (m - 5 * h - m / 12) % 60) < 15)

