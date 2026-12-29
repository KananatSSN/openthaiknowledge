"""ข้อ 70 — CD = 4 and DE = 7 − 4 = 3, so CE = 5.

``check`` measures between coordinates."""
import math

PARAMS = {'area': 16, 'ae': 7}
ANSWER = 5
VARIANTS = [{'ae': 10}, {'area': 144, 'ae': 17}, {'area': 9, 'ae': 7}]


def solve(area=16, ae=7):
    side = math.sqrt(area)
    return math.sqrt(area + (ae - side) ** 2)


def check(area=16, ae=7):
    s = next(s for s in range(1, 100) if s * s == area)
    return math.dist((s, s), (ae, 0))
