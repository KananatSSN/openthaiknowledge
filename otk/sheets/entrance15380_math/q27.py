"""ข้อ 27 — the upper piece is −(3 + √x) → −6 = 3 − 81k, so k = 1/9 and f(3) = 3 − 1.

``check`` takes a value close to 9."""
from math import sqrt

PARAMS = {'c': 3}
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'c': 6}, {'c': 0}]


def solve(c=3):
    k = (c + 6) / 81
    return c - k * (27 * k) ** 2


def check(c=3):
    x = 9 + 1e-7
    k = (c - (x - 9) / (3 - sqrt(x))) / 81
    assert 27 * k <= 9
    return c - k * (27 * k) ** 2
