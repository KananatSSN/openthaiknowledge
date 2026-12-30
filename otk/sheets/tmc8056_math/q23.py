"""ข้อ 23 — The square of the height is 132 − 50 = 82, so the volume is 100√82/3.

``check`` takes the height from the slant height of a face; e2 is the squared lateral edge 132."""
from math import sqrt

PARAMS = {'e2': 132}
ANSWER = 100 * 82 ** 0.5 / 3
VARIANTS = [{'e2': 86}]


def solve(e2=132):
    return 100 * sqrt(e2 - 50) / 3


def check(e2=132):
    slant2 = e2 - 5 * 5
    return 10 * 10 * sqrt(slant2 - 5 * 5) / 3
