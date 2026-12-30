"""ข้อ 10 — 4r³/3 = 25 · 12/3 = 100 gives r³ = 75. The answer is r³.

``check`` closes in on the radius by halving; h is the 12."""
from math import pi

PARAMS = {'h': 12}
ANSWER = 75
TOL = 1e-06
VARIANTS = [{'h': 8}]


def solve(h=12):
    return 25 * h / 4


def check(h=12):
    low, high = 0, 50
    for _ in range(100):
        r = (low + high) / 2
        low, high = (r, high) if 4 * pi * r ** 3 / 3 < pi * 25 * h / 3 else (low, r)
    return low ** 3

