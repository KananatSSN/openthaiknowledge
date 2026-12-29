"""ข้อ 35 — 149.4 is at z = 1.88 and 136.5 at z = −0.7: 2.58s = 12.9, so s = 5 and the mode is 140.

``check`` measures both shares of a normal curve with that answer."""
from math import erf, sqrt

PARAMS = {'high': 149.4, 'low': 136.5}
ANSWER = '140, 25'
VARIANTS = [{'high': 159.4, 'low': 146.5}, {'high': 158.8, 'low': 133}]


def solve(high=149.4, low=136.5):
    s = (high - low) / (1.88 + 0.7)
    return f'{high - 1.88 * s:g}, {s * s:g}'


def check(high=149.4, low=136.5):
    def area(z):
        return erf(z / sqrt(2)) / 2
    best = min((abs(0.5 - area((high - m) / s) - 0.03) + abs(area((m - low) / s) - 0.258), m, s)
               for m in range(130, 160) for s in range(1, 20))
    assert best[0] < 5e-4
    return f'{best[1]:g}, {best[2] ** 2:g}'
