"""ข้อ 24 — cos 3θ = 4 cos³ θ − 3 cos θ = 1/2.

``check`` puts the angle in."""
from math import cos, pi

PARAMS = {'m': 1}                               # 3θ = mπ/3
ANSWER = '4'
VARIANTS = [{'m': 2}]


def solve(m=1):
    return {1: '4', 2: '1'}[m]                  # cos 3θ is 1/2 or −1/2


def check(m=1):
    c = cos(m * pi / 9)
    o = (8 * c ** 3 - 6 * c + 1, 8 * c ** 3 - 3 * c - 1, 8 * c ** 3 - 3 * c + 1, 8 * c ** 3 - 6 * c - 1)
    return ', '.join(str(i) for i, v in enumerate(o, 1) if abs(v) < 1e-9)
