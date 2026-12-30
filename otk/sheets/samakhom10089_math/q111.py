"""ข้อ 111 — The joint variance is (40 · 9 + 30 · 16)/70 = 12; room 1 is less spread, so its curve is the more peaked: (1) and (2) are false.

``check`` builds the two rooms; the peak is compared by the height of normal curves of equal area, and v is the variance in (1)."""
from math import pi, sqrt
from statistics import pvariance

PARAMS = {'v': 12.5}
ANSWER = '1, 2'
VARIANTS = [{'v': 12}]


def solve(v=12.5):
    return '2' if v * 70 == 40 * 9 + 30 * 16 else '1, 2'


def check(v=12.5):
    one, two = [27, 33] * 20, [26, 34] * 15
    height = [1 / sqrt(2 * pi * pvariance(r)) for r in (one, two)]
    truth = (abs(pvariance(one + two) - v) < 1e-9, height[0] < height[1], pvariance(one) < pvariance(two))
    return ', '.join(k for k, ok in zip('123', truth) if not ok)
