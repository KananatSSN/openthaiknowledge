"""ข้อ 27 — the upper piece is √(3x) + 3, so its limit at 3 is 6 = 9a − 6a and a = 2; f′(2) = 2a·2.

``check`` takes the limit and the slope numerically."""
from math import sqrt

PARAMS = {'m': 6}
ANSWER = 8
TOL = 1e-5
VARIANTS = [{'m': 3}, {'m': 5}]


def solve(m=6):
    a = 6 / (9 - m)
    return 2 * a * a                    # a < 3, so the lower piece applies


def check(m=6):
    x = 3 + 1e-6
    a = (3 * x - 9) / (sqrt(3 * x) - 3) / (9 - m)
    assert a < 3
    h = 1e-4
    return ((a * (a + h) ** 2 - m * a) - (a * (a - h) ** 2 - m * a)) / (2 * h)
