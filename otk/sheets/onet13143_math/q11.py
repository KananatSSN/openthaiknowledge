"""ข้อ 11 — √(240² + 320²) = 400.

``check`` searches the whole numbers; e is the 320."""
from math import sqrt

PARAMS = {'e': 320}
ANSWER = 400
VARIANTS = [{'e': 180}]


def solve(e=320):
    return sqrt(240 ** 2 + e ** 2)


def check(e=320):
    return next(k for k in range(1, 1000) if k * k == 240 * 240 + e * e)

