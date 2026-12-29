"""ข้อ 25 — tan x = −1: x = 3π/4 + nπ.

``check`` tests multiples of π/4."""
from math import cos, pi, sin

PARAMS = {'s': 1}                               # sin x + s·cos x = 0
ANSWER = '3'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '3' if s == 1 else 'ไม่มี'            # tan x = 1 gives (1 + 4n)π/4


def check(s=1):
    K = range(-60, 61)
    good = [k for k in K if abs(sin(k * pi / 4) + s * cos(k * pi / 4)) < 1e-9]
    return ', '.join(str(i) for i, (a, d) in enumerate(((1, 2), (2, 3), (3, 4), (4, 5)), 1) if good == [k for k in K if (k - a) % d == 0]) or 'ไม่มี'
