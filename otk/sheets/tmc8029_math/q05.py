"""ข้อ 5 — CD = 18, so BC = 45 and AB = 51: 30 + 27 + 51 = 108.

``check`` finds B by coordinates and exact roots; ad is the 30."""
from math import hypot, isqrt

PARAMS = {'ad': 30}
ANSWER = 108
TOL = 1e-9
VARIANTS = [{'ad': 40}]


def solve(ad=30):
    cd = isqrt(ad * ad - 24 * 24)
    return ad + 27 + hypot(24, cd + 27)


def check(ad=30):
    # law of cosines in triangle ABD with cos ∠ADB = −CD/AD
    cos_d = -(1 - (24 / ad) ** 2) ** 0.5
    return ad + 27 + (ad * ad + 27 * 27 - 2 * ad * 27 * cos_d) ** 0.5

