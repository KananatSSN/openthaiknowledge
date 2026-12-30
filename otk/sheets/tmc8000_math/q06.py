"""ข้อ 6 — The three distances add up to the height 4√3, so the last one is 4√3 − 5.

``check`` places P with coordinates; q is the distance 3."""
from math import sqrt

PARAMS = {'q': 3}
ANSWER = 4 * 3 ** 0.5 - 5
VARIANTS = [{'q': 1}]


def solve(q=3):
    return 4 * sqrt(3) - 2 - q


def check(q=3):
    # B = (0, 0), C = (8, 0), A = (4, 4√3); P = (x, 2)
    # distance to CA: (√3(8 − x) − 2)/2 = q
    x = 8 - (2 * q + 2) / sqrt(3)
    d = abs(sqrt(3) * x - 2) / 2
    assert 0 < 2 < sqrt(3) * x
    return d
