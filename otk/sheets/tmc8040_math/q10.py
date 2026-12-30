"""ข้อ 10 — 1.05³ = 1.157625, so the volume grows by 15.8 %.

``check`` compares the volumes of two balls; p is the 5 %."""
from math import pi

PARAMS = {'p': 5}
ANSWER = 15.8
VARIANTS = [{'p': 10}]


def solve(p=5):
    return round(3 * p + 3 * p * p / 100 + p ** 3 / 10000, 1)


def check(p=5):
    def volume(r):
        return 4 * pi * r ** 3 / 3
    return round((volume(7 * (100 + p) / 100) / volume(7) - 1) * 100, 1)
