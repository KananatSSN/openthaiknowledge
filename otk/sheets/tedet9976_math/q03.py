"""ข้อ 3 — 15° at 5:30. The answer is the option number.

``check`` works in minute marks; o lists the times."""
from fractions import Fraction

PARAMS = {'o': [(1, 40), (3, 0), (5, 30), (6, 0), (7, 0)]}
ANSWER = 3
VARIANTS = [{'o': [(3, 0), (5, 30), (6, 0), (7, 0), (1, 40)]}]


def solve(o=[(1, 40), (3, 0), (5, 30), (6, 0), (7, 0)]):
    good = []
    for k, (h, m) in enumerate(o, 1):
        d = abs(Fraction(60 * h + m, 2) - 6 * m) % 360
        if 0 < min(d, 360 - d) < 90:
            good.append(k)
    assert len(good) == 1
    return good[0]


def check(o=[(1, 40), (3, 0), (5, 30), (6, 0), (7, 0)]):
    return next(k for k, (h, m) in enumerate(o, 1) if 0 < min((5 * h + m / 12 - m) % 60, (m - 5 * h - m / 12) % 60) < 15)

