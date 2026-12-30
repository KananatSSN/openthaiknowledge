"""ข้อ 128 — sin(2x + π/4) = 1/2 gives 2x + π/4 = 5π/6, 13π/6, 17π/6: x = 7π/24, 23π/24, 31π/24.

``check`` tests multiples of π/48; the answer lists x/π and top is the end of the interval in units of π."""
from math import cos, pi, sin, sqrt

PARAMS = {'top': 3 / 2}
ANSWER = (7 / 24, 23 / 24, 31 / 24)
VARIANTS = [{'top': 2}]


def solve(top=3 / 2):
    out = [v / 24 + k for k in range(3) for v in (7, 23)]
    return tuple(sorted(x for x in out if x <= top))


def check(top=3 / 2):
    return tuple(k / 48 for k in range(int(48 * top) + 1)
                 if abs(sin(2 * pi * k / 48) + cos(2 * pi * k / 48) - 1 / sqrt(2)) < 1e-9)
